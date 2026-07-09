import streamlit as st

st.set_page_config(
    page_title="JobSense-AI Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 JobSense-AI Dashboard")
st.markdown("### AI Powered Job Market Analytics")

st.divider()

# ===========================
# KPI Cards
# ===========================

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("📄 Total Jobs", "123,849")

with col2:
    st.metric("🏢 Companies", "24,429")

with col3:
    st.metric("💰 Avg Salary", "$205K")

with col4:
    st.metric("🌍 Remote Jobs", "12.3%")