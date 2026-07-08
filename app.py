import streamlit as st
import pandas as pd
import joblib

# Load trained model
model = joblib.load("heart_disease_model.pkl")

st.set_page_config(page_title="Heart Disease Prediction", page_icon="❤️")

st.title("❤️ Heart Disease Prediction System")

st.write("Enter the patient's medical details below.")

age = st.number_input("Age", 20, 100, 50)

sex = st.selectbox(
    "Sex",
    ["Female", "Male"]
)

sex = 1 if sex == "Male" else 0

cp = st.selectbox(
    "Chest Pain Type",
    [0,1,2,3]
)

trestbps = st.number_input(
    "Resting Blood Pressure",
    80,
    220,
    120
)

chol = st.number_input(
    "Cholesterol",
    100,
    600,
    240
)

fbs = st.selectbox(
    "Fasting Blood Sugar",
    [0,1]
)

restecg = st.selectbox(
    "Resting ECG",
    [0,1,2]
)

thalach = st.number_input(
    "Maximum Heart Rate",
    60,
    220,
    150
)

exang = st.selectbox(
    "Exercise Induced Angina",
    [0,1]
)

oldpeak = st.number_input(
    "Oldpeak",
    0.0,
    6.5,
    1.0
)

slope = st.selectbox(
    "Slope",
    [0,1,2]
)

ca = st.selectbox(
    "Number of Major Vessels",
    [0,1,2,3,4]
)

thal = st.selectbox(
    "Thal",
    [0,1,2,3]
)

if st.button("Predict"):

    patient = pd.DataFrame([[
        age,
        sex,
        cp,
        trestbps,
        chol,
        fbs,
        restecg,
        thalach,
        exang,
        oldpeak,
        slope,
        ca,
        thal
    ]], columns=[
        "age",
        "sex",
        "cp",
        "trestbps",
        "chol",
        "fbs",
        "restecg",
        "thalach",
        "exang",
        "oldpeak",
        "slope",
        "ca",
        "thal"
    ])

    prediction = model.predict(patient)

    if prediction[0] == 1:

        st.error("⚠️ High Risk of Heart Disease")

    else:

        st.success("✅ No Heart Disease Detected")