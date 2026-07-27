import pandas as pd
import random

# Number of students
num_students = 1000

data = []

for i in range(1, num_students + 1):

    gender = random.choice(["Male", "Female"])
    age = random.randint(18, 25)

    attendance = random.randint(50, 100)
    study_hours = round(random.uniform(1, 8), 1)

    previous_marks = random.randint(40, 100)
    assignment_score = random.randint(40, 100)
    internal_marks = random.randint(40, 100)

    class_participation = random.randint(1, 10)

    extra_activities = random.choice(["Yes", "No"])

    
    performance = (
        attendance * 0.20 +
        study_hours * 5 +
        previous_marks * 0.30 +
        assignment_score * 0.20 +
        internal_marks * 0.20 +
        class_participation * 1.5
    )

    if extra_activities == "Yes":
        performance += 2

    # Random Noise
    performance += random.randint(-5, 5)

    performance = max(35, min(100, round(performance)))

    data.append([
        i,
        gender,
        age,
        attendance,
        study_hours,
        previous_marks,
        assignment_score,
        internal_marks,
        class_participation,
        extra_activities,
        performance
    ])

columns = [
    "Student_ID",
    "Gender",
    "Age",
    "Attendance",
    "Study_Hours",
    "Previous_Marks",
    "Assignment_Score",
    "Internal_Marks",
    "Class_Participation",
    "Extra_Activities",
    "Final_Performance"
]

df = pd.DataFrame(data, columns=columns)

df.to_csv("dataset/student_performance.csv", index=False)

print("Dataset Generated Successfully!")
print(df.head())