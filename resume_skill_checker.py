available_skills = ["Python", "Java", "SQL", "HTML", "CSS", "JavaScript"]

skills_to_check = ["Python", "Java", "SQL", "HTML", "Machine Learning"]

for skill in skills_to_check:
    if skill in available_skills:
        print(f"{skill}: Found")
    else:
        print(f"{skill}: Not Found")