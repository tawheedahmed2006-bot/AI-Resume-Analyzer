
def generate_suggestions(required_skills, resume_skills):

    missing_skills = []

    for skill in required_skills:

        if skill not in resume_skills:
            missing_skills.append(skill)

    suggestions = []

    for skill in missing_skills:
        suggestions.append("Consider learning " + skill)

    return suggestions


required_skills = ["Python", "Java", "SQL", "Machine Learning", "Deep Learning"]

resume_skills = ["Python", "Java", "SQL"]

suggestions = generate_suggestions(required_skills, resume_skills)

print("===== RESUME IMPROVEMENT SUGGESTIONS =====")

for suggestion in suggestions:
    print(suggestion)
