import json
import time
import logging

from app.config import settings

logger = logging.getLogger(__name__)


class LLMClient:

    def __init__(self):
        self.provider = settings.MODEL_PROVIDER
        self.total_requests = 0
        self.total_tokens = 0

    def _simulate_response(self, prompt: str):

        self.total_requests += 1

        return json.dumps(
            {
                "claim_id": "SIMULATION",
                "claim_category": "ACCIDENTAL_DAMAGE",
                "risk_level": "LOW",
                "confidence": 0.92,
                "missing_information": [],
                "policy_check_required": False,
                "recommended_action":
                "APPROVE_FOR_PAYOUT_REVIEW",
                "explanation":
                "Generated in simulation mode."
            }
        )

    def generate(self, prompt: str):

        try:

            if self.provider == "simulation":
                return self._simulate_response(prompt)

            raise NotImplementedError(
                "Real LLM provider not configured."
            )

        except Exception as ex:

            logger.error(
                f"LLM Error: {str(ex)}"
            )

            raise

    def inject_timeout(self):

        time.sleep(
            settings.TIMEOUT + 1
        )

    def inject_malformed_response(self):

        return "THIS IS NOT JSON"

    def usage_stats(self):

        return {
            "requests":
            self.total_requests,

            "tokens":
            self.total_tokens
        }
