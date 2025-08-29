from fastapi import FastAPI, Request
from pydantic import BaseModel
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from transformers import pipeline

# Initialisation FastAPI
app = FastAPI(title="Sentiment Analysis API")

# Templates pour la page web
templates = Jinja2Templates(directory="templates")

# Chargement du modèle Hugging Face
sentiment_pipeline = pipeline(
    "sentiment-analysis",
    model="distilbert-base-uncased-finetuned-sst-2-english"
)

# Schéma d’entrée
class TextInput(BaseModel):
    text: str

@app.get("/")
def root():
    return {"message": "Bienvenue dans l'API d'analyse de sentiments 🚀"}

@app.post("/predict")
def predict(input: TextInput):
    result = sentiment_pipeline(input.text)[0]
    return {
        "texte": input.text,
        "label": result["label"],
        "score": round(result["score"], 4)
    }

@app.get("/web", response_class=HTMLResponse)
def serve_web(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})
