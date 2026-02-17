from __future__ import annotations

from pathlib import Path

from fastapi import APIRouter, File, HTTPException, UploadFile
from fastapi.responses import StreamingResponse

from app.schemas.sentiment import TextSentimentRequest, TextSentimentResponse

MAX_UPLOAD_SIZE_BYTES = 10 * 1024 * 1024


def build_sentiment_router(sentiment_service, excel_service) -> APIRouter:
    router = APIRouter(prefix="/api/sentiment", tags=["sentiment"])

    @router.post("/text", response_model=TextSentimentResponse)
    async def analyze_text(payload: TextSentimentRequest):
        text = payload.text.strip()
        if not text:
            raise HTTPException(status_code=400, detail="Text cannot be empty.")

        try:
            result = sentiment_service.classify_text(text)
            return TextSentimentResponse(**result)
        except Exception as exc:
            raise HTTPException(
                status_code=500,
                detail="Internal error during text sentiment analysis.",
            ) from exc

    @router.post("/excel")
    async def analyze_excel(file: UploadFile = File(...)):
        if not file.filename:
            raise HTTPException(status_code=400, detail="File name is missing.")

        suffix = Path(file.filename).suffix.lower()
        if suffix != ".xlsx":
            raise HTTPException(status_code=400, detail="Only .xlsx files are supported.")

        raw_bytes = await file.read()
        if not raw_bytes:
            raise HTTPException(status_code=400, detail="Uploaded file is empty.")

        if len(raw_bytes) > MAX_UPLOAD_SIZE_BYTES:
            raise HTTPException(status_code=400, detail="File exceeds the 10MB limit.")

        try:
            processed_bytes = excel_service.process_excel(raw_bytes)
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc
        except Exception as exc:
            raise HTTPException(
                status_code=500,
                detail="Internal error during Excel processing.",
            ) from exc

        output_name = f"{Path(file.filename).stem}_processed.xlsx"
        return StreamingResponse(
            iter([processed_bytes]),
            media_type=(
                "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
            ),
            headers={"Content-Disposition": f'attachment; filename="{output_name}"'},
        )

    return router
