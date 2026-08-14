# PWP JobHunt Demo Deployment

This is a deploy-ready demo wrapper for a client-facing presentation of the JobHunt app.

## What it does
- exposes a simple landing page
- triggers the project in mock mode
- runs the same job-search pipeline without live secrets
- shows the digest/HTML output path for demo purposes

## Run locally

```bash
python -m venv .venv
. .venv/bin/activate  # macOS/Linux
# .\.venv\Scripts\Activate.ps1  # Windows
python -m pip install -r requirements.txt
uvicorn demo_app:APP --host 0.0.0.0 --port 8000
```

Open:
- http://localhost:8000/
- http://localhost:8000/api/demo

## Deploy to Vercel

1. Push this repo to GitHub
2. Import the repo in Vercel
3. Set framework to Python or use `vercel.json`
4. Deploy

## Important
This is a demo configuration. It runs the app in mock mode and does not require live ATS, email, or Gemini credentials.
