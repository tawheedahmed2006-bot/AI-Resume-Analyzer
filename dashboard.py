
import streamlit as st
import sqlite3
import pandas as pd
import plotly.express as px

DATABASE = "users.db"


def create_dashboard_table():

    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS analysis_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            analysis_type TEXT NOT NULL,
            match_percentage REAL NOT NULL,
            analysis_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()


def save_analysis(user_id, analysis_type, percentage):

    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO analysis_history
        (user_id, analysis_type, match_percentage)
        VALUES (?, ?, ?)
    """, (user_id, analysis_type, percentage))

    connection.commit()
    connection.close()


def show_dashboard(user):

    create_dashboard_table()

    st.title("📊 My Dashboard")

    st.write(f"Welcome back, **{user['name']}**!")

    connection = sqlite3.connect(DATABASE)

    history = pd.read_sql_query(
        """
        SELECT analysis_type, match_percentage, analysis_date
        FROM analysis_history
        WHERE user_id = ?
        ORDER BY id DESC
        """,
        connection,
        params=(user["id"],)
    )

    connection.close()

    total_analyses = len(history)

    average_match = (
        history["match_percentage"].mean()
        if total_analyses > 0 else 0
    )

    latest_match = (
        history.iloc[0]["match_percentage"]
        if total_analyses > 0 else 0
    )

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Analyses",
        total_analyses
    )

    col2.metric(
        "Average Match",
        f"{average_match:.2f}%"
    )

    col3.metric(
        "Latest Match",
        f"{latest_match:.2f}%"
    )

    st.divider()

    st.subheader("📈 Analysis History")

    if total_analyses > 0:

        chart = px.line(
            history.iloc[::-1],
            x="analysis_date",
            y="match_percentage",
            color="analysis_type",
            markers=True,
            title="Your Resume Analysis Progress"
        )

        st.plotly_chart(
            chart,
            use_container_width=True
        )

        st.subheader("📋 Recent Analyses")

        st.dataframe(
            history,
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info(
            "You have not analyzed any resumes yet. "
            "Your analysis history will appear here."
        )
