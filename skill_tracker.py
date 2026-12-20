
import streamlit as st
import sqlite3

DATABASE = "users.db"


def get_connection():
    return sqlite3.connect(DATABASE)


def load_progress(user_id):
    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute(
            "SELECT skill, status FROM skill_progress WHERE user_id = ?",
            (user_id,)
        )

        return dict(cursor.fetchall())

    finally:
        connection.close()


def save_progress(user_id, progress):
    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.executemany(
            """
            INSERT INTO skill_progress (user_id, skill, status)
            VALUES (?, ?, ?)
            ON CONFLICT(user_id, skill)
            DO UPDATE SET status = excluded.status
            """,
            [
                (user_id, skill, status)
                for skill, status in progress.items()
            ]
        )

        connection.commit()

    finally:
        connection.close()


def show_skill_tracker(missing_skills, user_id):

    st.divider()
    st.header("📚 My Skill Learning Tracker")

    if not missing_skills:
        st.success("Great! No missing skills to track.")
        return

    st.write(
        "Track your learning progress. "
        "Your progress is saved separately for your account."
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
