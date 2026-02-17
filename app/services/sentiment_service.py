import nltk
from nltk.data import find
from nltk.sentiment import SentimentIntensityAnalyzer


class SentimentService:
    def __init__(self) -> None:
        self._ensure_vader_lexicon()
        self._analyzer = SentimentIntensityAnalyzer()

    @staticmethod
    def _ensure_vader_lexicon() -> None:
        try:
            find("sentiment/vader_lexicon.zip")
        except LookupError:
            nltk.download("vader_lexicon")

    def classify_text(self, text: str) -> dict:
        scores = self._analyzer.polarity_scores(text)
        compound = scores["compound"]

        if compound >= 0.05:
            label = "POSITIVE"
        elif compound <= -0.05:
            label = "NEGATIVE"
        else:
            label = "NEUTRAL"

        return {"label": label, "scores": scores}
