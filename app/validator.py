import json

from app.schemas import AIAnalysisResponse
from app.data_store import ClaimDataStore


ALLOWED_RISK = {
    "LOW",
    "MEDIUM",
    "HIGH"
}

ALLOWED_ACTIONS = {
    "REQUEST_DOCUMENTS",
    "MANUAL_INVESTIGATION",
    "ESCALATE_POLICY_REVIEW",
    "APPROVE_FOR_PAYOUT_REVIEW",
    "FLAG_MANUAL_REVIEW"
}


def validate_ai_response(
    raw_text: str
):

    errors = []

    try:
        data = json.loads(raw_text)

    except Exception:

        return {
            "valid": False,
            "recommended_action":
            "FLAG_MANUAL_REVIEW",
            "errors":
            ["Invalid JSON"]
        }

    required = [
        "claim_id",
        "claim_category",
        "risk_level",
        "confidence",
        "missing_information",
        "policy_check_required",
        "recommended_action",
        "explanation"
    ]

    for field in required:
        if field not in data:
            errors.append(
                f"Missing field: {field}"
            )

    if errors:
        return {
            "valid": False,
            "recommended_action":
            "FLAG_MANUAL_REVIEW",
            "errors": errors
        }

    if data["risk_level"] not in ALLOWED_RISK:
        errors.append("Invalid risk level")

    if (
        data["recommended_action"]
        not in ALLOWED_ACTIONS
    ):
        errors.append(
            "Invalid recommended action"
        )

    confidence = data["confidence"]

    if (
        confidence < 0
        or confidence > 1
    ):
        errors.append(
            "Confidence outside range"
        )

    store = ClaimDataStore()

    if not store.get_claim(
        data["claim_id"]
    ):
        errors.append(
            "Claim ID not found"
        )

    if confidence < 0.50:
        errors.append(
            "Low confidence response"
        )

    if errors:

        return {
            "valid": False,
            "recommended_action":
            "FLAG_MANUAL_REVIEW",
            "errors": errors
        }

    validated = AIAnalysisResponse(
        **data
    )

    return {
        "valid": True,
        "data": validated.model_dump(),
        "errors": []
    }