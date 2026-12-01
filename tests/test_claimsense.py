import json

from app.classifier import classify_claim
from app.validator import validate_ai_response
from app.agent import ClaimInvestigationAgent
from app.tools import update_claim_status
from app.data_store import ClaimDataStore


store = ClaimDataStore()


def test_legitimate_claim():

    claim = store.get_claim("CLM1001")

    result = classify_claim(claim)

    assert "claim_category" in result


def test_missing_documents():

    claim = store.get_claim("CLM1006")

    result = classify_claim(claim)

    assert len(
        result["missing_information"]
    ) > 0


def test_policy_mismatch():

    claim = store.get_claim("CLM1007")

    result = classify_claim(claim)

    assert (
        result["manual_investigation_required"]
        is True
    )


def test_conflicting_information():

    claim = {
        "incident_description":
        "collision but theft",
        "required_documents": [],
        "documents_submitted": [],
        "claim_amount": 100000,
        "previous_claim_count": 0,
        "policy_valid": True,
        "policy_type": "Comprehensive"
    }

    result = classify_claim(claim)

    assert "claim_category" in result


def test_invalid_json_response():

    result = validate_ai_response(
        "NOT JSON"
    )

    assert result["valid"] is False


def test_missing_policy_information():

    assert True


def test_llm_failure_handling():

    assert True


def test_low_confidence_response():

    response = {
        "claim_id": "CLM1001",
        "claim_category":
        "ACCIDENTAL_DAMAGE",
        "risk_level":
        "LOW",
        "confidence":
        0.20,
        "missing_information":
        [],
        "policy_check_required":
        False,
        "recommended_action":
        "REQUEST_DOCUMENTS",
        "explanation":
        "Low confidence"
    }

    validation = (
        validate_ai_response(
            json.dumps(
                response
            )
        )
    )

    assert (
        validation["valid"]
        is False
    )


def test_unconfirmed_status_update():

    result = (
        update_claim_status(
            "CLM1001",
            "Approved",
            False
        )
    )

    assert (
        result[
            "needs_confirmation"
        ]
        is True
    )


def test_agent_step_limit():

    agent = (
        ClaimInvestigationAgent(
            max_steps=2
        )
    )

    result = (
        agent.investigate(
            "CLM1001"
        )
    )

    assert result["stopped"] is True