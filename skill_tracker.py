
import streamlit as st
import json
import os

PROGRESS_FILE = "skill_progress.json"


def load_progress(user_id):

    if os.path.exists(PROGRESS_FILE):

        try:
            with open(PROGRESS_FILE, "r") as file:
                all_progress = json.load(file)

            return all_progress.get(str(user_id), {})

        except (json.JSONDecodeError, OSError):
            return {}

    return {}


def save_progress(user_id, progress):

    all_progress = {}

    if os.path.exists(PROGRESS_FILE):

        try:
            with open(PROGRESS_FILE, "r") as file:
                all_progress = json.load(file)

        except (json.JSONDecodeError, OSError):
            all_progress = {}

    all_progress[str(user_id)] = progress

    with open(PROGRESS_FILE, "w") as file:
        json.dump(all_progress, file, indent=4)


def show_skill_tracker(missing_skills, user_id):

    st.divider()
    st.header("📚 My Skill Learning Tracker")

    if not missing_skills:
        st.success("Great! No missing skills to track.")
        return

    st.write(
        "Track your learning progress. "
        "Your progress will be saved separately for your account."
    )

    session_key = f"saved_skill_progress_{user_id}"

    if session_key not in st.session_state:
        st.session_state[session_key] = load_progress(user_id)

    progress = st.session_state[session_key]

    completed = 0

    for skill in missing_skills:

        key = f"skill_status_{user_id}_{skill}"

        if key not in st.session_state:
            st.session_state[key] = progress.get(
                skill, "Not Started"
            )

        col1, col2 = st.columns([2, 2])

        with col1:
            st.write(f"**{skill}**")

        with col2:
            status = st.selectbox(
                f"Status for {skill}",
                ["Not Started", "In Progress", "Completed"],
                key=key,
                label_visibility="collapsed"
            )

        progress[skill] = status

        if status == "Completed":
            completed += 1

    save_progress(user_id, progress)

    total = len(missing_skills)
    percentage = (completed / total) * 100

    st.divider()
    st.subheader("📊 Learning Progress")

    st.progress(percentage / 100)

    st.write(f"Completed: {completed} / {total} skills")

    st.metric(
        "Overall Completion",
        f"{percentage:.1f}%"
    )

    st.success("Your learning progress has been saved!")
