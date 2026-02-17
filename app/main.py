from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from app.api.routes_sentiment import build_sentiment_router
from app.api.routes_web import build_web_router
from app.services.excel_service import ExcelService
from app.services.sentiment_service import SentimentService

BASE_DIR = Path(__file__).resolve().parent

app = FastAPI(title="Sentiment Analyzer App", version="1.0.0")

templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))
app.mount("/static", StaticFiles(directory=str(BASE_DIR / "static")), name="static")

sentiment_service = SentimentService()
excel_service = ExcelService(sentiment_service=sentiment_service)

app.include_router(build_web_router(templates=templates))
app.include_router(
    build_sentiment_router(
        sentiment_service=sentiment_service,
        excel_service=excel_service,
    )
)


@app.get("/health", tags=["health"])
def health() -> dict:
    return {"status": "ok"}
