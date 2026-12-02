from pathlib import Path
import os
import mlflow.sklearn
from dotenv import load_dotenv


# Define the project root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Load environment variables
load_dotenv(BASE_DIR / ".env")

# Get the model path from environment variables
MODEL_PATH = BASE_DIR / os.getenv(
    "MODEL_PATH",
    "models/heart_disease_mlflow_v1"
)


# Function to load the trained model
def load_model():

    # Check if the model exists
    if not MODEL_PATH.exists():
        raise FileNotFoundError(f"Model not found: {MODEL_PATH}")

    # Load the MLflow Pipeline
    model = mlflow.sklearn.load_model(str(MODEL_PATH))

    return model