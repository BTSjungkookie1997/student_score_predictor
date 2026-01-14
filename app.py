import streamlit as st
import pickle
import numpy as np

st.title("📘 Student Score Predictor")

# Load model
with open("student_model.pkl", "rb") as f:
    model = pickle.load(f)

hours = st.slider("Hours studied per day", 0.0, 12.0, 5.0)
# attendance = st.slider("Attendance percentage", 0.0, 100.0, 75.0)

if st.button("Predict Score"):
    input_data = np.array([[hours]])
    prediction = model.predict(input_data)
    if prediction>[100.00]:
        prediction=[100.00]

    st.success(f"🎯 Predicted Exam Score: {prediction[0]:.2f}")
