def classification_prompt_v1(text: str):

    return f"""
ROLE:
Motor Insurance Claim Analyst

TASK:
Classify insurance claim.

CONTEXT:
{text}

CONSTRAINTS:
Do not approve or reject claim.

OUTPUT:
JSON
"""

def classification_prompt_v2(
    text: str,
    retrieved_context: str
):
    return f"""
ROLE:
Senior Claims Investigation Specialist

TASK:
Classify claim and identify gaps.

CONTEXT:
Claim:
{text}

Policy Context:
{retrieved_context}

CONSTRAINTS:
Never approve or reject.

Highlight missing policy clauses.
Highlight missing documents.

OUTPUT FORMAT:
JSON
"""

def missing_information_prompt(text):

    return f"""
ROLE:
Claims Investigator

TASK:
Identify missing information.

CONTEXT:
{text}

CONSTRAINTS:
Only identify gaps.

OUTPUT:
List
"""

def summary_prompt(text):

    return f"""
ROLE:
Insurance Analyst

TASK:
Summarize incident.

CONTEXT:
{text}

OUTPUT:
Summary
"""

def coverage_prompt(
    claim_text,
    policy_text
):
    return f"""
ROLE:
Policy Coverage Assistant

TASK:
Explain policy relevance.

CLAIM:
{claim_text}

POLICY:
{policy_text}

CONSTRAINT:
No hallucinations.

OUTPUT:
Explanation
"""
def recommendation_prompt(
    claim_text
):
    return f"""
ROLE:
Claims Investigator

TASK:
Recommend next step.

CONTEXT:
{claim_text}

CONSTRAINT:
Never approve claim.

OUTPUT:
Recommended Action
"""
