from app.prompts import (
    classification_prompt_v1,
    classification_prompt_v2
)


def run_prompt_experiment():

    claim = """
    My car was damaged during flood.
    I drove through waterlogged road.
    Engine stopped working.
    """

    policy_context = """
    Engine protection add-on unknown.
    Surveyor report absent.
    """

    v1 = classification_prompt_v1(claim)

    v2 = classification_prompt_v2(
        claim,
        policy_context
    )

    return {
        "v1_standard": v1,
        "v2_context_grounded": v2
    }


if __name__ == "__main__":

    result = run_prompt_experiment()

    print(result["v1_standard"])

    print("=" * 50)

    print(result["v2_context_grounded"])