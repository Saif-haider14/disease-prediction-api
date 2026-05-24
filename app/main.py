from contextlib import asynccontextmanager
import joblib
from fastapi import FastAPI , Request
from app.routers import auth, predict, history
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError

@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.model = joblib.load("app/ml/model.joblib")
    app.state.encoder = joblib.load("app/ml/encoder.joblib")
    app.state.symptoms_list = joblib.load("app/ml/symptoms_list.joblib")
    print("ML model loaded successfully")
    yield

app = FastAPI(
    title="Disease Prediction API",
    description="Predict disease based on symptoms using Machine Learning",
    version="1.0.0",
    lifespan=lifespan,
    openapi_tags=[
        {"name": "Auth", "description": "Register, login, and user profile"},
        {"name": "Predict", "description": "Submit symptoms and get disease prediction"},
        {"name": "History", "description": "View and manage prediction history"},
    ]
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(predict.router)
app.include_router(history.router)

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    return JSONResponse(
        status_code=422,
        content={"detail": "Invalid input", "errors": exc.errors()}
    )

@app.exception_handler(404)
async def not_found_handler(request: Request, exc):
    return JSONResponse(
        status_code=404,
        content={"detail": "Resource not found"}
    )

@app.exception_handler(401)
async def unauthorized_handler(request: Request, exc):
    return JSONResponse(
        status_code=401,
        content={"detail": "Unauthorized"}
    )

@app.get("/")
async def root():
    return {"message": "Disease Prediction API is running"}