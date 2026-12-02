from pydantic import BaseModel, Field, ConfigDict


# Define the input data expected by the model
class PatientData(BaseModel):

    # Reject unexpected features and infinite values
    model_config = ConfigDict(extra="forbid", allow_inf_nan=False)

    # Demographic features
    male: int = Field(ge=0, le=1)
    age: int = Field(gt=0)
    education: int = Field(ge=1, le=4)

    # Smoking-related features
    currentSmoker: int = Field(ge=0, le=1)
    cigsPerDay: float = Field(ge=0)

    # Medical history
    BPMeds: int = Field(ge=0, le=1)
    prevalentStroke: int = Field(ge=0, le=1)
    prevalentHyp: int = Field(ge=0, le=1)
    diabetes: int = Field(ge=0, le=1)

    # Clinical measurements
    totChol: float = Field(gt=0)
    sysBP: float = Field(gt=0)
    diaBP: float = Field(gt=0)
    BMI: float = Field(gt=0)
    heartRate: float = Field(gt=0)
    glucose: float = Field(gt=0)