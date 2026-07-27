import streamlit as st
import joblib
import pandas as pd
from utils.style import load_css
from utils.pdf_report import generate_report

load_css()

model = joblib.load("models/student_model.pkl")

st.set_page_config(
    page_title="Student Performance Prediction",
    page_icon="🎯",
    layout="wide"
)

st.title("🎯 Student Performance Prediction")

col1, col2 = st.columns(2)

with col1:

    gender = st.selectbox(
        "Gender",
        ["Male", "Female"]
    )

    age = st.slider(
        "Age",
        18,
        25,
        20
    )

    attendance = st.slider(
        "Attendance %",
        50,
        100,
        80
    )

    study_hours = st.slider(
        "Study Hours",
        1.0,
        8.0,
        3.0
    )

    previous_marks = st.slider(
        "Previous Marks",
        40,
        100,
        70
    )

with col2:

    assignment = st.slider(
        "Assignment Score",
        40,
        100,
        70
    )

    internal = st.slider(
        "Internal Marks",
        40,
        100,
        70
    )

    participation = st.slider(
        "Class Participation",
        1,
        10,
        5
    )

    extra = st.selectbox(
        "Extra Activities",
        ["No", "Yes"]
    )

st.markdown("")

if st.button("Predict Performance"):

    gender_value = 0 if gender == "Male" else 1
    extra_value = 0 if extra == "No" else 1

    sample = pd.DataFrame(
        [[
            gender_value,
            age,
            attendance,
            study_hours,
            previous_marks,
            assignment,
            internal,
            participation,
            extra_value
        ]],
        columns=[
            "Gender",
            "Age",
            "Attendance",
            "Study_Hours",
            "Previous_Marks",
            "Assignment_Score",
            "Internal_Marks",
            "Class_Participation",
            "Extra_Activities"
        ]
    )

    prediction = model.predict(sample)[0]

    if prediction >= 90:
        grade = "A+"
    elif prediction >= 80:
        grade = "A"
    elif prediction >= 70:
        grade = "B"
    elif prediction >= 60:
        grade = "C"
    else:
        grade = "D"

    status = "Pass" if prediction >= 40 else "Fail"

    if prediction >= 80:
        risk = "Low Risk"
        color = "#22C55E"

    elif prediction >= 60:
        risk = "Medium Risk"
        color = "#F59E0B"

    else:
        risk = "High Risk"
        color = "#EF4444"

    st.markdown("---")

    st.markdown(
        f"""
        <div style="
        background:{color};
        padding:25px;
        border-radius:15px;
        color:white;
        text-align:center;
        ">

        <h2>Prediction Result</h2>

        <h1>{prediction:.2f}%</h1>

        <h3>Grade : {grade}</h3>

        <h3>Status : {status}</h3>

        <h3>{risk}</h3>

        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("")

    st.subheader("📈 Predicted Performance")

    st.progress(min(int(prediction), 100))

    st.metric(
        "Predicted Score",
        f"{prediction:.2f}%"
    )

    st.markdown("---")

    summary = pd.DataFrame({
        "Parameter": [
            "Gender",
            "Age",
            "Attendance",
            "Study Hours",
            "Previous Marks",
            "Assignment Score",
            "Internal Marks",
            "Class Participation",
            "Extra Activities"
        ],
        "Value": [
            gender,
            age,
            attendance,
            study_hours,
            previous_marks,
            assignment,
            internal,
            participation,
            extra
        ]
    })

    st.subheader("📋 Student Input Summary")

    st.dataframe(
        summary,
        use_container_width=True,
        hide_index=True
    )

    st.markdown("---")

    st.subheader("🎯 Recommendations")

    if prediction >= 90:

        st.success(
            """
Excellent Performance!

✔ Maintain your attendance above 90%.

✔ Continue your current study routine.

✔ Help classmates in group discussions.

✔ Keep practicing regularly.
"""
        )

    elif prediction >= 75:

        st.info(
            """
Good Performance!

✔ Increase study hours slightly.

✔ Revise daily.

✔ Practice previous year question papers.

✔ Focus on difficult subjects.
"""
        )

    elif prediction >= 60:

        st.warning(
            """
Average Performance!

✔ Improve attendance.

✔ Submit assignments on time.

✔ Revise weak topics every day.

✔ Increase study time by 1–2 hours.
"""
        )

    else:

        st.error(
            """
High Academic Risk!

✔ Meet your faculty mentor.

✔ Attend remedial classes.

✔ Increase study hours.

✔ Improve attendance immediately.

✔ Practice every day without skipping.
"""
        )
        
        
generate_report(
    "student_report.pdf",
    prediction,
    grade,
    status,
    risk,
    attendance,
    study_hours,
    previous_marks,
    assignment,
    internal,
    participation,
    extra
)

with open("student_report.pdf", "rb") as pdf:

    st.download_button(
        "📄 Download Prediction Report",
        pdf,
        file_name="Student_Report.pdf",
        mime="application/pdf"
    )        