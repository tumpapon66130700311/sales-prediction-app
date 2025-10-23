import streamlit as st
import pandas as pd
import joblib

# Load model
model = joblib.load('model-reg-66130700311.pkl')

st.title("📊 Sales Prediction App")
st.write("Enter advertising budget to predict sales:")

youtube = st.number_input("YouTube", min_value=0.0)
tiktok = st.number_input("TikTok", min_value=0.0)
instagram = st.number_input("Instagram", min_value=0.0)

if st.button("Predict Sales"):
    new_data = pd.DataFrame({
        'youtube': [youtube],
        'tiktok': [tiktok],
        'instagram': [instagram]
    })
    prediction = model.predict(new_data)
    st.success(f"Estimated Sales: {round(prediction[0], 2)}")
