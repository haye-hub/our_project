import streamlit as st
import pickle
import numpy as np

st.set_page_config(page_title="Salary Prediction", layout="centered")

st.title("💼 Salary Prediction App")

# Load model
model = pickle.load(open("model.pkl", "rb"))

# Input
experience = st.number_input(
    "Years of Experience",
    min_value=0.0,
    max_value=50.0,
    step=0.5
)

# Button
if st.button("Predict Salary"):
    prediction = model.predict([[experience]])
    st.success(f"Predicted Salary: ${prediction[0]:,.2f}")
