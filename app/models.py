from pydantic import BaseModel
from typing import List, Dict, Any


class InvestigationNote(BaseModel):
    author: str
    note: str
    timestamp: str


class Claim(BaseModel):
    claim_id: str
    customer_name: str

    policy_type: str
    policy_number: str
    policy_valid: bool

    policy_start_date: str
    policy_end_date: str

    incident_date: str
    submission_date: str

    claim_amount: int
    repair_estimate: int

    vehicle_type: str
    vehicle_age_years: int

    incident_description: str

    documents_submitted: List[str]
    required_documents: List[str]

    previous_claim_count: int

    investigation_status: str

    investigator_notes: List[Dict[str, Any]]