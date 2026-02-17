import nltk
from nltk.sentiment import SentimentIntensityAnalyzer

#Se descarga el lexicon de VADER solo la primera vez
#nltk.download("vader_lexicon")

# Inicializa el analizador
sia = SentimentIntensityAnalyzer()

# Textos de ejemplo (puedes cambiar/añadir)
texts = [
    "This product is amazing! I love it 😄",
    "The service was not good... I waited 2 hours.",
    "It's okay, nothing special.",
    "I thought it would be great, but it's actually terrible!!!",
]

for t in texts:
    scores = sia.polarity_scores(t)
    # scores = {'neg':..., 'neu':..., 'pos':..., 'compound':...}
    label = (
        "POSITIVE" if scores["compound"] >= 0.05
        else "NEGATIVE" if scores["compound"] <= -0.05
        else "NEUTRAL"
    )

    print(f"Text: {t}")
    print(f"Scores: {scores}")
    print(f"Label: {label}")
    print("-" * 60)