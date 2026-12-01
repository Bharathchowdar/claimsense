import json
from pathlib import Path
from typing import Dict, List, Optional

DATA_FILE = Path("data/claims.json")


class ClaimDataStore:
    def __init__(self, data_file: Path = DATA_FILE):
        self.data_file = data_file

    def load_claims(self) -> List[Dict]:
        if not self.data_file.exists():
            return []

        with open(self.data_file, "r", encoding="utf-8") as f:
            return json.load(f)

    def save_claims(self, claims: List[Dict]):
        with open(self.data_file, "w", encoding="utf-8") as f:
            json.dump(claims, f, indent=2)

    def get_all_claims(self):
        return self.load_claims()

    def get_claim(self, claim_id: str) -> Optional[Dict]:
        claims = self.load_claims()

        for claim in claims:
            if claim["claim_id"] == claim_id:
                return claim

        return None

    def add_claim(self, claim_data: Dict):
        claims = self.load_claims()
        claims.append(claim_data)
        self.save_claims(claims)

    def update_status(self, claim_id: str, new_status: str):
        claims = self.load_claims()

        for claim in claims:
            if claim["claim_id"] == claim_id:
                claim["investigation_status"] = new_status

        self.save_claims(claims)

    def add_note(
        self,
        claim_id: str,
        note: Dict
    ):
        claims = self.load_claims()

        for claim in claims:

            if claim["claim_id"] == claim_id:

                if "investigator_notes" not in claim:
                    claim["investigator_notes"] = []

                claim["investigator_notes"].append(note)

        self.save_claims(claims)
