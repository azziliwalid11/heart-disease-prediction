from fastapi import FastAPI, HTTPException
from contextlib import asynccontextmanager
from app.model_loader import load_model
from app.schemas import PatientData
import pandas as pd

# Variable that will contain the trained model
model = None


# Load the model when the API starts
@asynccontextmanager
async def lifespan(app: FastAPI):
    global model

    try:
        model = load_model()
        print("Model loaded successfully!")

    except Exception as e:
        model = None
        print(f"Error loading model: {e}")

    yield

    # Release the model when the API stops
    model = None


# Create the FastAPI application
app = FastAPI(
    title="Heart Disease Prediction API",
    description="Machine Learning API for predicting the 10-year risk of coronary heart disease.",
    version="1.0.0",
    lifespan=lifespan
)


# Check if the API is running
@app.get("/health")
def health():
    return {"status": "ok"}


# Check if the model is ready
@app.get("/ready")
def ready():

    if model is None:
        raise HTTPException(
            status_code=503,
            detail="Model is not loaded"
        )

    return {
        "status": "ready",
        "model_loaded": True
    }


# Make a prediction using the trained model
@app.post("/predict")
def predict(patient: PatientData):

    # Check if the model is available
    if model is None:
        raise HTTPException(
            status_code=503,
            detail="Model is not loaded"
        )

    try:
        # Convert validated input into a dictionary
        patient_dict = patient.model_dump()

        # Convert the dictionary into a Pandas DataFrame
        input_data = pd.DataFrame([patient_dict])

        # Predict the target class
        prediction = model.predict(input_data)[0]

        # Calculate the probability of class 1
        probability = model.predict_proba(input_data)[0][1]

        # Return the prediction as a JSON response
        return {
            "prediction": int(prediction),
            "probability": round(float(probability), 4)
        }

    except Exception as e:
        print(f"Prediction error: {e}")

        raise HTTPException(
            status_code=500,
            detail="Prediction failed"
        )