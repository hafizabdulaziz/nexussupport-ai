# NexusSupport AI — Backend Service

The backend service for **NexusSupport AI** is built with **Python 3.11+**, **FastAPI**, **SQLAlchemy**, and **SQLite**. It provides secure, database-backed context retrieval for customer support inquiries.

---

## Architecture & Structure

```
backend/
├── app/
│   ├── __init__.py
│   ├── config.py         # Pydantic settings & environment configuration
│   ├── database.py       # SQLAlchemy session & base setup
│   ├── main.py           # FastAPI application & router definitions
│   ├── models.py         # SQLAlchemy ORM models (Customer, Order, Product, FAQ)
│   ├── schemas.py        # Pydantic request/response validation schemas
│   └── services.py       # Business logic & context retrieval service
├── tests/
│   ├── test_support.py   # Comprehensive pytest test suite
│   └── test_support.py
├── .env.example
├── COMPLETION_STATUS.md
├── pytest.ini
├── requirements.txt
├── seed.py               # Database seeding script
└── README.md
```

---

## Database Models & Seed Data

The SQLite database (`support.db`) contains four core tables:
1. **Customers:** Customer profile information (`customer_id`, name, email).
2. **Orders:** Order status, items, shipment tracking, and delivery details.
3. **Products:** Product specifications, compatibility, and availability.
4. **FAQs:** Knowledge base entries for company policies and support answers.

Fictional seed data is populated via `python seed.py`.

---

## Authentication

All protected endpoints (such as `/api/support/context`) require an `X-API-Key` header matching the secret defined in `.env`.

Example curl request:
```bash
curl -X POST "http://localhost:8000/api/support/context" \
     -H "Content-Type: application/json" \
     -H "X-API-Key: your_secure_api_key_here" \
     -d '{"category": "order_issue", "customer_message": "Where is my order?", "customer_id": "CUST-1001", "order_id": "ORD-1001"}'
```

---

## Installation & Setup

1. Create virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
2. Install requirements:
   ```bash
   pip install -r requirements.txt
   ```
3. Initialize environment:
   ```bash
   cp .env.example .env
   ```
4. Seed database:
   ```bash
   python seed.py
   ```
5. Run server:
   ```bash
   uvicorn app.main:app --reload --port 8000
   ```

---

## Running Tests

Execute pytest:
```bash
python -m pytest
```
