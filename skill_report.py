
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

found_skills = []
missing_skills = []

for skill in required_skills:
    if skill.lower() in resume.lower():
        found_skills.append(skill)
    else:
        missing_skills.append(skill)

print("RESUME SKILL REPORT")

print("\nFound Skills:")
for skill in found_skills:
    print(skill)

print("\nMissing Skills:")
for skill in missing_skills:
    print(skill)

print("\nTotal Found:", len(found_skills))
print("Total Missing:", len(missing_skills))
