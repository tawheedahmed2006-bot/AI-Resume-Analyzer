
from pypdf import PdfReader

reader = PdfReader("resume.pdf")

resume = ""

for page in reader.pages:
    resume += page.extract_text() or ""

required_skills = [
    "Python",
    "Java",
    "SQL",
    "HTML",
    "CSS",
    "Machine Learning",
    "Django",
    "Data Science",
    "JavaScript",
    "MongoDB",
    "MySQL",
    "OpenCV",
    "Arduino"
]

found_skills = []
missing_skills = []

for skill in required_skills:
    if skill.lower() in resume.lower():
        found_skills.append(skill)
    else:
        missing_skills.append(skill)

score = len(found_skills)
total = len(required_skills)

percentage = (score / total) * 100

print("\n===== AI RESUME ANALYZER =====")

print("\nFOUND SKILLS:")
for skill in found_skills:
    print("-", skill)

print("\nMISSING SKILLS:")
for skill in missing_skills:
    print("-", skill)

print("\n===== RESUME SCORE =====")
print("Skills Found:", score)
print("Total Skills:", total)
print("Skill Match:", round(percentage, 2), "%")
print("\nTEST: NEW CODE IS WORKING")

print("Resume Grade: Good")

print("\n===== RESUME IMPROVEMENT SUGGESTIONS =====")

for skill in missing_skills:
    print("Consider learning:", skill)
print("\n===== RESUME IMPROVEMENT SUGGESTIONS =====")

if len(missing_skills) == 0:
    print("Excellent! No missing skills.")
else:
    print("Consider learning these skills:")

    for skill in missing_skills:
        print("-", skill)

print("\nRecommendation:")
print("Add relevant projects and certifications to strengthen your resume.")
if percentage >= 80:
    grade = "Excellent"
elif percentage >= 60:
    grade = "Good"
elif percentage >= 40:
    grade = "Average"
else:
    grade = "Needs Improvement"

print("Resume Grade:", grade)

print("\n===== RESUME IMPROVEMENT SUGGESTIONS =====")

if len(missing_skills) == 0:
    print("Excellent! No missing skills.")
else:
    print("Consider learning these skills:")

    for skill in missing_skills:
        print("-", skill)

print("\nRecommendation:")
print("Add relevant projects and certifications to strengthen your resume.")