from skills import SKILLS


def extract_skills(text):

    text = text.lower()

    found = []

    for skill in SKILLS:
        if skill in text:
            found.append(skill)

    return found



def skill_match(resume_skills, jd_skills):

    matched = []
    missing = []

    for skill in jd_skills:

        if skill in resume_skills:
            matched.append(skill)

        else:
            missing.append(skill)


    score = (len(matched) / len(jd_skills)) * 100

    return score, matched, missing