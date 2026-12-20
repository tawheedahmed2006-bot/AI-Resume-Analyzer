
resume = "I have experience in Python, Java, SQL and HTML"

required_skills = [
    "Python",
    "Java",
    "SQL",
    "HTML",
    "Machine Learning"
]

total_found = 0

for skill in required_skills:
    if skill in resume:
        print(skill + ": Found")
        total_found += 1
    else:
        print(skill + ": Not Found")

print("Total Skills Found:", total_found)
