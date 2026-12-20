
import streamlit as st
import re
import plotly.express as px
import pandas as pd
from pypdf import PdfReader

from job_portal import extract_job_description
from gemini_analyzer import analyze_resume_with_gemini
from job_match_ai import generate_job_recommendations
from resume_improver import improve_resume_content
from skill_tracker import show_skill_tracker
from auth import show_auth
from dashboard import (
    create_dashboard_table,
    show_dashboard,
    save_analysis
)

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)

if not show_auth():
    st.stop()

create_dashboard_table()
user = st.session_state["logged_in_user"]

st.markdown("""
<style>
.stApp {
    background-color: #101827;
    color: white;
}
h1, h2, h3 {
    color: #60A5FA;
}
div[data-testid="stMetric"] {
    background-color: #1E293B;
    padding: 18px;
    border-radius: 12px;
}
.stButton button {
    background-color: #2563EB;
    color: white;
    border-radius: 8px;
}
</style>
""", unsafe_allow_html=True)

SKILLS = [
    "Python", "Java", "C", "C++", "SQL",
    "HTML", "CSS", "JavaScript", "React",
    "Node.js", "Machine Learning", "Deep Learning",
    "Artificial Intelligence", "Natural Language Processing",
    "Computer Vision", "Data Science", "Data Analysis",
    "Django", "Flask", "FastAPI", "REST API",
    "Git", "GitHub", "Linux", "Docker", "AWS",
    "Azure", "TensorFlow", "PyTorch", "Keras",
    "Scikit-learn", "Pandas", "NumPy", "Matplotlib",
    "Seaborn", "OpenCV", "MongoDB", "MySQL",
    "PostgreSQL", "SQLite", "Power BI", "Excel"
]

ALIASES = {
    "Machine Learning": ["ML"],
    "Deep Learning": ["DL"],
    "Natural Language Processing": ["NLP"],
    "Computer Vision": ["CV"],
    "REST API": ["RESTful API", "REST APIs"],
    "Scikit-learn": ["SKLearn", "Sklearn"],
    "JavaScript": ["JS"],
    "Artificial Intelligence": ["AI"],
    "TensorFlow": ["TF"],
    "PyTorch": ["Torch"],
    "Data Analysis": ["Data Analytics"],
    "PostgreSQL": ["Postgres"],
    "GitHub": ["Git Hub"]
}


def extract_resume_text(uploaded_file):

    reader = PdfReader(uploaded_file)
    text = ""

    for page in reader.pages:
        text += page.extract_text() or ""

    return text


def extract_skills(text, skill_list):

    found_skills = []
    text_lower = text.lower()

    for skill in skill_list:

        terms = [skill] + ALIASES.get(skill, [])

        for term in terms:

            pattern = (
                r"(?<![a-z0-9])"
                + re.escape(term.lower())
                + r"(?![a-z0-9])"
            )

            if re.search(pattern, text_lower):
                found_skills.append(skill)
                break

    return found_skills


def show_skill_chart(found, missing):

    chart_data = pd.DataFrame({
        "Category": ["Matched Skills", "Missing Skills"],
        "Count": [len(found), len(missing)]
    })

    fig = px.pie(
        chart_data,
        names="Category",
        values="Count",
        title="Skill Analysis",
        hole=0.5
    )

    st.plotly_chart(fig, use_container_width=True)


def create_report(title, found, missing, percentage):

    report = f"""
{title}

Match Percentage: {percentage:.2f}%

Matched Skills:
{chr(10).join(found) if found else "None"}

Missing Skills:
{chr(10).join(missing) if missing else "None"}
"""

    return report


# APPLICATION HEADER

st.title("📄 AI-Powered Resume Analyzer")

st.write(f"Welcome, **{user['name']}**!")

st.write(
    "Analyze your resume, discover your skills, "
    "check job compatibility and get AI-powered suggestions."
)


# NAVIGATION

page = st.radio(
    "Choose a Page",
    ["Resume Analyzer", "My Dashboard"],
    horizontal=True
)

if page == "My Dashboard":

    show_dashboard(user)
    st.stop()


# RESUME ANALYZER

mode = st.radio(
    "Choose Analysis Mode",
    [
        "Normal Resume Analysis",
        "Job-Based Resume Analysis"
    ],
    horizontal=True
)

uploaded_file = st.file_uploader(
    "Upload Your Resume (PDF)",
    type=["pdf"]
)


