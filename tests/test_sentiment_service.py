from app.services.sentiment_service import SentimentService


class StubAnalyzer:
    def __init__(self, compound):
        self.compound = compound

    def polarity_scores(self, _text):
        return {"neg": 0.1, "neu": 0.2, "pos": 0.7, "compound": self.compound}


def test_classify_text_positive_at_threshold():
    service = SentimentService()
    service._analyzer = StubAnalyzer(0.05)

    result = service.classify_text("x")

    assert result["label"] == "POSITIVE"


def test_classify_text_negative_at_threshold():
    service = SentimentService()
    service._analyzer = StubAnalyzer(-0.05)

    result = service.classify_text("x")

    assert result["label"] == "NEGATIVE"


def test_classify_text_neutral_between_thresholds():
    service = SentimentService()
    service._analyzer = StubAnalyzer(0.01)

    result = service.classify_text("x")

    assert result["label"] == "NEUTRAL"
