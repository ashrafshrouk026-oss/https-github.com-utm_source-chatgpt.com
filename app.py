
import streamlit as st
import pandas as pd
import joblib

# Load trained model
model = joblib.load("model.pkl")

# Page configuration
st.set_page_config(
    page_title="Smart Home Electricity Predictor",
    page_icon="⚡",
    layout="centered"
)

# Main title
st.title("⚡ Smart Home Electricity Predictor")

st.write(
    "Predict your home's daily electricity consumption "
    "using Machine Learning."
)

st.divider()

# User inputs
st.subheader("Enter Your Home Information")

temperature = st.number_input(
    "Outdoor Temperature (°C)", value=25.0
)

family = st.number_input(
    "Family Members", min_value=1, value=4
)

ac = st.number_input(
    "AC Usage Hours", min_value=0.0, value=6.0
)

fan = st.number_input(
    "Fan Usage Hours", min_value=0.0, value=8.0
)

refrigerator = st.number_input(
    "Refrigerator Usage Hours", min_value=0.0, value=24.0
)

washing = st.number_input(
    "Washing Machine Usage Hours", min_value=0.0, value=1.0
)

lighting = st.number_input(
    "Lighting Hours", min_value=0.0, value=6.0
)

# Prediction button
if st.button("Predict Electricity Consumption"):

    input_data = pd.DataFrame([{
        "Outdoor_Temperature_C": temperature,
        "Family_Members": family,
        "AC_Usage_Hours": ac,
        "Fan_Usage_Hours": fan,
        "Refrigerator_Usage_Hours": refrigerator,
        "Washing_Machine_Usage_Hours": washing,
        "Lighting_Hours": lighting
    }])

    prediction = model.predict(input_data)

    st.success(
        f"Predicted Daily Consumption: {prediction[0]:.2f} kWh"
    )
