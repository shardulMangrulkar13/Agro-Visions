from fastapi import FastAPI
import joblib
import pandas as pd

app = FastAPI()
model = joblib.load('crop_model.pkl')

@app.get("/")
def read_root():
    return {"message": "Crop Yield Prediction API is running"}

@app.get("/predict")
def predict_yield(rainfall: float, area: float, crop: str, soil_n: float, soil_p: float, soil_k: float, soil_ph: float):
    # Prepare input
    df = pd.DataFrame({
        'Rainfall_mm':[rainfall],
        'Area_ha':[area],
        'Soil_N':[soil_n],
        'Soil_P':[soil_p],
        'Soil_K':[soil_k],
        'Soil_pH':[soil_ph]
    })

    # Encode crop type
    crops = ['Crop_Type_Maize','Crop_Type_Rice','Crop_Type_Wheat']
    for c in crops:
        df[c] = [1 if c.split('_')[1].lower() == crop.lower() else 0]

    pred = model.predict(df)[0]

    # Recommendations (example thresholds)
    recommendations = []
    if pred < 50:
        recommendations.append("Increase irrigation")
    if soil_n < 50:
        recommendations.append("Add Nitrogen fertilizer")
    if soil_p < 30:
        recommendations.append("Add Phosphorus fertilizer")
    if soil_k < 40:
        recommendations.append("Add Potassium fertilizer")
    
    return {"Predicted_Yield": round(pred,2), "Recommendations": recommendations}
