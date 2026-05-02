# VoteSaathi - AI Election Assistant

## Run Locally
```
pip install -r requirements.txt
cd backend
python -m uvicorn main:app --reload --port 8080
```
Open frontend/index.html in browser.

## Deploy to Google Cloud Run
```
gcloud builds submit --tag gcr.io/YOUR_PROJECT/votesaathi
gcloud run deploy votesaathi --image gcr.io/YOUR_PROJECT/votesaathi --region asia-south1 --allow-unauthenticated --set-env-vars GEMINI_API_KEY=your_key
```
