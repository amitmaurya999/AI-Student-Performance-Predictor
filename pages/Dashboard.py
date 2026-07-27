import streamlit as st
import pandas as pd
import plotly.express as px
from utils.style import load_css

st.set_page_config(
    page_title="Dashboard",
    page_icon="📊",
    layout="wide"
)

load_css()

st.title("📊 Student Performance Dashboard")

df = pd.read_csv("dataset/student_performance.csv")

avg_attendance = df["Attendance"].mean()
avg_marks = df["Final_Performance"].mean()
avg_hours = df["Study_Hours"].mean()

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("👨‍🎓 Total Students", len(df))

with col2:
    st.metric("📅 Avg Attendance", f"{avg_attendance:.1f}%")

with col3:
    st.metric("📚 Avg Performance", f"{avg_marks:.1f}%")

with col4:
    st.metric("⏰ Avg Study Hours", f"{avg_hours:.1f}")

st.markdown("---")

left, right = st.columns(2)

with left:

    fig = px.histogram(
        df,
        x="Final_Performance",
        nbins=20,
        title="Final Performance Distribution"
    )

    st.plotly_chart(fig, use_container_width=True)

with right:

    fig = px.scatter(
        df,
        x="Attendance",
        y="Final_Performance",
        color="Gender",
        title="Attendance vs Performance"
    )

    st.plotly_chart(fig, use_container_width=True)

st.markdown("---")

left, right = st.columns(2)

with left:

    fig = px.box(
        df,
        y="Study_Hours",
        title="Study Hours Distribution"
    )

    st.plotly_chart(fig, use_container_width=True)

with right:

    fig = px.violin(
        df,
        y="Attendance",
        box=True,
        title="Attendance Analysis"
    )

    st.plotly_chart(fig, use_container_width=True)

st.markdown("---")

corr = df.select_dtypes(include="number").corr()

fig = px.imshow(
    corr,
    text_auto=True,
    title="Feature Correlation Heatmap"
)

st.plotly_chart(fig, use_container_width=True)