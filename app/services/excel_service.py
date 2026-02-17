from __future__ import annotations

from io import BytesIO

import pandas as pd


class ExcelService:
    def __init__(self, sentiment_service) -> None:
        self.sentiment_service = sentiment_service

    def process_excel(self, file_bytes: bytes) -> bytes:
        input_stream = BytesIO(file_bytes)
        df = pd.read_excel(input_stream, engine="openpyxl")

        if df.shape[1] < 1:
            raise ValueError("The Excel file must have at least one column.")

        # Column 1 is source text, column 2 is replaced with the predicted label.
        labels = []
        first_col = df.iloc[:, 0]

        for value in first_col:
            if pd.isna(value) or str(value).strip() == "":
                labels.append("NEUTRAL")
            else:
                labels.append(self.sentiment_service.classify_text(str(value))["label"])

        if df.shape[1] >= 2:
            df.iloc[:, 1] = labels
        else:
            df.insert(1, "sentiment", labels)

        output_stream = BytesIO()
        df.to_excel(output_stream, index=False, engine="openpyxl")
        output_stream.seek(0)
        return output_stream.read()
