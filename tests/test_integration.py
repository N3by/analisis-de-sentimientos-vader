from io import BytesIO

import pandas as pd
from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_web_index_renders_html():
    response = client.get("/")
    assert response.status_code == 200
    assert "text/html" in response.headers["content-type"]


def test_text_api_response_structure():
    response = client.post("/api/sentiment/text", json={"text": "I love this"})

    assert response.status_code == 200
    body = response.json()
    assert body["label"] in ["POSITIVE", "NEGATIVE", "NEUTRAL"]
    assert set(body["scores"].keys()) == {"neg", "neu", "pos", "compound"}


def test_excel_api_returns_processed_file():
    df = pd.DataFrame({"text": ["good", "bad", ""], "existing": ["a", "b", "c"]})
    buffer = BytesIO()
    df.to_excel(buffer, index=False, engine="openpyxl")
    buffer.seek(0)

    response = client.post(
        "/api/sentiment/excel",
        files={
            "file": (
                "sample.xlsx",
                buffer.getvalue(),
                "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            )
        },
    )

    assert response.status_code == 200
    assert "attachment; filename=\"sample_processed.xlsx\"" in response.headers.get(
        "content-disposition", ""
    )

    out_df = pd.read_excel(BytesIO(response.content), engine="openpyxl")
    assert list(out_df.iloc[:, 1]) == ["POSITIVE", "NEGATIVE", "NEUTRAL"]
