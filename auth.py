
import streamlit as st
import sqlite3
import hashlib
import secrets
import re

DATABASE = "users.db"


def get_connection():
    return sqlite3.connect(DATABASE)


def create_users_table():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            salt TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()


def hash_password(password, salt):

    return hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        salt.encode(),
        200000
    ).hex()


def register_user(name, email, password):

    connection = get_connection()
    cursor = connection.cursor()

    salt = secrets.token_hex(16)
    password_hash = hash_password(password, salt)

    try:
        cursor.execute(
            """
            INSERT INTO users (name, email, password_hash, salt)
            VALUES (?, ?, ?, ?)
            """,
            (name, email, password_hash, salt)
        )

        connection.commit()
        return True, "Account created successfully!"

    except sqlite3.IntegrityError:
        return False, "This email is already registered."

    finally:
        connection.close()


def login_user(email, password):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT id, name, password_hash, salt FROM users WHERE email = ?",
        (email,)
    )

    user = cursor.fetchone()
    connection.close()

    if user is None:
        return False, None

    user_id, name, stored_hash, salt = user

    entered_hash = hash_password(password, salt)

    if secrets.compare_digest(entered_hash, stored_hash):
        return True, {
            "id": user_id,
            "name": name,
            "email": email
        }

    return False, None


def show_auth():

    create_users_table()

    if "logged_in_user" in st.session_state:
        user = st.session_state["logged_in_user"]

        st.sidebar.success(f"Welcome, {user['name']}!")

        if st.sidebar.button("Logout"):
            del st.session_state["logged_in_user"]
            st.rerun()

        return True

    st.title("🔐 AI Resume Analyzer")
    st.subheader("Login or Create Your Account")

    choice = st.radio(
        "Choose an option",
        ["Login", "Register"],
        horizontal=True
    )

    if choice == "Register":

        with st.form("registration_form"):

            name = st.text_input("Full Name")
            email = st.text_input("Email Address")
            password = st.text_input(
                "Password",
                type="password"
            )
            confirm_password = st.text_input(
                "Confirm Password",
                type="password"
            )

            submitted = st.form_submit_button("Create Account")

            if submitted:

                name = name.strip()
                email = email.strip().lower()

                if not name or not email or not password:
                    st.error("Please fill in all fields.")

                elif not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
                    st.error("Please enter a valid email address.")

                elif len(password) < 8:
                    st.error("Password must contain at least 8 characters.")

                elif password != confirm_password:
                    st.error("Passwords do not match.")

                else:
                    success, message = register_user(
                        name,
                        email,
                        password
                    )

                    if success:
                        st.success(message)
                        st.info("Now select Login to access your account.")
                    else:
                        st.error(message)

    else:

        with st.form("login_form"):

            email = st.text_input("Email Address")
            password = st.text_input(
                "Password",
                type="password"
            )

            submitted = st.form_submit_button("Login")

            if submitted:

                if not email.strip() or not password:
                    st.error("Please enter your email and password.")

                else:
                    success, user = login_user(
                        email.strip().lower(),
                        password
                    )

                    if success:
                        st.session_state["logged_in_user"] = user
                        st.rerun()
                    else:
                        st.error("Incorrect email or password.")

    return False
