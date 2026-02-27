import streamlit as st
import pandas as pd
import numpy as np

# ------------------ SESSION STATE ------------------
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "quiz_started" not in st.session_state:
    st.session_state.quiz_started = False
if "score" not in st.session_state:
    st.session_state.score = []
if "answers" not in st.session_state:
    st.session_state.answers = []

# ------------------ LOGIN PAGE ------------------
def login_page():
    st.title("🔐 Adaptive Assessment Login")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        if username == "admin" and password == "1234":
            st.session_state.logged_in = True
            st.success("Login Successful!")
            st.rerun()
        else:
            st.error("Invalid Credentials")

# ------------------ QUIZ QUESTIONS ------------------
questions = [
    {"q": "What is Python?", "options": ["Programming Language", "Snake", "Database", "Hardware"], "ans": 0, "topic": "Programming"},
    {"q": "What is Machine Learning?", "options": ["AI Subset", "Web Design", "DBMS", "OS"], "ans": 0, "topic": "AI"},
    {"q": "Which is used for data analysis?", "options": ["Pandas", "HTML", "CSS", "Photoshop"], "ans": 0, "topic": "Data"},
]

# ------------------ QUIZ PAGE ------------------
def quiz_page():
    st.title("📝 Adaptive Online Assessment")

    if not st.session_state.quiz_started:
        if st.button("Start Assessment 🚀"):
            st.session_state.quiz_started = True
            st.rerun()
    else:
        score = 0
        topics = []

        for i, q in enumerate(questions):
            st.subheader(f"Q{i+1}. {q['q']}")
            choice = st.radio("Select Answer:", q["options"], key=i)
            st.session_state.answers.append(choice)

            if q["options"].index(choice) == q["ans"]:
                score += 1
                topics.append(q["topic"])

        if st.button("Submit Assessment"):
            st.session_state.score = score
            st.session_state.topics = topics
            st.rerun()

# ------------------ RESULT ANALYSIS ------------------
def result_page():
    st.title("📊 Assessment Result")

    score = st.session_state.score
    topics = st.session_state.topics

    st.metric("Total Score", score)

    all_topics = ["Programming", "AI", "Data"]
    strengths = list(set(topics))
    weaknesses = list(set(all_topics) - set(topics))

    st.subheader("💪 Strengths")
    if strengths:
        for s in strengths:
            st.success(s)
    else:
        st.write("No strengths detected")

    st.subheader("⚠️ Weaknesses")
    if weaknesses:
        for w in weaknesses:
            st.error(w)
    else:
        st.write("No weaknesses detected")

# ------------------ MAIN APP FLOW ------------------
st.set_page_config(page_title="Adaptive Assessment Platform", layout="wide")

if not st.session_state.logged_in:
    login_page()
else:
    menu = st.sidebar.selectbox("Navigation", ["Start Assessment", "Results", "Logout"])

    if menu == "Start Assessment":
        quiz_page()

    elif menu == "Results":
        if st.session_state.score == []:
            st.warning("Please complete assessment first!")
        else:
            result_page()

    elif menu == "Logout":
        st.session_state.logged_in = False
        st.session_state.quiz_started = False
        st.session_state.score = []
        st.session_state.answers = []
        st.success("Logged out successfully")
        st.rerun()
