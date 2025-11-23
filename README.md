# 🗑️ Détection de Poubelles - YOLOv8

Application web de détection automatique de poubelles utilisant le modèle YOLOv8 et Streamlit.

## ✨ Fonctionnalités

- 📸 Upload d'images (JPG, JPEG, PNG)
- 🤖 Détection automatique par YOLOv8
- 📊 Visualisation des résultats avec bounding boxes
- 📈 Statistiques de confiance en temps réel
- 🎨 Interface moderne et responsive
- ⚡ Analyse rapide et précise

## 🚀 Démo en ligne

🔗 [Accéder à l'application](https://votre-app.streamlit.app)

## 🛠️ Installation Locale

### Prérequis
- Python 3.8 ou supérieur

### Installation
```bash
# Cloner le repository
git clone https://github.com/Mamadou-Sarr-UADB/Detection_poubelles.git
cd Detection_poubelles

# Installer les dépendances
pip install -r requirements.txt

# Lancer l'application
streamlit run app_detection.py
```

L'application sera accessible sur `http://localhost:8501`

## ☁️ Déploiement sur Streamlit Cloud

1. Forkez ce repository sur votre compte GitHub
2. Allez sur [share.streamlit.io](https://share.streamlit.io)
3. Connectez votre compte GitHub
4. Sélectionnez le repository `Detection_poubelles`
5. Fichier principal : `app_detection.py`
6. Cliquez sur "Deploy"

Le modèle `models/best.pt` doit être présent dans le repository.

## 📁 Structure du Projet

```
Detection_poubelles/
├── app_detection.py              # Application Streamlit
├── train_yolo.py                 # Script d'entraînement YOLOv8
├── requirements.txt              # Dépendances Python
├── runtime.txt                   # Version Python pour Streamlit Cloud
├── .streamlit/
│   └── config.toml              # Configuration Streamlit
├── models/
│   └── best.pt                  # Modèle YOLOv8 entraîné
└── runs/
    └── detect/
        └── trash_detector/      # Résultats d'entraînement
```

## 🎯 Utilisation

1. **Accédez à l'application** (locale ou en ligne)
2. **Choisissez une image** contenant des poubelles
3. **Cliquez sur "Analyser"**
4. **Visualisez les résultats** avec les détections et niveaux de confiance

## 🧠 Modèle

- **Architecture** : YOLOv8n (nano)
- **Framework** : Ultralytics
- **Confiance minimum** : 25%
- **Taille d'image** : 640x640

## 🔧 Technologies

- **Frontend** : Streamlit
- **Backend** : Python
- **Deep Learning** : YOLOv8 (Ultralytics)
- **Vision** : OpenCV, PIL
- **Déploiement** : Streamlit Cloud

## 📝 Auteur

- GitHub: [@Mamadou-Sarr-UADB](https://github.com/Mamadou-Sarr-UADB)
- Repository: [Detection_poubelles](https://github.com/Mamadou-Sarr-UADB/Detection_poubelles)

## 📄 Licence

Ce projet est sous licence MIT.

---

🗑️ **Projet de détection intelligente de poubelles par IA**