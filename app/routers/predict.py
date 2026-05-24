from fastapi import APIRouter, Depends, BackgroundTasks, Request
from sqlalchemy.ext.asyncio import AsyncSession
from app.dependencies import get_db, get_current_user
from app.models.user import User
from app.models.prediction import Prediction
from app.schemas.predict import PredictRequest, PredictResponse
from app.services.ml_service import predict_disease

router = APIRouter(prefix="/predict", tags=["Predict"])

async def save_prediction(db: AsyncSession, user_id, symptoms, disease, confidence):
    prediction = Prediction(
        user_id=user_id,
        symptoms=symptoms,
        predicted_disease=disease,
        confidence=confidence
    )
    db.add(prediction)
    await db.commit()

@router.post("", response_model=PredictResponse)
async def predict(
    request: Request,
    body: PredictRequest,
    background_tasks: BackgroundTasks,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    model = request.app.state.model
    encoder = request.app.state.encoder
    symptoms_list = request.app.state.symptoms_list

    disease, confidence = predict_disease(body.symptoms, model, encoder, symptoms_list)

    background_tasks.add_task(
        save_prediction, db, current_user.id, body.symptoms, disease, confidence
    )

    return PredictResponse(
        predicted_disease=disease,
        confidence=confidence,
        symptoms=body.symptoms
    )

@router.get("/diseases", tags=["Predict"])
async def get_diseases(request: Request):
    encoder = request.app.state.encoder
    diseases = list(encoder.classes_)
    return {"diseases": diseases, "total": len(diseases)}