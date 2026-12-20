text = "Python, HTML, CSS, JavaScript, SQL"

# 1. Convert the text into a list using split()
skills = text.split(", ")

# 2. Print each skill separately
for skill in skills:
    print(skill)

# 3. Count the total skills using len() and print the result
print()
print(f"Total Skills: {len(skills)}")