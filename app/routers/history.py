from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from typing import List
from app.dependencies import get_db, get_current_user
from app.models.user import User
from app.models.prediction import Prediction
from app.schemas.history import PredictionResponse

router = APIRouter(prefix="/history", tags=["History"])

@router.get("", response_model=List[PredictionResponse])
async def get_history(
    skip: int = 0,
    limit: int = 10,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    result = await db.execute(
        select(Prediction)
        .where(Prediction.user_id == current_user.id)
        .offset(skip)
        .limit(limit)
    )
    return result.scalars().all()

@router.get("/{id}", response_model=PredictionResponse)
async def get_prediction(
    id: str,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    result = await db.execute(
        select(Prediction).where(Prediction.id == id)
    )
    prediction = result.scalar_one_or_none()
    if not prediction:
        raise HTTPException(status_code=404, detail="Prediction not found")
    if str(prediction.user_id) != str(current_user.id):
        raise HTTPException(status_code=403, detail="Not authorized")
    return prediction

@router.delete("/{id}", status_code=204)
async def delete_prediction(
    id: str,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    result = await db.execute(
        select(Prediction).where(Prediction.id == id)
    )
    prediction = result.scalar_one_or_none()
    if not prediction:
        raise HTTPException(status_code=404, detail="Prediction not found")
    if str(prediction.user_id) != str(current_user.id):
        raise HTTPException(status_code=403, detail="Not authorized")
    await db.delete(prediction)
    await db.commit()