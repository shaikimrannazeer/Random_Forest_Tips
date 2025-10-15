import streamlit as st

import pandas as pd

import requests

st.title("Tip Prediction App")

st.write("Enter the details of your restaurant bill to predict the tip amount.")

# input fields from the user
total_bill = st.number_input("Total Bill", min_value=0.0, format="%.2f")
sex = st.selectbox("Sex", options=["Male", "Female"])
smoker = st.selectbox("Smoker", options=["Yes", "No"])
day = st.selectbox("Day", options=["Thur", "Fri", "Sat", "Sun"])
time = st.selectbox("Time", options=["Lunch", "Dinner"])
size = st.number_input("Size", min_value=1, max_value=6)

if st.button("Predict Tip"):
    # Prepare the input data
    input_data = {
        "total_bill": total_bill,
        "sex": sex,
        "smoker": smoker,
        "day": day,
        "time": time,
        "size": size
    }

    # Make a POST request to the API
    response = requests.post("http://localhost:5000/predict", json=input_data)

    if response.status_code == 200:
        prediction = response.json().get("prediction")
        st.success(f"Predicted Tip: ${prediction:.2f}")
    else:
        st.error("Error occurred while predicting tip.")