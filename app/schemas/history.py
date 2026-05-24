from pydantic import BaseModel
from typing import List
from uuid import UUID
from datetime import datetime

class PredictionResponse(BaseModel):
    id: UUID
    symptoms: List[str]
    predicted_disease: str
    confidence: float
    created_at: datetime

    class Config:
        from_attributes = True