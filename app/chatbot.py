import re
from typing import Dict, Any

from app.tools import (
    get_claim_details,
    get_policy_details,
    check_missing_documents,
    search_policy_documents,
    update_claim_status,
    create_investigation_note
)

from app.classifier import classify_claim


class InvestigatorChatbot:

    def __init__(self):
        self.tool_trace = []

    def _trace(
        self,
        tool_name: str,
        result: Any
    ):

        self.tool_trace.append(
            {
                "tool": tool_name,
                "result": result
            }
        )

    def _extract_claim_id(
        self,
        message: str
    ):

        match = re.search(
            r"CLM\d+",
            message.upper()
        )

        if match:
            return match.group()

        return None

    def clear_trace(self):
        self.tool_trace = []

    def get_trace(self):
        return self.tool_trace

    def process_message(
        self,
        message: str
    ) -> Dict:

        self.clear_trace()

        text = message.lower()

        claim_id = self._extract_claim_id(
            message
        )

        # Show claim details

        if (
            "claim details" in text
            or "show claim" in text
        ):

            if not claim_id:
                return {
                    "response":
                    "Please provide a claim ID."
                }

            result = get_claim_details(
                claim_id
            )

            self._trace(
                "get_claim_details",
                result
            )

            return {
                "response": result,
                "tool_trace":
                self.get_trace()
            }

        # Policy

        if "policy" in text:

            if claim_id:

                result = get_policy_details(
                    claim_id
                )

                self._trace(
                    "get_policy_details",
                    result
                )

                return {
                    "response": result,
                    "tool_trace":
                    self.get_trace()
                }

        # Missing documents

        if (
            "missing documents" in text
            or "submitted all mandatory documents" in text
        ):

            if not claim_id:

                return {
                    "response":
                    "Claim ID required."
                }

            result = check_missing_documents(
                claim_id
            )

            self._trace(
                "check_missing_documents",
                result
            )

            return {
                "response": result,
                "tool_trace":
                self.get_trace()
            }

        # High Risk

        if (
            "high risk" in text
            or "why was" in text
        ):

            if not claim_id:
                return {
                    "response":
                    "Claim ID required."
                }

            claim = get_claim_details(
                claim_id
            )

            analysis = classify_claim(
                claim
            )

            self._trace(
                "classify_claim",
                analysis
            )

            return {
                "response":
                analysis,

                "tool_trace":
                self.get_trace()
            }

        # Search policy

        if (
            "find policy" in text
            or "policy information" in text
        ):

            result = search_policy_documents(
                message
            )

            self._trace(
                "search_policy_documents",
                result
            )

            return {
                "response":
                result,

                "tool_trace":
                self.get_trace()
            }

        # Manual Investigation

        if (
            "manual investigation"
            in text
        ):

            from app.data_store import (
                ClaimDataStore
            )

            claims = (
                ClaimDataStore()
                .get_all_claims()
            )

            results = []

            for claim in claims:

                analysis = (
                    classify_claim(
                        claim
                    )
                )

                if analysis[
                    "manual_investigation_required"
                ]:

                    results.append(
                        {
                            "claim_id":
                            claim[
                                "claim_id"
                            ],

                            "risk":
                            analysis[
                                "risk_level"
                            ]
                        }
                    )

            return {
                "response":
                results,

                "tool_trace":
                self.get_trace()
            }

        return {
            "response":
            "I could not determine the request."
        }