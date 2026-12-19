skills = " python, JAVA, machine learning "

# Remove extra spaces at the start and end, and make everything lowercase
cleaned_skills = skills.strip().lower()

# Fix the spaces around commas so it matches the expected format
cleaned_skills = cleaned_skills.replace(", ", ",").replace(",", ", ")

print(cleaned_skills)