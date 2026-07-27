import streamlit as st
import pandas as pd
import plotly.express as px
from utils.style import load_css

st.set_page_config(
    page_title="Attendance Analysis",
    page_icon="📅",
    layout="wide"
)

load_css()

st.title("📅 Attendance Analysis")

df = pd.read_csv("dataset/student_performance.csv")

avg_attendance = df["Attendance"].mean()
highest_attendance = df["Attendance"].max()
lowest_attendance = df["Attendance"].min()

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Average Attendance", f"{avg_attendance:.2f}%")

with col2:
    st.metric("Highest Attendance", f"{highest_attendance}%")

with col3:
    st.metric("Lowest Attendance", f"{lowest_attendance}%")

st.markdown("---")

left, right = st.columns(2)

with left:

    fig = px.histogram(
        df,
        x="Attendance",
        nbins=20,
        title="Attendance Distribution"
    )

    st.plotly_chart(fig, use_container_width=True)

with right:

    fig = px.box(
        df,
        y="Attendance",
        title="Attendance Spread"
    )

    st.plotly_chart(fig, use_container_width=True)

st.markdown("---")

def category(x):
    if x >= 90:
        return "Excellent"
    elif x >= 75:
        return "Good"
    elif x >= 60:
        return "Average"
    else:
        return "Poor"

df["Category"] = df["Attendance"].apply(category)

category_df = (
    df["Category"]
    .value_counts()
    .reset_index()
)

category_df.columns = ["Category", "Students"]

left, right = st.columns(2)

with left:

    fig = px.pie(
        category_df,
        names="Category",
        values="Students",
        title="Attendance Categories"
    )

    st.plotly_chart(fig, use_container_width=True)

with right:

    fig = px.bar(
        category_df,
        x="Category",
        y="Students",
        color="Category",
        title="Students by Attendance Category"
    )

    st.plotly_chart(fig, use_container_width=True)

st.markdown("---")

st.subheader("Attendance Status Checker")

attendance = st.slider(
    "Select Attendance Percentage",
    0,
    100,
    75
)

if attendance >= 90:

    st.success("🟢 Excellent Attendance")

elif attendance >= 75:

    st.info("🔵 Good Attendance")

elif attendance >= 60:

    st.warning("🟡 Average Attendance")

else:

    st.error("🔴 Poor Attendance")

st.markdown("---")

st.subheader("Attendance Improvement Tips")

if attendance >= 90:

    st.success("""
✔ Excellent consistency

✔ Maintain your attendance

✔ Keep participating in classes
""")

elif attendance >= 75:

    st.info("""
✔ Maintain regular attendance

✔ Avoid unnecessary leave

✔ Revise regularly
""")

elif attendance >= 60:

    st.warning("""
✔ Improve attendance

✔ Attend every lecture

✔ Increase classroom participation
""")

else:

    st.error("""
✔ Meet your class mentor

✔ Improve attendance immediately

✔ Avoid missing practical classes

✔ Follow a proper study schedule
""")