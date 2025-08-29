import gradio as gr
from transformers import pipeline

# Chargement du model
classifier = pipeline("sentiment-analysis", model ="distilbert-base-uncased-finetuned-sst-2-english")

# Fonction à exposer
def predict_sentiment(text):
    result = classifier(text)[0]
    return result["label"], float(result["score"])

# Créer l'interface
demo = gr.Interface(
    fn=predict_sentiment,        # fonction à appeler
    inputs=gr.Textbox(lines=2, placeholder="Entrez un texte ici..."),  # entrée
    outputs=[gr.Label(), gr.Number()],  # sorties : label + score
    title="Sentiment Analysis Demo",
    description="Analyse le sentiment d'un texte (POSITIVE ou NEGATIVE)"
)

# Lancer localement
demo.launch()