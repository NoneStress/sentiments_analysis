Analyse Sentiment

Description
-------------
analyse_sentiment est un microservice permettant d’analyser rapidement le sentiment des textes (positif ou négatif) grâce à FastAPI et Hugging Face Transformers.
Le modèle utilisé est distilbert-base-uncased-finetuned-sst-2-english, léger et optimisé pour CPU.
L’API est utilisable localement, via Docker, ou déployée sur Hugging Face Spaces.

Structure du projet
-------------------
analyse_sentiment/
│── app/
│   ├── app.py          # Code principal FastAPI
│   ├── grad.py         # Script auxiliaire
│   └── __pycache__/
│
│── templates/
│   └── index.html      # Front simple pour tester l’API
│
│── Dockerfile          # Pour construire l’image Docker
│── requirements.txt    # Dépendances Python
│── .dockerignore       # Fichiers à ignorer pour Docker
│── README.txt

Installation et exécution locale
--------------------------------
1. Créer un environnement virtuel :
   python -m venv env
   .\env\Scripts\activate   # Windows
   source env/bin/activate  # Linux / Mac

2. Installer les dépendances :
   pip install -r requirements.txt

3. Lancer l’API :
   uvicorn app.app:app --reload --host 0.0.0.0 --port 8000

Utilisation avec Docker
-----------------------
1. Build de l’image :
   docker build -t sentimental .

2. Lancer le container :
   docker run -p 8000:8000 sentimental

   Les modèles Hugging Face sont stockés dans /app/.cache/huggingface pour éviter les problèmes de permissions.

Technologies utilisées
----------------------
- Python 3.10
- FastAPI
- Uvicorn
- Transformers (distilbert-base-uncased-finetuned-sst-2-english)
- Docker

Fonctionnalités
---------------
- Analyse de texte en positif / négatif
- Score de confiance fourni par le modèle
- Test via Swagger ou page web simple
- Déploiement rapide avec Docker

Bonnes pratiques
----------------
- .dockerignore exclut env/, caches et fichiers inutiles
- HF_HOME défini pour stocker les modèles dans un dossier accessible
- Build Docker depuis la racine du projet
