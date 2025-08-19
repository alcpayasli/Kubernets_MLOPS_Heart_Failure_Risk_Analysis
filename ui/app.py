import streamlit as st
import requests

import os
API_URL = os.getenv("API_URL", "http://localhost:8000/predict")

st.title("Heart Failure Prediction Application")

st.write("Please fill out the form below:")

form = st.form(key="prediction_form")
age = form.number_input("Age", min_value=1, max_value=120, value=50)
anaemia = form.selectbox("Anaemia", ["No", "Yes"])
cpk = form.number_input("Creatinine Phosphokinase", min_value=0.0, value=100.0)
diabetes = form.selectbox("Diabetes", ["No", "Yes"])
ef = form.number_input("Ejection Fraction", min_value=0.0, max_value=100.0, value=20.0)
hbp = form.selectbox("High Blood Pressure", ["No", "Yes"])
platelets = form.number_input("Platelets", min_value=0.0, value=200000.0)
serum_creatinine = form.number_input("Serum Creatinine", min_value=0.0, value=1.0)
serum_sodium = form.number_input("Serum Sodium", min_value=0.0, value=130.0)
sex = form.selectbox("Sex", ["Male", "Female"])
smoking = form.selectbox("Smoking", ["No", "Yes"])
time = form.number_input("Follow-up Time (days)", min_value=1, value=5)

submit = form.form_submit_button("Predict")

if submit:
    data = {
        "Age": age,
        "Anaemia": anaemia,
        "CreatininePhosphokinase": cpk,
        "Diabetes": diabetes,
        "EjectionFraction": ef,
        "HighBloodPressure": hbp,
        "Platelets": platelets,
        "SerumCreatinine": serum_creatinine,
        "SerumSodium": serum_sodium,
        "Sex": sex,
        "Smoking": smoking,
        "Time": time
    }
    try:
        response = requests.post(API_URL, json=data)
        if response.status_code == 200:
            prediction = response.json()["prediction"]
            st.success(f"Model Prediction: {prediction}")
        else:
            st.error("Unexpected response from the API.")
    except Exception as e:
        st.error(f"Could not connect to the API: {e}")