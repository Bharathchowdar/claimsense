from datetime import datetime

from app.data_store import (
    ClaimDataStore
)

from app.rag import (
    PolicyRAG
)


store = ClaimDataStore()

rag = PolicyRAG()


ALLOWED_STATUS = [
    "Pending Review",
    "Under Review",
    "Documents Requested",
    "Escalated",
    "Approved",
    "Rejected"
]


def get_claim_details(
    claim_id: str
):

    claim = store.get_claim(
        claim_id
    )

    if not claim:
        return {
            "error":
            "Claim not found"
        }

    return claim


def get_policy_details(
    claim_id: str
):

    claim = store.get_claim(
        claim_id
    )

    if not claim:
        return {
            "error":
            "Claim not found"
        }

    return {
        "policy_type":
        claim[
            "policy_type"
        ],

        "policy_number":
        claim[
            "policy_number"
        ],

        "policy_valid":
        claim[
            "policy_valid"
        ],

        "policy_start_date":
        claim[
            "policy_start_date"
        ],

        "policy_end_date":
        claim[
            "policy_end_date"
        ]
    }


def check_missing_documents(
    claim_id: str
):

    claim = store.get_claim(
        claim_id
    )

    if not claim:
        return {
            "error":
            "Claim not found"
        }

    missing = []

    for doc in claim[
        "required_documents"
    ]:

        if doc not in claim[
            "documents_submitted"
        ]:
            missing.append(doc)

    return {
        "claim_id":
        claim_id,

        "missing_documents":
        missing
    }


def search_policy_documents(
    query: str,
    top_k: int = 3
):

    return rag.search(
        query,
        top_k
    )


def update_claim_status(
    claim_id: str,
    new_status: str,
    confirmed: bool = False
):

    if (
        new_status
        not in ALLOWED_STATUS
    ):
        return {
            "error":
            "Invalid status"
        }

    claim = store.get_claim(
        claim_id
    )

    if not claim:
        return {
            "error":
            "Claim not found"
        }

    if not confirmed:

        return {
            "needs_confirmation":
            True,

            "message":
            (
                f"Confirm change "
                f"to '{new_status}'"
            )
        }

    store.update_status(
        claim_id,
        new_status
    )

    return {
        "success":
        True,

        "claim_id":
        claim_id,

        "new_status":
        new_status
    }


def create_investigation_note(
    claim_id: str,
    author: str,
    note: str
):

    claim = store.get_claim(
        claim_id
    )

    if not claim:
        return {
            "error":
            "Claim not found"
        }

    note_object = {
        "author":
        author,

        "note":
        note,

        "timestamp":
        datetime.now()
        .isoformat()
    }

    store.add_note(
        claim_id,
        note_object
    )

    return {
        "success":
        True,

        "note":
        note_object
    }