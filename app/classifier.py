from typing import Dict


def classify_claim(claim: Dict):

    description = claim["incident_description"].lower()

    category = "UNCLEAR_INSUFFICIENT_INFO"

    if "flood" in description or "water" in description:
        category = "WATER_DAMAGE"

    elif "collision" in description:
        category = "ACCIDENTAL_DAMAGE"

    elif "own vehicle" in description:
        category = "OWN_DAMAGE"

    elif "third party" in description:
        category = "THIRD_PARTY_DAMAGE"

    missing_info = []

    for doc in claim["required_documents"]:
        if doc not in claim["documents_submitted"]:
            missing_info.append(doc)

    risk_score = 0
    reasons = []

    if claim["claim_amount"] > 300000:
        risk_score += 15
        reasons.append("High claim value")

    if claim["previous_claim_count"] >= 2:
        risk_score += 25
        reasons.append("Frequent historical claims")

    if len(missing_info) > 0:
        risk_score += 25
        reasons.append("Missing documents")

    if not claim["policy_valid"]:
        risk_score += 40
        reasons.append("Invalid policy")

    policy = claim["policy_type"].lower()

    if "third party" in policy and "own vehicle" in description:
        risk_score += 35
        reasons.append(
            "Policy does not cover own damage reimbursement"
        )

    if category == "WATER_DAMAGE":
        risk_score += 20
        reasons.append(
            "Water damage requires coverage verification"
        )

    if risk_score >= 70:
        level = "HIGH"
    elif risk_score >= 40:
        level = "MEDIUM"
    else:
        level = "LOW"

    manual_required = (
        level == "HIGH"
        or len(missing_info) > 0
    )

    return {
        "claim_category": category,
        "risk_score": risk_score,
        "risk_level": level,
        "missing_information": missing_info,
        "manual_investigation_required": manual_required,
        "reasoning": reasons
    }