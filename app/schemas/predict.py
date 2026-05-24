from pydantic import BaseModel
from typing import List

class PredictRequest(BaseModel):
    symptoms: List[str]

class PredictResponse(BaseModel):
    predicted_disease: str
    confidence: float
    symptoms: List[str]