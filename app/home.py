import streamlit as st

st.set_page_config(
    page_title="JobSense-AI",
    page_icon="📊",
    layout="wide"
)

st.sidebar.title("JobSense-AI")

page = st.sidebar.radio(
    "Navigation",
    [
        "Home",
        "Dashboard",
        "Resume Matcher"
    ]
)

if page == "Home":

    st.title("📊 JobSense-AI")

    st.markdown("""
# AI Powered Job Market Analytics

Welcome!

Use the sidebar to navigate.

This project provides:

- 📊 Job Market Trends
- 💰 Salary Analysis
- 🧠 Technical Skills
- 🌍 Hiring Locations
- 🏢 Top Companies
- 📈 Interactive Dashboard
""")

elif page == "Dashboard":

    from dashboard import *

elif page == "Resume Matcher":

    st.title("📄 Resume Matcher")

    st.info("Coming Soon")