import streamlit as st
import pandas as pd
from utils.style import load_css

load_css()

st.set_page_config(
    page_title="Dataset Explorer",
    page_icon="📁",
    layout="wide"
)

st.title("📁 Dataset Explorer")

df = pd.read_csv("dataset/student_performance.csv")

st.subheader("Dataset")

st.dataframe(
    df,
    use_container_width=True,
    height=500
)

st.subheader("Dataset Shape")

st.write(df.shape)

st.subheader("Columns")

st.write(df.columns.tolist())

st.subheader("Statistics")

st.dataframe(
    df.describe(),
    use_container_width=True
)

csv = df.to_csv(index=False)

st.download_button(
    "⬇ Download Dataset",
    csv,
    file_name="student_performance.csv",
    mime="text/csv"
)   