if uploaded_file is not None:

    try:

        resume_text = extract_resume_text(uploaded_file)

        if not resume_text.strip():

            st.error(
                "No readable text found. "
                "Please upload a text-based PDF."
            )

            st.stop()

        st.success(
            "Resume uploaded and text extracted successfully!"
        )

        resume_skills = extract_skills(
            resume_text,
            SKILLS
        )


        # NORMAL RESUME ANALYSIS

        if mode == "Normal Resume Analysis":

            st.header("📊 Resume Analysis")

            total_skills = len(SKILLS)
            found_count = len(resume_skills)

            percentage = (
                found_count / total_skills * 100
                if total_skills else 0
            )

            col1, col2, col3 = st.columns(3)

            col1.metric("Skills Found", found_count)
            col2.metric("Skills Checked", total_skills)
            col3.metric("Skill Coverage", f"{percentage:.2f}%")

            missing_skills = [
                skill for skill in SKILLS
                if skill not in resume_skills
            ]

            show_skill_chart(
                resume_skills,
                missing_skills
            )

            st.subheader("✅ Skills Found")

            if resume_skills:
                st.write(", ".join(resume_skills))
            else:
                st.info("No predefined skills were detected.")

            st.subheader("📌 Skills to Consider Adding")
            st.write(", ".join(missing_skills))

            report = create_report(
                "NORMAL RESUME ANALYSIS REPORT",
                resume_skills,
                missing_skills,
                percentage
            )

            st.download_button(
                "⬇️ Download Resume Report",
                report,
                file_name="resume_analysis_report.txt"
            )

            st.caption(
                "Skill coverage is based on the application's "
                "predefined skill list. It is not an overall "
                "resume quality score."
            )

            st.divider()

            if st.button("💾 Save Analysis to My Dashboard"):

                save_analysis(
                    user["id"],
                    "Normal Resume",
                    percentage
                )

                st.success(
                    "Your analysis has been saved to your dashboard!"
                )

            st.divider()

            # PER-USER SKILL TRACKER
            show_skill_tracker(missing_skills, user["id"])


        # JOB-BASED RESUME ANALYSIS

        else:

            st.header("🎯 Job-Based Resume Analysis")

            input_method = st.radio(
                "How would you like to provide the job details?",
                [
                    "Job Posting URL",
                    "Paste Job Description"
                ],
                horizontal=True
            )

            job_description = ""

            if input_method == "Job Posting URL":

                job_url = st.text_input(
                    "Enter the job posting URL",
                    placeholder="https://example.com/jobs/..."
                )

                if st.button("🔍 Analyze Job Posting"):

                    if not job_url.strip():

                        st.warning(
                            "Please enter a job posting URL."
                        )

                    else:

                        with st.spinner(
                            "Reading the job posting..."
                        ):

                            job_description = extract_job_description(
                                job_url.strip()
                            )

                        if job_description:

                            st.session_state["job_description"] = (
                                job_description
                            )

                            st.success(
                                "Job description extracted successfully!"
                            )

                        else:

                            st.error(
                                "Could not extract the job description. "
                                "Try pasting it manually instead."
                            )

                job_description = st.session_state.get(
                    "job_description",
                    ""
                )

            else:

                job_description = st.text_area(
                    "Paste the complete job description here",
                    height=250,
                    placeholder="Paste the job description..."
                )


            # COMPARE RESUME WITH JOB

            if st.button("📊 Compare My Resume With This Job"):

                if not job_description.strip():

                    st.warning(
                        "Please provide a job description first."
                    )

                else:

                    job_skills = extract_skills(
                        job_description,
                        SKILLS
                    )

                    if not job_skills:

                        st.warning(
                            "No recognized skills were detected "
                            "in the job description. "
                            "Try adding more job details."
                        )

                    else:

                        matched_skills = [
                            skill for skill in job_skills
                            if skill in resume_skills
                        ]

                        missing_skills = [
                            skill for skill in job_skills
                            if skill not in resume_skills
                        ]

                        percentage = (
                            len(matched_skills)
                            / len(job_skills)
                            * 100
                        )

                        st.session_state["job_results"] = {
                            "required": job_skills,
                            "matched": matched_skills,
                            "missing": missing_skills,
                            "percentage": percentage,
                            "job_description": job_description
                        }

                        save_analysis(
                            user["id"],
                            "Job-Based Resume",
                            percentage
                        )

                        st.success(
                            "Job analysis saved to your dashboard!"
                        )


            # DISPLAY JOB RESULTS

            if "job_results" in st.session_state:

                results = st.session_state["job_results"]

                st.subheader("📈 Job Match Report")

                col1, col2, col3 = st.columns(3)

                col1.metric(
                    "Required Skills",
                    len(results["required"])
                )

                col2.metric(
                    "Matched Skills",
                    len(results["matched"])
                )

                col3.metric(
                    "Job Match",
                    f'{results["percentage"]:.2f}%'
                )

                show_skill_chart(
                    results["matched"],
                    results["missing"]
                )

                st.subheader("✅ Matched Skills")

                if results["matched"]:
                    st.write(", ".join(results["matched"]))
                else:
                    st.info("No matching skills found.")

                st.subheader("❌ Missing Skills")

                if results["missing"]:
                    st.write(", ".join(results["missing"]))
                else:
                    st.success(
                        "You have all the detected required skills!"
                    )

                st.subheader("💡 Recommendations")

                if results["missing"]:

                    st.write(
                        "Focus on learning these skills: "
                        + ", ".join(results["missing"])
                    )

                else:

                    st.success(
                        "Your resume contains all the skills "
                        "detected in this job description."
                    )

                report = create_report(
                    "JOB MATCH REPORT",
                    results["matched"],
                    results["missing"],
                    results["percentage"]
                )

                st.download_button(
                    "⬇️ Download Job Match Report",
                    report,
                    file_name="job_match_report.txt"
                )


                # GEMINI AI JOB RECOMMENDATIONS

                st.divider()

                st.header("🤖 AI-Powered Job Recommendations")

                st.write(
                    "Get personalized learning recommendations "
                    "based on the skills required by this job."
                )

                if st.button("✨ Generate AI Job Recommendations"):

                    with st.spinner(
                        "Gemini AI is preparing your recommendations..."
                    ):

                        try:

                            recommendations = generate_job_recommendations(
                                results["matched"],
                                results["missing"],
                                results["job_description"]
                            )

                            st.session_state["job_ai_recommendations"] = (
                                recommendations
                            )

                        except Exception as error:

                            st.error(
                                f"AI recommendation failed: {error}"
                            )

                if "job_ai_recommendations" in st.session_state:

                    st.success(
                        "AI Job Recommendations Generated!"
                    )

                    st.markdown(
                        st.session_state["job_ai_recommendations"]
                    )

                    st.download_button(
                        "⬇️ Download AI Job Recommendations",
                        st.session_state["job_ai_recommendations"],
                        file_name="AI_job_recommendations.txt"
                    )

                st.divider()

                # PER-USER SKILL TRACKER
                show_skill_tracker(results["missing"], user["id"])


        # GENERAL GEMINI RESUME ANALYSIS

        st.divider()

        st.header("🤖 AI Resume Improvement Suggestions")

        st.write(
            "Let Gemini AI analyze your resume and provide "
            "personalized improvement suggestions."
        )

        if st.button("✨ Generate AI Resume Suggestions"):

            try:

                with st.spinner(
                    "Gemini AI is analyzing your resume..."
                ):

                    ai_result = analyze_resume_with_gemini(
                        resume_text
                    )

                    st.session_state["ai_resume_result"] = ai_result

            except Exception as error:

                st.error(
                    f"Gemini AI analysis failed: {error}"
                )

        if "ai_resume_result" in st.session_state:

            st.success("AI Resume Analysis Completed!")

            st.markdown(
                st.session_state["ai_resume_result"]
            )

            st.download_button(
                "⬇️ Download AI Suggestions",
                st.session_state["ai_resume_result"],
                file_name="AI_resume_suggestions.txt"
            )


        # AI RESUME CONTENT IMPROVER

        st.divider()

        st.header("📝 AI Resume Content Improver")

        st.write(
            "Use Gemini AI to rewrite your resume content "
            "in a professional and ATS-friendly format. "
            "The AI will improve your wording without inventing "
            "skills, qualifications or experience."
        )

        if st.button("✨ Improve My Resume Content"):

            try:

                with st.spinner(
                    "Gemini AI is improving your resume content..."
                ):

                    improved_content = improve_resume_content(
                        resume_text
                    )

                    st.session_state["improved_resume_content"] = (
                        improved_content
                    )

            except Exception as error:

                st.error(
                    f"Resume improvement failed: {error}"
                )

        if "improved_resume_content" in st.session_state:

            st.success("Your improved resume content is ready!")

            st.markdown(
                st.session_state["improved_resume_content"]
            )

            st.download_button(
                "⬇️ Download Improved Resume Content",
                st.session_state["improved_resume_content"],
                file_name="improved_resume_content.txt"
            )


    except Exception as error:

        st.error(
            f"Something went wrong: {error}"
        )

else:

    st.info("👆 Upload your resume PDF to get started.")

