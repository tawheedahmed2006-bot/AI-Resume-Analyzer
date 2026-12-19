
from pypdf import PdfReader

reader = PdfReader("resume.pdf")

resume = ""

for page in reader.pages:
    resume += page.extract_text() or ""

sections = [
    "Education",
    "Skills",
    "Projects",
    "Experience",
    "Certifications"
]

missing_sections = []

for section in sections:
    if section.lower() not in resume.lower():
        missing_sections.append(section)

print("===== RESUME FEEDBACK REPORT =====")

if missing_sections:
    print("\nSuggestions to improve your resume:")

    for section in missing_sections:
        print("- Consider adding a", section, "section.")
else:
    print("\nAll important sections are present!")

print("\nGeneral Recommendations:")
print("- Use clear headings.")
print("- Add relevant projects.")
print("- Include measurable achievements.")
print("- Keep your resume well organized.")
