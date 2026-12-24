# score.py


def final_score(skill_score, semantic_score):

    """
    Calculate final ATS score.

    Weight:
    Skill Match      -> 60%
    Semantic Match   -> 40%
    """

    ats_score = (
        (skill_score * 0.6) +
        (semantic_score * 0.4)
    )

    return round(ats_score, 2)



def score_breakdown(skill_score, semantic_score):

    """
    Provides detailed ATS score explanation.
    """

    skill_part = round(
        skill_score * 0.6,
        2
    )


    semantic_part = round(
        semantic_score * 0.4,
        2
    )


    return {

        "skill_score": skill_score,

        "semantic_score": semantic_score,

        "skill_contribution": skill_part,

        "semantic_contribution": semantic_part

    }