from fastapi import FastAPI

from app.schema import AnalysisResponse, TextRequest
from app.model import analyze_text

app = FastAPI(title="AI Insight Service")

@app.post("/analyze", response_model=AnalysisResponse)
def analyze(req: TextRequest):
    result = analyze_text(req.text)
    return result