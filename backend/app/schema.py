from pydantic import BaseModel


class TextRequest(BaseModel):
    text: str


class AnalysisResponse(BaseModel):
    label: str
    score: float
