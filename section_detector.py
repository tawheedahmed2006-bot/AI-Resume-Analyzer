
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

print("===== RESUME SECTION DETECTOR =====")

for section in sections:
    if section.lower() in resume.lower():
        print(section + ": Found")
    else:
        print(section + ": Not Found")
