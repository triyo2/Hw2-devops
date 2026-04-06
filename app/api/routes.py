from fastapi import APIRouter
from app.schemas.prediction import TextRequest, PredictionResponse
from app.services.predictor import predict_sentiment

router = APIRouter()

@router.get("/")
def root():
    return {"message": "Hello! DevOps project is running."}

@router.post("/predict", response_model=PredictionResponse)
def predict(request: TextRequest):
    result = predict_sentiment(request.text)
    return result