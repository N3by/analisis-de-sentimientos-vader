from pydantic import BaseModel, Field


class TextSentimentRequest(BaseModel):
    text: str = Field(..., min_length=1, description="Text to classify")


class SentimentScores(BaseModel):
    neg: float
    neu: float
    pos: float
    compound: float


class TextSentimentResponse(BaseModel):
    label: str
    scores: SentimentScores
