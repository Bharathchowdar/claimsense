# ClaimSense

AI-Powered Motor Insurance Claim Investigation System

---

## Features

- FastAPI Backend
- Claims Repository
- Risk Classification Engine
- Investigation Workflow Agent
- Policy Knowledge Base
- Retrieval Augmented Generation (RAG)
- Investigator Chatbot
- Human Approval Gate
- Prompt Engineering Experiments
- Validation Layer
- Dashboard UI

---

## Installation

### Clone Project

```bash
git clone <repository>
cd claimsense
```

### Create Virtual Environment

```bash
python -m venv venv
```

Activate:

Windows

```bash
venv\Scripts\activate
```

Linux/Mac

```bash
source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Configure Environment

Copy:

```text
.env.example
```

to:

```text
.env
```

Add:

```env
OPENAI_API_KEY=
GEMINI_API_KEY=
MODEL_PROVIDER=simulation
```

---

## Start Application

```bash
python -m uvicorn app.api:app --reload
```

Open:

```text
http://127.0.0.1:8000
```

---

## Run Tests

```bash
pytest
```

---

## API Endpoints

### Health

```text
GET /api/health
```

### Claims

```text
GET /api/claims
```

```text
GET /api/claims/{claim_id}
```

```text
POST /api/claims
```

### Analysis

```text
POST /api/claims/{claim_id}/analyse
```

### Investigation

```text
POST /api/claims/{claim_id}/investigate
```

### Chat

```text
POST /api/chat
```

### Decision

```text
POST /api/claims/{claim_id}/decision
```

---

## Human-In-The-Loop Requirements

ClaimSense never:

- Automatically approves a claim
- Automatically rejects a claim
- Applies status changes without confirmation
- Invents policy coverage

Human approval is always required.

---

## Screenshots

Capture:

- Dashboard
- Investigation
- Chatbot
- Approval workflow

and place inside:

```text
screenshots/
```