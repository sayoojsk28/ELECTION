from fastapi import FastAPI
import pandas as pd
import joblib

app=FastAPI()

model = joblib.load("model.pkl")
le = joblib.load("label_encoder.pkl")

features = ["Turnout_%", "Margin_%", "Swing_Margin", "Swing_Turnout", "urban_rural"]


@app.post("/predict")
def predict(data: dict):
    df = pd.DataFrame([data])
    pred = model.predict(df[features])
    pred_label = le.inverse_transform(pred)
    return {"prediction": pred_label[0]}