from fastapi import FastAPI
from fastapi import HTTPException
from fastapi import Body

from fastapi.middleware.cors import CORSMiddleware

from fastapi.staticfiles import StaticFiles

from app.data_store import ClaimDataStore
from app.classifier import classify_claim
from app.agent import ClaimInvestigationAgent
from app.chatbot import InvestigatorChatbot
from app.validator import validate_ai_response
from app.prompt_experiments import run_prompt_experiment
from app.tools import update_claim_status


app = FastAPI(
    title="ClaimSense",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

store = ClaimDataStore()
agent = ClaimInvestigationAgent()
bot = InvestigatorChatbot()


# ------------------------------------------------
# Health
# ------------------------------------------------

@app.get("/api/health")
def health():

    return {
        "status": "healthy",
        "application": "ClaimSense"
    }


# ------------------------------------------------
# All Claims
# ------------------------------------------------

@app.get("/api/claims")
def get_claims():

    return store.get_all_claims()


# ------------------------------------------------
# Single Claim
# ------------------------------------------------

@app.get("/api/claims/{claim_id}")
def get_claim(claim_id: str):

    claim = store.get_claim(claim_id)

    if not claim:
        raise HTTPException(
            status_code=404,
            detail="Claim not found"
        )

    return claim


# ------------------------------------------------
# Create Claim
# ------------------------------------------------

@app.post("/api/claims")
def create_claim(
    claim_data: dict = Body(...)
):

    if "claim_id" not in claim_data:

        raise HTTPException(
            status_code=400,
            detail="claim_id is required"
        )

    existing = store.get_claim(
        claim_data["claim_id"]
    )

    if existing:

        raise HTTPException(
            status_code=400,
            detail="Claim already exists"
        )

    store.add_claim(claim_data)

    return {
        "success": True,
        "claim_id":
        claim_data["claim_id"]
    }


# ------------------------------------------------
# Analyze Claim
# ------------------------------------------------

@app.post(
    "/api/claims/{claim_id}/analyse"
)
def analyze_claim(
    claim_id: str
):

    claim = store.get_claim(
        claim_id
    )

    if not claim:

        raise HTTPException(
            status_code=404,
            detail="Claim not found"
        )

    analysis = classify_claim(
        claim
    )

    return {
        "claim_id":
        claim_id,

        "analysis":
        analysis
    }


# ------------------------------------------------
# Agent Investigation
# ------------------------------------------------

@app.post(
    "/api/claims/{claim_id}/investigate"
)
def investigate_claim(
    claim_id: str
):

    result = (
        agent.investigate(
            claim_id
        )
    )

    return result


# ------------------------------------------------
# Chat Endpoint
# ------------------------------------------------

@app.post("/api/chat")
def chat(
    request: dict = Body(...)
):

    message = request.get(
        "message",
        ""
    )

    response = (
        bot.process_message(
            message
        )
    )

    return response


# ------------------------------------------------
# Decision Endpoint
# ------------------------------------------------

@app.post(
    "/api/claims/{claim_id}/decision"
)
def claim_decision(
    claim_id: str,
    request: dict = Body(...)
):

    status = request.get(
        "status"
    )

    confirmed = request.get(
        "confirmed",
        False
    )

    result = (
        update_claim_status(
            claim_id,
            status,
            confirmed
        )
    )

    return result


# ------------------------------------------------
# AI Validation Endpoint
# ------------------------------------------------

@app.post(
    "/api/validate-ai"
)
def validate_ai(
    request: dict = Body(...)
):

    raw_response = (
        request.get(
            "response",
            ""
        )
    )

    result = validate_ai_response(
        raw_response
    )

    return result


# ------------------------------------------------
# Prompt Experiments
# ------------------------------------------------

@app.get(
    "/api/experiments/prompts"
)
def prompt_experiments():

    return (
        run_prompt_experiment()
    )


# ------------------------------------------------
# Dashboard Stats
# ------------------------------------------------

@app.get(
    "/api/dashboard"
)
def dashboard():

    claims = (
        store.get_all_claims()
    )

    total = len(claims)

    awaiting_review = 0

    high_risk = 0

    missing_docs = 0

    for claim in claims:

        if (
            claim[
                "investigation_status"
            ]
            in [
                "Pending Review",
                "Under Review"
            ]
        ):
            awaiting_review += 1

        analysis = (
            classify_claim(
                claim
            )
        )

        if (
            analysis[
                "risk_level"
            ]
            == "HIGH"
        ):
            high_risk += 1

        if len(
            analysis[
                "missing_information"
            ]
        ):
            missing_docs += 1

    return {
        "total_claims":
        total,

        "awaiting_review":
        awaiting_review,

        "high_risk_claims":
        high_risk,

        "claims_missing_documents":
        missing_docs
    }


# ------------------------------------------------
# Serve Frontend
# ------------------------------------------------

try:

    app.mount(
        "/",
        StaticFiles(
            directory="ui",
            html=True
        ),
        name="ui"
    )

except Exception:
    pass