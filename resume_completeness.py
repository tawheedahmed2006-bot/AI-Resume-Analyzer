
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

found_sections = []

missing_sections = []

for section in sections:
    if section.lower() in resume.lower():
        found_sections.append(section)
    else:
        missing_sections.append(section)

total_sections = len(sections)
found_count = len(found_sections)

completeness = (found_count / total_sections) * 100

print("===== RESUME COMPLETENESS REPORT =====")

print("Sections Found:", found_count)
print("Total Sections:", total_sections)

print("Completeness:", round(completeness, 2), "%")

print("\nMissing Sections:")

for section in missing_sections:
    print("-", section)
