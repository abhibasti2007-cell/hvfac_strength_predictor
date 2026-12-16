import streamlit as st
import joblib
import pandas as pd

st.set_page_config(
    page_title="HVFAC Strength Predictor",
    page_icon="🏗️",
    layout="centered"
)

model = joblib.load("HVFAC_Random_Forest_Model.pkl")

st.title("🏗️ HVFAC Compressive Strength Predictor")
st.write(
    "Machine Learning Based Prediction of 28-Day "
    "Compressive Strength of High Volume Fly Ash Concrete."
)

st.divider()
st.subheader("Enter Concrete Mix Parameters")
st.caption("Enter all material quantities in the specified units.")
st.markdown("### 🧱 Concrete Materials")

cement = st.number_input("Cement (kg/m³)", min_value=0.0, value=400.0)
coarse = st.number_input("Coarse Aggregate (kg/m³)", min_value=0.0, value=1157.0)
fine = st.number_input("Fine Aggregate (kg/m³)", min_value=0.0, value=660.0)
water = st.number_input("Water (kg)", min_value=0.0, value=160.0)
fly_ash = st.number_input("Fly Ash (kg/m³)", min_value=0.0, value=25.0)
st.markdown("### 🧪 Chemical Admixture")
superplasticizer = st.number_input("Superplasticizer", min_value=0.0, value=0.0)

if st.button("Predict Compressive Strength"):
    input_data = pd.DataFrame([[
        cement, coarse, fine, water, fly_ash, superplasticizer
    ]], columns=[
        "Cement (kg/m3 )",
        "Coarse aggregate(kg/m3)",
        "Fine aggregate kg/m3)",
        "Water (kg)",
        "Fly Ash",
        "Superplasticizer"
    ])

    prediction = model.predict(input_data)

    st.success(
        f"Predicted 28-Day Compressive Strength: {prediction[0]:.2f} MPa"
    )
