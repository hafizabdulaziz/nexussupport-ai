# NexusSupport AI — System Architecture

## Architectural Overview

NexusSupport AI is designed as a decoupled, multi-tier artificial intelligence automation system. It integrates modern frontend user experiences, enterprise workflow orchestration, asynchronous REST backend services, and local large language models.

---

## Tier Breakdown

### 1. Presentation Tier (Frontend)
- **Technology:** React 18, TypeScript, Vite, Tailwind CSS.
- **Responsibility:** Renders the chat interface, manages conversation sessions locally, parses order references (`ORD-XXXX`), and handles communication with the n8n webhook layer.

### 2. Orchestration Tier (n8n Workflow Engine)
- **Technology:** n8n Workflow Automation Platform.
- **Responsibility:** Receives inbound webhooks, normalizes input payloads, drives intent classification via Ollama, routes queries based on category, fetches backend context, and triggers final LLM synthesis.

### 3. Application & Service Tier (FastAPI Backend)
- **Technology:** Python 3.11+, FastAPI, SQLAlchemy, Pydantic.
- **Responsibility:** Provides secure REST endpoints protected by `X-API-Key` header validation. Executes database queries to retrieve customer profiles, order statuses, product inventories, and FAQ knowledge base articles.

### 4. Persistence Tier (SQLite Database)
- **Technology:** SQLite (Relational Database via SQLAlchemy ORM).
- **Responsibility:** Stores structured mock records for customers, orders, products, and FAQs with zero external database dependencies.

### 5. Intelligence Tier (Local LLM)
- **Technology:** Ollama (`llama3.2:3b`).
- **Responsibility:** Performs zero-latency, private, local intent classification and context-grounded response generation.
