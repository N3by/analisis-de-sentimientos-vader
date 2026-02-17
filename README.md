# Sentiment Analyzer Web App (FastAPI + Jinja2)

Unified web app for sentiment analysis with VADER and Excel processing.

## Features

- Web UI served from FastAPI (`GET /`)
- Text sentiment endpoint (`POST /api/sentiment/text`)
- Excel processing endpoint (`POST /api/sentiment/excel`)
- Health endpoint (`GET /health`)
- Replaces Excel column 2 with labels based on column 1 text
- Labels: `POSITIVE`, `NEGATIVE`, `NEUTRAL`

## Sentiment Rules

- `compound >= 0.05` -> `POSITIVE`
- `compound <= -0.05` -> `NEGATIVE`
- otherwise -> `NEUTRAL`

## Project Structure

```
app/
  main.py
  api/
    routes_web.py
    routes_sentiment.py
  services/
    sentiment_service.py
    excel_service.py
  schemas/
    sentiment.py
  templates/
    index.html
  static/
    css/styles.css
    js/app.js
tests/
requirements.txt
Dockerfile
```

## Run Locally

```bash
cd REPO
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open: `http://127.0.0.1:8000`

## Run Tests

```bash
cd REPO
pytest -q
```

## API Examples

### Text

```bash
curl -X POST http://127.0.0.1:8000/api/sentiment/text \
  -H "Content-Type: application/json" \
  -d '{"text":"This is amazing"}'
```

### Excel

```bash
curl -X POST http://127.0.0.1:8000/api/sentiment/excel \
  -F "file=@sample.xlsx" \
  --output sample_processed.xlsx
```

## Cloud Run Deploy

```bash
cd REPO
gcloud config set project PROJECT_ID
gcloud services enable run.googleapis.com cloudbuild.googleapis.com artifactregistry.googleapis.com
gcloud artifacts repositories create sentiment-app-repo \
  --repository-format=docker \
  --location=us-central1
```

Cloud Run automatically provides `PORT`; app listens on `0.0.0.0:$PORT`.

## CI/CD from GitHub (Cloud Build Trigger)

1. Push this project to GitHub (including `cloudbuild.yaml`).
2. In Google Cloud Console, go to `Cloud Build > Triggers`.
3. Connect your GitHub repository.
4. Create a trigger:
   - Event: Push to branch
   - Branch: `main` (or your deployment branch)
   - Configuration: `cloudbuild.yaml`
5. Push commits to the selected branch. Each push builds and deploys to Cloud Run automatically.

Required IAM for Cloud Build service account (`PROJECT_NUMBER@cloudbuild.gserviceaccount.com`):

- `roles/run.admin`
- `roles/artifactregistry.writer`
- `roles/iam.serviceAccountUser` (on the Cloud Run runtime service account)
