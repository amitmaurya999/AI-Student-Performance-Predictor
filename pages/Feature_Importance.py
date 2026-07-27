import streamlit as st
import pandas as pd
import joblib
import plotly.express as px
from utils.style import load_css

load_css()

st.set_page_config(
    page_title="Feature Importance",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Feature Importance")

model = joblib.load("models/student_model.pkl")

df = pd.read_csv("dataset/student_performance.csv")

df["Gender"] = df["Gender"].map({
    "Male": 0,
    "Female": 1
})

df["Extra_Activities"] = df["Extra_Activities"].map({
    "No": 0,
    "Yes": 1
})

X = df.drop(
    columns=[
        "Student_ID",
        "Final_Performance"
    ]
)

importance = pd.DataFrame(
    {
        "Feature": X.columns,
        "Importance": model.feature_importances_
    }
)

importance = importance.sort_values(
    by="Importance",
    ascending=False
)

fig = px.bar(
    importance,
    x="Importance",
    y="Feature",
    orientation="h",
    color="Importance",
    title="Feature Importance"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

st.dataframe(
    importance,
    use_container_width=True,
    hide_index=True
)