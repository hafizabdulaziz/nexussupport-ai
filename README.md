# NexusSupport AI

**An AI-Powered Customer Support Automation Platform Built with React, TypeScript, FastAPI, n8n, Ollama, and SQLite.**

NexusSupport AI brings together a responsive customer chat interface, backend-powered context retrieval, workflow orchestration, and locally hosted language models to automate customer support response generation.

The platform classifies customer inquiries into five support categories, retrieves relevant information from structured customer, order, product, and FAQ records, and generates context-grounded responses through an integrated AI workflow.

Designed as a full-stack AI automation engineering project, it demonstrates the integration of modern frontend development, authenticated backend APIs, database-driven retrieval, workflow orchestration, and LLM-powered response generation.

---

## Table of Contents

1. [Project Overview](#project-overview)
2. [Problem Statement](#problem-statement)
3. [Key Features](#key-features)
4. [Supported Support Categories](#supported-support-categories)
5. [System Architecture](#system-architecture)
6. [Mermaid Architecture Diagram](#mermaid-architecture-diagram)
7. [End-to-End Data Flow](#end-to-end-data-flow)
8. [Technology Stack](#technology-stack)
9. [Complete Project Structure](#complete-project-structure)
10. [Prerequisites](#prerequisites)
11. [Installation Instructions](#installation-instructions)
12. [Backend Configuration](#backend-configuration)
13. [Frontend Configuration](#frontend-configuration)
14. [n8n Workflow Setup](#n8n-workflow-setup)
15. [Ollama Model Setup](#ollama-model-setup)
16. [SQLite Initialization and Fictional Seed Data](#sqlite-initialization-and-fictional-seed-data)
17. [Full Application Startup Sequence](#full-application-startup-sequence)
18. [API Endpoints](#api-endpoints)
19. [Authentication](#authentication)
20. [Testing](#testing)
21. [Error Handling and Fallbacks](#error-handling-and-fallbacks)
22. [Security Considerations](#security-considerations)
23. [Known Limitations](#known-limitations)
24. [Deployment Considerations](#deployment-considerations)
25. [Future Improvements](#future-improvements)
26. [Troubleshooting](#troubleshooting)

---

## 1. Project Overview

NexusSupport AI is a complete full-stack customer support automation suite. It bridges the gap between modern conversational web frontends and enterprise workflow automation engines (n8n), supported by a high-performance Python FastAPI backend and local LLM intelligence via Ollama (`llama3.2:3b`).

---

## 2. Problem Statement

Traditional customer support operations struggle with high ticket volumes, repetitive inquiries (order tracking, refund policies, product specs), and slow response times. Cloud-based LLM APIs introduce privacy risks, per-token costs, and latency.

**NexusSupport AI solves this by providing:**
- Automated intent classification and category routing.
- Context-grounded response generation referencing structured database entities.
- Full offline capability using local Ollama models (`llama3.2:3b`).
- Robust visual debugging and workflow inspection via n8n.

---

## 3. Key Features

- **Responsive React Chat Interface:** Modern Tailwind CSS UI supporting session management, order ID extraction, and interactive message bubbles.
- **FastAPI REST Backend:** Structured SQLAlchemy models, Pydantic validation, SQLite database storage, and secure `X-API-Key` authentication.
- **n8n Workflow Orchestration:** Visual pipelines for input normalization, AI classification, context fetching, and LLM synthesis.
- **Local LLM Integration:** Powered by Ollama running `llama3.2:3b` for fast, private inference.
- **Seeded Enterprise Entities:** Pre-configured mock data for customers, orders, products, and FAQs.

---

## 4. Supported Support Categories

The platform classifies and handles five distinct support categories:
1. `order_issue` — Tracking, shipping status, delivery delays, and missing package investigations.
2. `refund_request` — Return policies, eligibility checks, and refund status tracking.
3. `delivery_issue` — Damaged goods, wrong items received, and courier disputes.
4. `product_inquiry` — Technical specifications, compatibility, warranties, and stock availability.
5. `general_support` — Account settings, login assistance, company policies, and general inquiries.

---

## 5. System Architecture

The system follows a decoupled multi-tier architecture:
- **Client Tier:** React + Vite single-page application communicating via REST APIs and webhooks.
- **Orchestration Tier:** n8n workflow engine managing message routing, classification, and execution nodes.
- **Backend Tier:** FastAPI service handling database queries, context retrieval, and security validation.
- **Persistence Tier:** SQLite database managed via SQLAlchemy ORM.
- **AI Tier:** Local Ollama server running `llama3.2:3b`.

---

## 6. Mermaid Architecture Diagram

```mermaid
graph TD
    User([Customer / User]) -->|Interacts via Chat UI| Frontend[React + Vite Frontend]
    Frontend -->|Sends Webhook POST| n8n[n8n Workflow Automation]
    n8n -->|Normalizes Input| Classifier[AI Intent Classifier (llama3.2:3b)]
    Classifier -->|Routes Category| Router{Category Router}
    Router -->|Fetches Context| FastAPI[FastAPI Backend Server]
    FastAPI -->|Queries ORM| SQLite[(SQLite Database / SQLAlchemy)]
    SQLite -->|Returns Records| FastAPI
    FastAPI -->|JSON Context Response| n8n
    n8n -->|Generates Response| Ollama[Ollama LLM (llama3.2:3b)]
    Ollama -->|Final Support Answer| n8n
    n8n -->|Webhook JSON Response| Frontend
    Frontend -->|Displays Message| User
```

---

## 7. End-to-End Data Flow

1. **User Input:** Customer types a message in the React chat interface (e.g., *"Where is my order ORD-1002?"*).
2. **Order ID Extraction:** Frontend automatically parses message text to extract order references.
3. **Webhook Dispatch:** Frontend sends POST payload containing message, customer ID, and extracted order ID to n8n webhook.
4. **Normalization & Classification:** n8n normalizes the payload and uses the AI Intent Classifier node to determine the support category (`order_issue`).
5. **Context Retrieval:** n8n queries FastAPI `/api/support/context` endpoint with secure `X-API-Key` headers.
6. **Database Lookup:** FastAPI queries SQLite database for matching customer profile, order status, and product details.
7. **LLM Synthesis:** Retrieved context is passed alongside the customer message to Ollama (`llama3.2:3b`) for grounded response generation.
8. **Client Rendering:** n8n responds to the webhook, and the React frontend renders the rich support response.

---

## 8. Technology Stack

- **Frontend:** React 18, TypeScript, Vite, Tailwind CSS, Lucide Icons.
- **Backend:** Python 3.11+, FastAPI, Uvicorn, SQLAlchemy, Pydantic, Pytest.
- **Orchestration:** n8n (Self-hosted workflow automation).
- **AI / LLM:** Ollama (`llama3.2:3b`).
- **Database:** SQLite (Relational storage with SQLAlchemy ORM).

---

## 9. Complete Project Structure

```
nexussupport-ai/
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── ChatArea.tsx
│   │   │   ├── ChatInput.tsx
│   │   │   ├── MessageBubble.tsx
│   │   │   ├── Sidebar.tsx
│   │   │   ├── TypingIndicator.tsx
│   │   │   └── WelcomeScreen.tsx
│   │   ├── services/
│   │   │   └── n8nService.ts
│   │   ├── App.tsx
│   │   ├── index.css
│   │   ├── main.tsx
│   │   └── types.ts
│   ├── public/
│   ├── .env.example
│   ├── package.json
│   ├── package-lock.json
│   ├── postcss.config.cjs
│   ├── tailwind.config.cjs
│   ├── tsconfig.json
│   ├── vite.config.ts
│   └── README.md
│
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── config.py
│   │   ├── database.py
│   │   ├── main.py
│   │   ├── models.py
│   │   ├── schemas.py
│   │   └── services.py
│   ├── tests/
│   │   └── test_support.py
│   ├── .env.example
│   ├── COMPLETION_STATUS.md
│   ├── pytest.ini
│   ├── requirements.txt
│   ├── seed.py
│   └── README.md
│
├── n8n/
│   ├── workflow.json
│   └── README.md
│
├── docs/
│   ├── architecture.md
│   └── setup-guide.md
│
├── .gitignore
└── README.md
```

---

## 10. Prerequisites

Before setting up the project, ensure you have installed:
- **Node.js** (v18+ recommended)
- **Python** (v3.10 or v3.11+)
- **n8n** (Desktop app or Docker container)
- **Ollama** (Installed locally with `llama3.2:3b` pulled)

---

## 11. Installation Instructions

Clone the repository and prepare your local workspace:

```bash
git clone https://github.com/hafizabdulaziz/nexussupport-ai.git
cd nexussupport-ai
```

---

## 12. Backend Configuration

1. Navigate to the backend directory:
   ```bash
   cd backend
   ```
2. Create and activate a Python virtual environment:
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Configure environment variables (`.env`):
   ```bash
   cp .env.example .env
   ```
   Set your secure API key and database URL.
5. Seed the SQLite database with fictional records:
   ```bash
   python seed.py
   ```
6. Run the FastAPI development server:
   ```bash
   uvicorn app.main:app --reload --port 8000
   ```

---

## 13. Frontend Configuration

1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```
2. Install dependencies:
   ```bash
   npm install
   ```
3. Configure environment variables (`.env`):
   ```bash
   cp .env.example .env
   ```
   Set your n8n webhook URL.
4. Run the frontend development server:
   ```bash
   npm run dev
   ```

---

## 14. n8n Workflow Setup

1. Open your n8n instance.
2. Import `n8n/workflow.json`.
3. Configure the HTTP Request node to point to your FastAPI endpoint (`http://localhost:8000/api/support/context`).
4. Add a Header Auth credential with `X-API-Key` matching your backend `.env`.
5. Activate the workflow.

---

## 15. Ollama Model Setup

1. Ensure Ollama is running locally:
   ```bash
   ollama serve
   ```
2. Pull the required model:
   ```bash
   ollama pull llama3.2:3b
   ```

---

## 16. SQLite Initialization and Fictional Seed Data

The `backend/seed.py` script populates SQLite with realistic fictional data:
- **Customers:** Sarah Jenkins, Alex Morgan, etc.
- **Orders:** `ORD-1001` to `ORD-1005` with status indicators.
- **Products:** Mechanical Keyboard, Wireless Mouse, UltraWide Monitor.
- **FAQs:** Return window policies, shipping timelines, warranty claims.

---

## 17. Full Application Startup Sequence

To run the complete platform locally:
1. Start Ollama: `ollama serve`
2. Start Backend FastAPI: `uvicorn app.main:app --reload --port 8000`
3. Start n8n Workflow Engine.
4. Start Frontend React App: `npm run dev`

---

## 18. API Endpoints

- `GET /api/health` — System health check.
- `POST /api/support/context` — Retrieves database-backed context for customer support queries (requires `X-API-Key`).
- `GET /api/support/faq` — Retrieves knowledge base FAQs.

---

## 19. Authentication

The FastAPI backend enforces secure API key authentication via the `X-API-Key` request header. Unauthenticated requests are rejected with a `403 Forbidden` response.

---

## 20. Testing

Run backend unit and integration tests using pytest:

```bash
cd backend
python -m pytest
```

---

## 21. Error Handling and Fallbacks

- **Database Errors:** Handled via clean SQLAlchemy transaction rollbacks and descriptive HTTPException responses.
- **LLM / n8n Timeouts:** Frontend provides retry mechanisms and fallback messages when webhook connection fails.
- **Missing Order IDs:** Graceful handling when customers do not specify an order reference.

---

## 22. Security Considerations

- API keys stored in environment variables.
- CORS restricted to configured origins.
- Parameterized queries via SQLAlchemy ORM to prevent SQL injection.

---

## 23. Known Limitations

- V1 does not execute automated order modifications or refunds.
- V1 does not feature persistent server-side conversational memory across browser sessions.
- Current setup is configured and verified for local execution.

---

## 24. Deployment Considerations

Deployment to a production environment requires:
- Appropriate service URLs and domain configuration.
- Secure model hosting (e.g., dedicated Ollama cluster or cloud inference).
- Persistent database migration handling.
- Webhook SSL/TLS configuration (HTTPS) and strict CORS policies.

---

## 25. Future Improvements

- Persistent PostgreSQL migration support.
- Live streaming token responses via Server-Sent Events (SSE).
- Human-in-the-loop agent escalation dashboard.

---

## 26. Troubleshooting

- **CORS Issues:** Ensure frontend URL is correctly listed in FastAPI CORS origins.
- **Ollama Connection Refused:** Verify Ollama is active on port 11434 (`ollama serve`).
- **n8n Webhook Errors:** Verify webhook path and active workflow status.

---

## License

This project is open-source and available under the [MIT License](LICENSE).
