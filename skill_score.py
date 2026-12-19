
resume = """
I know Python, Java, SQL and HTML.
I have learned Machine Learning.
"""

required_skills = [
    "Python",
    "Java",
    "SQL",
    "HTML",
    "CSS",
    "Machine Learning",
    "Django",
    "Data Science"
]

score = 0

for skill in required_skills:
    if skill.lower() in resume.lower():
        score += 1

total_skills = len(required_skills)

percentage = (score / total_skills) * 100

print("RESUME SKILL REPORT")
print("Skills Found:", score)
print("Total Required Skills:", total_skills)
print("Skill Score:", percentage, "%")
