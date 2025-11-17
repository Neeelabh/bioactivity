from fastapi import FastAPI
import joblib
import numpy as np 


app = FastAPI()
model = joblib.load("model.pkl")



@app.get("/")

def home():
    return{"message":"Model api is running"}

@app.post("/predict")

def predict(features:list):
    x = np.array(features).replace(1,-1)
    
    pred = model.predict(x)[0]
    return{"prediction":float(pred)}