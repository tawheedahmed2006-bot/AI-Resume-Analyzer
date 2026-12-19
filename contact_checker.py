
import re

from pypdf import PdfReader

reader = PdfReader("resume.pdf")

resume = ""

for page in reader.pages:
    resume += page.extract_text() or ""

email = re.search(r'[\w.-]+@[\w.-]+\.\w+', resume)

phone = re.search(r'\+?\d[\d\s-]{8,}\d', resume)

print("===== CONTACT INFORMATION =====")

if email:
    print("Email:", email.group())
else:
    print("Email: Not Found")

if phone:
    print("Phone:", phone.group())
else:
    print("Phone: Not Found")
