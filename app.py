import streamlit as st
import joblib
import numpy as np

model = joblib.load("model.pkl")

st.title("Student Performance Prediction System")

st.write("Enter student details to predict the final score.")

hours = st.number_input(
    "Hours Studied",
    min_value=0,
    max_value=12,
    value=5
)

attendance = st.number_input(
    "Attendance (%)",
    min_value=0,
    max_value=100,
    value=75
)

assignments = st.number_input(
    "Assignments Marks",
    min_value=0,
    max_value=100,
    value=70
)

previous = st.number_input(
    "Previous Marks",
    min_value=0,
    max_value=100,
    value=65
)

if st.button("Predict"):

    input_data = np.array([
        [
            hours,
            attendance,
            assignments,
            previous
        ]
    ])

    prediction = model.predict(input_data)

    st.success(
        f"Predicted Final Score : {prediction[0]:.2f}"
    )