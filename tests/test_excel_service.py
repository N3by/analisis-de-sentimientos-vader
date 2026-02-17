from io import BytesIO

import pandas as pd

from app.services.excel_service import ExcelService


class StubSentimentService:
    def classify_text(self, text: str):
        if "good" in text.lower():
            return {"label": "POSITIVE", "scores": {}}
        if "bad" in text.lower():
            return {"label": "NEGATIVE", "scores": {}}
        return {"label": "NEUTRAL", "scores": {}}


def test_process_excel_replaces_second_column():
    source = pd.DataFrame(
        {
            "text": ["good product", "bad support", None, ""],
            "col2": ["old1", "old2", "old3", "old4"],
            "other": [1, 2, 3, 4],
        }
    )

    in_buffer = BytesIO()
    source.to_excel(in_buffer, index=False, engine="openpyxl")

    service = ExcelService(sentiment_service=StubSentimentService())
    output_bytes = service.process_excel(in_buffer.getvalue())

    out_df = pd.read_excel(BytesIO(output_bytes), engine="openpyxl")

    assert list(out_df.iloc[:, 1]) == ["POSITIVE", "NEGATIVE", "NEUTRAL", "NEUTRAL"]
    assert list(out_df["other"]) == [1, 2, 3, 4]
