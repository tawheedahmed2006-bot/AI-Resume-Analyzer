
from pypdf import PdfReader

reader = PdfReader("resume.pdf")

resume = ""

for page in reader.pages:
    resume += page.extract_text() or ""

skills = [
    "Python",
    "Java",
    "SQL",
    "HTML",
    "CSS",
    "JavaScript",
    "MongoDB",
    "MySQL",
    "OpenCV",
    "Arduino",
    "Machine Learning",
    "Django",
    "Data Science"
]

found_skills = []

for skill in skills:
    if skill.lower() in resume.lower():
        found_skills.append(skill)

skill_score = (len(found_skills) / len(skills)) * 100

sections = [
    "Education",
    "Skills",
    "Projects",
    "Experience",
    "Certifications"
]

found_sections = []

missing_sections = []

for section in sections:
    if section.lower() in resume.lower():
        found_sections.append(section)
    else:
        missing_sections.append(section)

completeness = (len(found_sections) / len(sections)) * 100

print("\n========== FINAL RESUME ANALYSIS ==========")

print("\nSKILL ANALYSIS")
print("Skills Found:", len(found_skills))
print("Total Skills:", len(skills))
print("Skill Match:", round(skill_score, 2), "%")

print("\nRESUME COMPLETENESS")
print("Sections Found:", len(found_sections))
print("Total Sections:", len(sections))
print("Completeness:", round(completeness, 2), "%")

print("\nMISSING SECTIONS")
for section in missing_sections:
    print("-", section)

print("\nFINAL RECOMMENDATIONS")
if missing_sections:
    print("Add the missing resume sections.")

if skill_score < 80:
    print("Improve your technical skills.")

print("Include relevant projects and certifications.")
print("\n==========================================")

with open("resume_analysis_report.txt", "w") as file:
    file.write("FINAL RESUME ANALYSIS\n")
    file.write("=====================\n")

    file.write("Skill Match: " + str(round(skill_score, 2)) + "%\n")
    file.write("Resume Completeness: " + str(round(completeness, 2)) + "%\n")

    file.write("\nMissing Sections:\n")

    for section in missing_sections:
        file.write("- " + section + "\n")

print("\nReport saved successfully!")
