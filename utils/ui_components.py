# utils/ui_components.py

import streamlit as st
from utils.storage import save_users


def login_ui(users):
    """Login UI."""
    st.title("🔐 Login to ChatOllama")
    tabs = st.tabs(["Login", "Sign Up"])

    with tabs[0]:
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        if st.button("Login"):
            if username in users and users[username]["password"] == password:
                st.session_state.user = username
                st.success(f"Welcome back, {username}!")
                st.rerun()
            else:
                st.error("Invalid username or password.")

    with tabs[1]:
        new_user = st.text_input("Choose a username")
        new_pass = st.text_input("Choose a password", type="password")
        if st.button("Create Account"):
            if new_user in users:
                st.error("Username already exists.")
            elif new_user.strip() == "":
                st.error("Username cannot be empty.")
            else:
                users[new_user] = {"password": new_pass, "conversations": []}
                save_users(users)
                st.session_state.users = users
                st.success("Account created successfully! Please log in.")


def sidebar_ui(username, users):
    """Sidebar with logout and conversation controls."""
    st.sidebar.header(f"👋 {username}")
    if st.sidebar.button("🚪 Logout"):
        st.session_state.user = None
        st.session_state.current_conv = None
        st.rerun()

    if "conversations" not in users[username]:
        users[username]["conversations"] = []

    st.sidebar.subheader("📜 Conversation History")

    if st.sidebar.button("➕ New Conversation"):
        new_id = len(users[username]["conversations"])
        users[username]["conversations"].append({
            "id": new_id,
            "name": f"Chat {new_id + 1}",
            "messages": []
        })
        st.session_state.current_conv = new_id
        save_users(users)

    if "current_conv" not in st.session_state:
        st.session_state.current_conv = None

    for conv in users[username]["conversations"]:
        if st.sidebar.button(conv["name"], key=f"{username}_{conv['id']}"):
            st.session_state.current_conv = conv["id"]
