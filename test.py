from matcher import extract_skills, skill_match
from semantic import semantic_similarity
from score import final_score

resume = """
Python developer.
I worked with Django, SQL and Machine Learning.
Created web applications.
"""


jd = """
Looking for a Python developer.
Required skills:
Python, SQL, AWS, Docker, Machine Learning.
"""


resume_skills = extract_skills(resume)

jd_skills = extract_skills(jd)


print("Resume Skills:")
print(resume_skills)


print("\nJob Skills:")
print(jd_skills)


score, matched, missing = skill_match(
    resume_skills,
    jd_skills
)


print("\nSkill Score:",score)


print("\nMatched:")
print(matched)


print("\nMissing:")
print(missing)


semantic = semantic_similarity(
    resume,
    jd
)


print("\nSemantic Score:",semantic)

final = final_score(
    score,
    semantic
)

print("\nFinal ATS Score:", final)