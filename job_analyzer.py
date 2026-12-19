
import requests
from bs4 import BeautifulSoup
import re


def get_job_description(url):

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    try:
        response = requests.get(
            url,
            headers=headers,
            timeout=20
        )

        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        for element in soup(["script", "style", "nav", "footer", "header"]):
            element.decompose()

        description = soup.get_text(separator=" ", strip=True)

        return description if len(description) >= 100 else None

    except requests.exceptions.RequestException:
        return None


def extract_job_skills(description):

    skills = [
        "Python",
        "Java",
        "SQL",
        "Django",
        "Flask",
        "Machine Learning",
        "HTML",
        "CSS",
        "JavaScript",
        "Git",
        "REST API",
        "MongoDB",
        "MySQL",
        "TensorFlow",
        "Scikit-learn",
        "Data Analysis",
        "AWS"
    ]

    found_skills = []

    for skill in skills:

        pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"

        if re.search(pattern, description, re.IGNORECASE):
            found_skills.append(skill)

    return found_skills


def main():

    print("================================")
    print("     AI JOB DESCRIPTION ANALYZER")
    print("================================")

    print("\n1. Analyze using website URL")
    print("2. Enter job description manually")

    choice = input("\nEnter your choice (1 or 2): ")

    if choice == "1":

        url = input("\nEnter Job Posting URL: ")

        print("\nFetching job description...")

        description = get_job_description(url)

        if not description:
            print("\nUnable to fetch job posting.")
            print("Please try manual entry.")
            return

    elif choice == "2":

        print("\nPaste your complete job description below.")
        print("Type END on a new line when finished.")

        lines = []

        while True:
            line = input()

            if line.strip().upper() == "END":
                break

            lines.append(line)

        description = "\n".join(lines)

        if not description.strip():
            print("\nNo job description entered.")
            return

    else:
        print("\nInvalid choice.")
        return

    found_skills = extract_job_skills(description)

    print("\n========== JOB ANALYSIS ==========")

    print("\nRequired Skills Found:")

    for skill in found_skills:
        print("-", skill)

    print("\nTotal Skills Found:", len(found_skills))


if __name__ == "__main__":
    main()
