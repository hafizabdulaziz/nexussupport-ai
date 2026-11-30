# NexusSupport AI — n8n Workflow Automation

The `n8n/workflow.json` file contains the enterprise workflow automation definition for **NexusSupport AI**.

---

## Workflow Architecture & Nodes

1. **When clicking 'Execute workflow' (Manual Trigger):** Allows manual testing of the workflow pipeline.
2. **Production Webhook:** Receives incoming POST requests from the React frontend (`/webhook/support`).
3. **Input Normalization (Code Node):** Standardizes incoming payloads, ensures presence of customer ID, message, and extracted order reference.
4. **AI Intent Classifier (LangChain Agent / Ollama `llama3.2:3b`):** Classifies customer message into one of five support categories:
   - `order_issue`
   - `refund_request`
   - `delivery_issue`
   - `product_inquiry`
   - `general_support`
5. **FastAPI Context Retrieval (HTTP Request Node):** Queries the FastAPI backend (`http://localhost:8000/api/support/context`) with `X-API-Key` authentication to fetch database records (customer profile, order status, product specs, FAQs).
6. **Ollama Response Generation (LangChain Agent / Ollama `llama3.2:3b`):** Synthesizes a professional, context-grounded response.
7. **Respond to Webhook:** Returns the structured JSON response back to the frontend chat client.

---

## Import & Credential Setup

1. Open your n8n instance and create a new workflow.
2. Click **Import from File** and select `n8n/workflow.json`.
3. Create a **Header Auth** credential named `FastAPI Auth` with:
   - Name: `X-API-Key`
   - Value: `<your-backend-api-key>`
4. Assign this credential to the **FastAPI Context Retrieval** HTTP Request node.
5. Activate the workflow and test the webhook endpoint.
