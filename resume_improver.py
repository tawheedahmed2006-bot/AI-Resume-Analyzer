
import streamlit as st
import time
from google import genai


def improve_resume_content(resume_text):

    client = genai.Client(
        api_key=st.secrets["GEMINI_API_KEY"]
    )

    prompt = f"""
You are a professional resume writer and ATS optimization expert.

Improve the following resume content.

RESUME:
{resume_text}

Provide these sections:

1. Improved Professional Summary
   - Write a professional and attractive summary.

2. Improved Technical Skills
   - Organize existing skills clearly.
   - Do not add skills that are not present.

3. Improved Project Descriptions
   - Rewrite project descriptions professionally.
   - Highlight actual technologies and contributions.
   - Do not invent achievements or results.

4. Improved Work Experience
   - Rewrite existing experience professionally.
   - Do not invent responsibilities or employment history.

5. Resume Improvement Suggestions
   - Identify weak areas.
   - Suggest practical improvements.

6. ATS Optimization Suggestions
   - Recommend relevant keywords based on existing experience.
   - Do not add false qualifications.

IMPORTANT:
Never invent education, experience, skills, projects,
certifications, achievements or numerical results.

Only improve the wording and presentation of the
information provided in the original resume.
"""

    for attempt in range(3):

        try:

            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=prompt
            )

            if response.text:
                return response.text

            raise Exception("Gemini returned an empty response.")

        except Exception as error:

            error_message = str(error).upper()

            if "503" in error_message or "UNAVAILABLE" in error_message:

                if attempt < 2:
                    time.sleep(5)
                    continue

                raise Exception(
                    "Gemini is currently busy after 3 attempts. "
                    "Please try again after a few minutes."
                )

            raise Exception(
                f"Gemini resume improvement failed: {error}"
            )
