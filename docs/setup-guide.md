# NexusSupport AI — Comprehensive Setup Guide

This guide provides step-by-step instructions for setting up, configuring, and running **NexusSupport AI** locally.

---

## Step 1: System Requirements

Ensure your local development environment has:
- **Node.js** (v18 or higher)
- **Python** (v3.10 or v3.11+)
- **Ollama** (Running locally)
- **n8n** (Desktop or self-hosted instance)

---

## Step 2: Clone Repository

```bash
git clone https://github.com/hafizabdulaziz/nexussupport-ai.git
cd nexussupport-ai
```

---

## Step 3: Backend Setup & Seeding

1. Navigate to backend:
   ```bash
   cd backend
   ```
2. Create and activate virtual environment:
   ```bash
   python -m venv venv
   # Windows:
   venv\Scripts\activate
   # macOS/Linux:
   source venv/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Configure environment:
   ```bash
   cp .env.example .env
   ```
5. Seed SQLite database:
   ```bash
   python seed.py
   ```
6. Start FastAPI server:
   ```bash
   uvicorn app.main:app --reload --port 8000
   ```

---

## Step 4: Ollama Model Setup

1. Start Ollama:
   ```bash
   ollama serve
   ```
2. Pull `llama3.2:3b`:
   ```bash
   ollama pull llama3.2:3b
   ```

---

## Step 5: n8n Workflow Configuration

1. Open n8n.
2. Import `n8n/workflow.json`.
3. Configure HTTP Request node headers (`X-API-Key`).
4. Activate the workflow.

---

## Step 6: Frontend Setup & Startup

1. Navigate to frontend:
   ```bash
   cd frontend
   ```
2. Install dependencies:
   ```bash
   npm install
   ```
3. Configure environment:
   ```bash
   cp .env.example .env
   ```
4. Start development server:
   ```bash
   npm run dev
   ```
