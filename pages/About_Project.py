import streamlit as st
from utils.style import load_css

st.set_page_config(
    page_title="About Project",
    page_icon="ℹ️",
    layout="wide"
)

load_css()

st.title("ℹ️ About Project")

st.markdown("---")

st.header("Project Title")

st.success("AI-Powered Student Performance Predictor")

st.markdown("---")

st.header("Objective")

st.write("""
The objective of this project is to predict student academic performance
using Machine Learning based on attendance, study hours,
previous marks, assignments, internal marks,
class participation and extracurricular activities.
""")

st.markdown("---")

st.header("Technologies Used")

col1, col2 = st.columns(2)

with col1:

    st.info("""
Python

Pandas

NumPy

Scikit-Learn
""")

with col2:

    st.info("""
Streamlit

Plotly

Matplotlib

Joblib
""")

st.markdown("---")

st.header("Machine Learning Workflow")

st.code("""
Student Dataset
        ↓
Data Cleaning
        ↓
Feature Engineering
        ↓
Train Test Split
        ↓
Random Forest Regressor
        ↓
Model Prediction
        ↓
Streamlit Dashboard
""")

st.markdown("---")

st.header("Project Features")

st.success("""
✅ Student Performance Prediction

✅ Attendance Analysis

✅ Risk Prediction

✅ Interactive Dashboard

✅ Machine Learning Model

✅ Data Visualization
""")

st.markdown("---")

st.header("Future Enhancements")

st.warning("""
• Student Login

• Faculty Dashboard

• Email Notification

• Cloud Database

• Real-time Prediction

• Deep Learning Model
""")

st.markdown("---")

st.header("Project Developed By")

st.info("""
Name : Your Name

Course : B.Tech CSE (AI)

Major Project

Year : 2026
""")