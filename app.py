import streamlit as st
from utils.style import load_css

st.set_page_config(
    page_title="AI Student Performance Predictor",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

load_css()

with st.sidebar:

    st.image("images/logo.png", width=140)

    st.title("🎓 AI Predictor")

    st.markdown("---")

    st.write("### Navigation")

    st.info("""
🏠 Dashboard

🎯 Prediction

📅 Attendance

⚠️ Risk Analysis

ℹ️ About Project
""")

    st.markdown("---")

    st.write("### Technology")

    st.success("""
Python

Machine Learning

Scikit-Learn

Pandas

Streamlit

Plotly
""")

st.title("🎓 AI-Powered Student Performance Predictor")

st.markdown("---")

st.markdown("""
## Welcome

Predict student academic performance using Artificial Intelligence and Machine Learning.

Use the sidebar to navigate through the application.
""")