def calculate_score(skills_count: int, projects_count: int) -> int:
    total = skills_count + projects_count
    print(f"Resume Score: {total}")
    return total


if __name__ == "__main__":
    skills = 5
    projects = 3
    print(f"Skills: {skills}")
    print(f"Projects: {projects}")
    calculate_score(skills, projects)