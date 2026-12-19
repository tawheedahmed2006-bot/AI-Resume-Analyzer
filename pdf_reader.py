
from pypdf import PdfReader

reader = PdfReader("resume.pdf")

text = ""

for page_number, page in enumerate(reader.pages, start=1):
    page_text = page.extract_text()

    if page_text:
        text += f"\n\n--- PAGE {page_number} ---\n\n"
        text += page_text
    else:
        print(f"Warning: No text found on page {page_number}")

print("===== COMPLETE RESUME TEXT =====")
print(text)

print("\n===== EXTRACTION SUMMARY =====")
print("Total pages:", len(reader.pages))
print("Total characters:", len(text))
