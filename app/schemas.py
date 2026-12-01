from pydantic import BaseModel, Field
from typing import List


class AIAnalysisResponse(BaseModel):
    claim_id: str

    claim_category: str

    risk_level: str

    confidence: float = Field(
        ge=0.0,
        le=1.0
    )

    missing_information: List[str]

    policy_check_required: bool

    recommended_action: str

    explanation: str
