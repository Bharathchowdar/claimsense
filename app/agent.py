from typing import Dict

from app.tools import (
    get_claim_details,
    get_policy_details,
    check_missing_documents,
    search_policy_documents
)

from app.classifier import (
    classify_claim
)


class ClaimInvestigationAgent:

    def __init__(
        self,
        max_steps: int = 8
    ):
        self.max_steps = max_steps
        self.steps_executed = []

    def record_step(
        self,
        step_name,
        data
    ):

        self.steps_executed.append(
            {
                "step":
                step_name,

                "result":
                data
            }
        )

    def investigate(
        self,
        claim_id: str
    ):

        self.steps_executed = []

        step_count = 0

        # STEP 1

        claim = get_claim_details(
            claim_id
        )

        self.record_step(
            "Retrieve Claim",
            claim
        )

        step_count += 1

        if step_count >= self.max_steps:
            return self.stop()

        if "error" in claim:
            return claim

        # STEP 2

        policy = get_policy_details(
            claim_id
        )

        self.record_step(
            "Verify Policy",
            policy
        )

        step_count += 1

        if step_count >= self.max_steps:
            return self.stop()

        # STEP 3

        missing_docs = (
            check_missing_documents(
                claim_id
            )
        )

        self.record_step(
            "Missing Documents",
            missing_docs
        )

        step_count += 1

        if step_count >= self.max_steps:
            return self.stop()

        # STEP 4

        rag_results = (
            search_policy_documents(
                claim[
                    "incident_description"
                ]
            )
        )

        self.record_step(
            "Policy Search",
            rag_results
        )

        step_count += 1

        if step_count >= self.max_steps:
            return self.stop()

        # STEP 5

        analysis = classify_claim(
            claim
        )

        self.record_step(
            "Claim Analysis",
            analysis
        )

        step_count += 1

        if step_count >= self.max_steps:
            return self.stop()

        # STEP 6

        amount_gap = (
            claim["claim_amount"]
            -
            claim["repair_estimate"]
        )

        financial_check = {
            "claim_amount":
            claim["claim_amount"],

            "repair_estimate":
            claim["repair_estimate"],

            "difference":
            amount_gap,

            "previous_claims":
            claim[
                "previous_claim_count"
            ]
        }

        self.record_step(
            "Financial Review",
            financial_check
        )

        step_count += 1

        if step_count >= self.max_steps:
            return self.stop()

        # STEP 7

        summary = {
            "claim_id":
            claim_id,

            "risk":
            analysis[
                "risk_level"
            ],

            "category":
            analysis[
                "claim_category"
            ],

            "missing_documents":
            missing_docs[
                "missing_documents"
            ]
        }

        self.record_step(
            "Investigation Summary",
            summary
        )

        step_count += 1

        if step_count >= self.max_steps:
            return self.stop()

        # STEP 8

        recommendation = (
            self.generate_recommendation(
                analysis,
                missing_docs
            )
        )

        self.record_step(
            "Recommendation",
            recommendation
        )

        step_count += 1

        if step_count >= self.max_steps:
            return self.stop()

        # STEP 9

        checkpoint = {
            "human_approval_required":
            True,

            "message":
            (
                "Investigation complete. "
                "Human approval required "
                "before changing status."
            )
        }

        self.record_step(
            "Human Approval Gate",
            checkpoint
        )

        return {
            "claim_id":
            claim_id,

            "workflow":
            self.steps_executed,

            "recommendation":
            recommendation,

            "approval_gate":
            checkpoint
        }

    def stop(self):

        return {
            "stopped": True,
            "reason":
            "Maximum step limit reached.",
            "steps":
            self.steps_executed
        }

    def generate_recommendation(
        self,
        analysis,
        missing_docs
    ):

        if (
            len(
                missing_docs[
                    "missing_documents"
                ]
            ) > 0
        ):
            return {
                "action":
                "REQUEST_DOCUMENTS",

                "reason":
                "Missing required documents."
            }

        if (
            analysis[
                "risk_level"
            ] == "HIGH"
        ):
            return {
                "action":
                "MANUAL_INVESTIGATION",

                "reason":
                "High risk claim."
            }

        if (
            analysis[
                "risk_level"
            ] == "MEDIUM"
        ):
            return {
                "action":
                "FLAG_MANUAL_REVIEW",

                "reason":
                "Needs investigator review."
            }

        return {
            "action":
            "APPROVE_FOR_PAYOUT_REVIEW",

            "reason":
            "Appears complete but requires human review."
        }