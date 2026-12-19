
import streamlit as st
import time
from google import genai


def analyze_resume_with_gemini(resume_text):

    client = genai.Client(
        api_key=st.secrets["GEMINI_API_KEY"]
    )

    prompt = f"""
You are an expert AI Resume Analyzer and career mentor.

Analyze this resume:

{resume_text}

Provide these sections:

1. Overall Resume Evaluation
2. Strong Points
3. Weak Points
4. Missing Technical Skills
5. Personalized Learning Roadmap (Week 1 to Week 4)
6. Three Recommended Projects with technologies and features
7. Suitable Job Roles
8. Resume Improvement Suggestions
9. Professional Conclusion

IMPORTANT:
- Do not invent qualifications or experience.
- Do not assume incorrect education or project dates.
- Mention information that needs verification.
- Give practical, beginner-friendly suggestions.
"""

    for attempt in range(3):

        try:
            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=prompt
            )

            return response.text

        except Exception as e:

            error_message = str(e)

            if "503" in error_message or "UNAVAILABLE" in error_message:

                if attempt < 2:
                    time.sleep(5)
                    continue

                raise Exception(
                    "Gemini is currently busy. Please try again after a few minutes."
                )

            raise e
