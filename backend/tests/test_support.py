import pytest
from fastapi.testclient import TestClient
from datetime import datetime, timedelta, timezone

from app.database import engine, SessionLocal, Base, get_db
from app.main import app
from app.config import settings
from app.models import Customer, Product, Order, OrderItem, SupportFAQ

@pytest.fixture(autouse=True)
def test_setup():
    # Set a test API key for authentication tests
    settings.api_key = "test-secret-key"
    
    # Create tables on the shared database engine
    Base.metadata.create_all(bind=engine)
    
    db = SessionLocal()
    try:
        # Clear tables to ensure isolated test state
        db.query(OrderItem).delete()
        db.query(Order).delete()
        db.query(Product).delete()
        db.query(Customer).delete()
        db.query(SupportFAQ).delete()
        db.commit()

        cust = Customer(customer_id="CUST-1001", name="Test Customer")
        db.add(cust)
        
        prod = Product(
            product_id="PROD-501",
            name="Test Headphones",
            description="High quality test headphones",
            price=100.0,
            currency="USD",
            stock_quantity=10,
            is_active=True
        )
        db.add(prod)
        
        order = Order(
            order_id="ORD-1042",
            customer_id="CUST-1001",
            status="processing",
            delivery_status="pending",
            tracking_number=None,
            total_amount=100.0,
            currency="USD",
            estimated_delivery=datetime.now(timezone.utc).replace(tzinfo=None) + timedelta(days=3)
        )
        db.add(order)
        db.flush()
        
        item = OrderItem(order_id="ORD-1042", product_id="PROD-501", quantity=1, unit_price=100.0)
        db.add(item)
        
        faq = SupportFAQ(
            category="general_support",
            question="What is your return policy?",
            answer="You can return items within 30 days.",
            keywords="return, refund, policy"
        )
        db.add(faq)
        db.commit()
    finally:
        db.close()
    
    yield
    
    # Clean up tables after test
    Base.metadata.drop_all(bind=engine)

client = TestClient(app)

def test_health_endpoint():
    # Health endpoint is public and requires no API key
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert data["database_status"] == "connected"
    assert "app_name" in data

def test_missing_api_key():
    response = client.post(
        "/api/support/context",
        json={
            "category": "general_support",
            "customer_message": "Hello",
        }
    )
    assert response.status_code == 401

def test_invalid_api_key():
    response = client.post(
        "/api/support/context",
        headers={"X-API-Key": "wrong-secret-key"},
        json={
            "category": "general_support",
            "customer_message": "Hello",
        }
    )
    assert response.status_code == 401

def test_valid_order_issue():
    response = client.post(
        "/api/support/context",
        headers={"X-API-Key": "test-secret-key"},
        json={
            "category": "order_issue",
            "customer_message": "I need help with my order.",
            "customer_id": "CUST-1001",
            "order_id": "ORD-1042"
        }
    )
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert data["category"] == "order_issue"
    assert data["context_type"] == "order_details"
    assert data["context"]["order_id"] == "ORD-1042"
    assert data["context"]["modification_possible"] is True

def test_invalid_category():
    response = client.post(
        "/api/support/context",
        headers={"X-API-Key": "test-secret-key"},
        json={
            "category": "unknown_category",
            "customer_message": "Hello",
        }
    )
    assert response.status_code == 422  # Pydantic validation error

def test_empty_customer_message():
    response = client.post(
        "/api/support/context",
        headers={"X-API-Key": "test-secret-key"},
        json={
            "category": "general_support",
            "customer_message": "   ",
        }
    )
    assert response.status_code == 422

def test_missing_order_id():
    response = client.post(
        "/api/support/context",
        headers={"X-API-Key": "test-secret-key"},
        json={
            "category": "order_issue",
            "customer_message": "Where is my order?",
            "customer_id": "CUST-1001"
        }
    )
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is False
    assert "error" in data["context"]

def test_customer_order_mismatch():
    response = client.post(
        "/api/support/context",
        headers={"X-API-Key": "test-secret-key"},
        json={
            "category": "order_issue",
            "customer_message": "Check my order",
            "customer_id": "CUST-9999",
            "order_id": "ORD-1042"
        }
    )
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is False
    assert "mismatch" in data["context"]["error"].lower()

def test_product_inquiry():
    response = client.post(
        "/api/support/context",
        headers={"X-API-Key": "test-secret-key"},
        json={
            "category": "product_inquiry",
            "customer_message": "Do you have headphones?",
        }
    )
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert data["context_type"] == "product_search_results"
    assert len(data["context"]["products"]) > 0
    assert data["context"]["products"][0]["name"] == "Test Headphones"

def test_refund_request():
    response = client.post(
        "/api/support/context",
        headers={"X-API-Key": "test-secret-key"},
        json={
            "category": "refund_request",
            "customer_message": "I want a refund",
            "customer_id": "CUST-1001",
            "order_id": "ORD-1042"
        }
    )
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert data["context_type"] == "refund_eligibility"
    assert "refund_eligible" in data["context"]

def test_delivery_issue():
    response = client.post(
        "/api/support/context",
        headers={"X-API-Key": "test-secret-key"},
        json={
            "category": "delivery_issue",
            "customer_message": "When will it arrive?",
            "customer_id": "CUST-1001",
            "order_id": "ORD-1042"
        }
    )
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert data["context_type"] == "delivery_details"
    assert data["context"]["delivery_status"] == "pending"

def test_general_support_faq():
    response = client.post(
        "/api/support/context",
        headers={"X-API-Key": "test-secret-key"},
        json={
            "category": "general_support",
            "customer_message": "What is your return policy?",
        }
    )
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert data["context_type"] == "faq_results"
    assert len(data["context"]["faqs"]) > 0
    assert "30 days" in data["context"]["faqs"][0]["answer"]
