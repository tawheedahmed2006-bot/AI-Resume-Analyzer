def get_skills() -> list[str]:
    skills = ["Python", "Java", "SQL", "Machine Learning"]
    return skills


skills_list = get_skills()
print(f"Total Skills: {len(skills_list)}")