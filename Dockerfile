FROM python:3.10-slim

# Définir le répertoire de travail
WORKDIR /app

# Copier le fichier des dépendances et installer les paquets
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Définir le répertoire de cache Hugging Face
ENV HF_HOME=/app/.cache/huggingface
RUN mkdir -p $HF_HOME && chmod -R 755 $HF_HOME

# Copier le code de l'application et les templates
COPY app/ ./app/
COPY templates/ ./templates/

# Exposer le port
EXPOSE 8000

# Lancer l'application
CMD ["uvicorn", "app.app:app", "--host", "0.0.0.0", "--port", "8000"]

