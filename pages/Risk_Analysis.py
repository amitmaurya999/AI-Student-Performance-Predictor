import streamlit as st
import pandas as pd
import plotly.express as px
from utils.style import load_css

st.set_page_config(
    page_title="Risk Analysis",
    page_icon="⚠️",
    layout="wide"
)

load_css()

st.title("⚠️ Student Risk Analysis")

df = pd.read_csv("dataset/student_performance.csv")

def risk(score):

    if score >= 80:
        return "Low Risk"

    elif score >= 60:
        return "Medium Risk"

    else:
        return "High Risk"

df["Risk"] = df["Final_Performance"].apply(risk)

risk_df = (
    df["Risk"]
    .value_counts()
    .reset_index()
)

risk_df.columns = [
    "Risk",
    "Students"
]

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Low Risk",
        len(df[df["Risk"] == "Low Risk"])
    )

with col2:
    st.metric(
        "Medium Risk",
        len(df[df["Risk"] == "Medium Risk"])
    )

with col3:
    st.metric(
        "High Risk",
        len(df[df["Risk"] == "High Risk"])
    )

st.markdown("---")

left, right = st.columns(2)

with left:

    fig = px.bar(
        risk_df,
        x="Risk",
        y="Students",
        color="Risk",
        title="Risk Distribution"
    )

    st.plotly_chart(fig, use_container_width=True)

with right:

    fig = px.pie(
        risk_df,
        names="Risk",
        values="Students",
        title="Student Risk Percentage"
    )

    st.plotly_chart(fig, use_container_width=True)

st.markdown("---")

fig = px.scatter(
    df,
    x="Attendance",
    y="Final_Performance",
    color="Risk",
    title="Attendance vs Performance"
)

st.plotly_chart(fig, use_container_width=True)

st.markdown("---")

st.subheader("Student Risk Checker")

marks = st.slider(
    "Predicted Marks",
    0,
    100,
    70
)

if marks >= 80:

    st.success("🟢 Low Risk Student")

elif marks >= 60:

    st.warning("🟡 Medium Risk Student")

else:

    st.error("🔴 High Risk Student")

st.markdown("---")

st.subheader("Risk Analysis Table")

st.dataframe(
    df[
        [
            "Student_ID",
            "Attendance",
            "Study_Hours",
            "Final_Performance",
            "Risk"
        ]
    ],
    use_container_width=True,
    hide_index=True
)