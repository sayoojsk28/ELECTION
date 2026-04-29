import streamlit as st
import requests



st.title("Kerala Election Prediction 2026 🔮")

turnout = st.slider("Turnout %", 50, 100, 75)
margin = st.slider("Margin %", 0, 50, 10)
swing_margin = st.slider("Swing Margin", -20, 20, 0)
swing_turnout = st.slider("Swing Turnout", -10, 10, 0)
urban_choice = st.selectbox("Urban / Rural", ["Urban", "Rural"])

urban = 1 if urban_choice == "Urban" else 0

if st.button("Predict Winner"):
    payload = {
        "Turnout_%": turnout,
        "Margin_%": margin,
        "Swing_Margin": swing_margin,
        "Swing_Turnout": swing_turnout,
        "urban_rural": urban
    }

    res = requests.post("http://127.0.0.1:8000/predict", json=payload)

    st.success(res.json()["prediction"])