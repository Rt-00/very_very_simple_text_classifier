from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.schema import AnalysisResponse, TextRequest
from app.model import analyze_text

app = FastAPI(title="AI Insight Service")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.post("/analyze", response_model=AnalysisResponse)
def analyze(req: TextRequest):
    result = analyze_text(req.text)
    return result
