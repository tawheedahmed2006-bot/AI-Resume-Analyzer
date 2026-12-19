
import streamlit as st
from google import genai


def generate_job_recommendations(
    matched_skills,
    missing_skills,
    job_description
):

    client = genai.Client(
        api_key=st.secrets["GEMINI_API_KEY"]
    )

    prompt = f"""
You are an expert AI career advisor.

Analyze the candidate's job compatibility.

JOB DESCRIPTION:
{job_description}

MATCHED SKILLS:
{", ".join(matched_skills) if matched_skills else "None"}

MISSING SKILLS:
{", ".join(missing_skills) if missing_skills else "None"}

Provide the following:

1. Job compatibility explanation.
2. Importance of each missing skill.
3. Learning roadmap for missing skills.
4. Recommended beginner-friendly projects.
5. Recommended learning resources.
6. Final career advice.

Keep the recommendations practical and beginner-friendly.

Do not invent skills or qualifications.
"""

    try:

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )

        return response.text

    except Exception as error:

        return f"AI recommendation failed: {error}"
