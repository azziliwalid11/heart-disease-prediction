# Heart Disease Risk Prediction

## 1. Présentation du projet

Ce projet consiste à développer et à déployer une solution de
Machine Learning permettant de prédire le risque de maladie
coronarienne à 10 ans à partir de caractéristiques démographiques,
comportementales et médicales.

Le projet couvre les différentes étapes du cycle de vie d'une
solution d'intelligence artificielle, de l'analyse des données
jusqu'au développement d'une API de prédiction.

## 2. Équipe du projet

- Walid Azzili
- Ryma Aberkane
- Groupe 3
- Cours : Méthodologie et déploiement d'une solution IA
- Collège La Cité

## 3. Technologies utilisées

| Technologie | Utilisation |
|---|---|
| Python | Langage de programmation |
| Pandas | Manipulation des données |
| NumPy | Calcul numérique |
| Scikit-learn | Machine Learning |
| MLflow | Experiment Tracking et Model Serialization |
| FastAPI | Développement de l'API REST |
| Pydantic | Input Validation |
| Uvicorn | Serveur HTTP |
| Pytest | Tests automatisés |
| Git et GitHub | Version Control |

## 4. Dataset

Le projet utilise un jeu de données de travail dérivé du
dataset Framingham, contenant 4 240 observations et
15 variables explicatives.

La variable cible est `TenYearCHD` :

- 0 : classe négative
- 1 : classe positive

Les variables explicatives comprennent notamment l'âge,
le tabagisme, la pression artérielle, le cholestérol,
le diabète et l'indice de masse corporelle.

La variable cible du jeu de données de travail a été
reconstruite synthétiquement. Les performances obtenues
ne constituent donc pas une validation clinique sur
les données originales de Framingham.

## 5. Machine Learning

Les modèles suivants ont été entraînés et comparés :

- Logistic Regression
- Random Forest
- Gradient Boosting

Une Cross-Validation à 5 folds a été utilisée pour
comparer les modèles sur le Training Set.

Le Hyperparameter Tuning a été réalisé à l'aide de
GridSearchCV et RandomizedSearchCV.

Le modèle final sélectionné est Logistic Regression
après Hyperparameter Tuning.

### Preprocessing

Le Preprocessing Pipeline comprend :

- Gestion des Missing Values avec SimpleImputer.
- Standardisation des variables numériques avec StandardScaler.
- Transformation des données avec ColumnTransformer.
- Intégration du Preprocessing et du modèle dans un Pipeline.

### Résultats du modèle final

Les performances suivantes ont été obtenues sur le Test Set
du jeu de données de travail.

| Metric | Score |
|---|---:|
| Accuracy | 95.64 % |
| Precision | 91.08 % |
| Recall | 91.51 % |
| F1-Score | 91.29 % |

## 6. Model Serialization

Le modèle final a été sauvegardé avec Joblib et MLflow.

La sérialisation MLflow permet de sauvegarder le Pipeline
complet ainsi que les informations relatives à son environnement.

Une vérification a été réalisée pour confirmer que les
prédictions et les probabilités du modèle chargé sont
identiques à celles du modèle avant la sérialisation
sur les observations testées.

## 7. Structure du projet

```text
heart-disease-prediction/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── model_loader.py
│   └── schemas.py
├── models/
│   ├── heart_disease_mlflow_v1/
│   └── heart_disease_final_model.pkl
├── test/
│   └── test_api.py
├── CHD_prediction.ipynb
├── requirements.txt
├── .gitignore
└── README.md
```

## 8. Architecture de la solution

```mermaid
flowchart TD
    A[Client] --> B[FastAPI]
    B --> C[Pydantic Input Validation]
    C --> D[Pandas DataFrame]
    D --> E[MLflow Pipeline]
    E --> F[Preprocessing]
    F --> G[Logistic Regression]
    G --> H[JSON Response]
```

Le modèle est chargé au démarrage de l'application.

Les données reçues sont validées avec Pydantic, converties
en DataFrame, puis transmises au Pipeline de Machine Learning.

## 9. Installation

### Prérequis

- Python 3.10
- Git
- Pip

### Installation des dépendances

Depuis la racine du projet :

```bash
python -m pip install -r requirements.txt
```

### Démarrage de l'API

```bash
python -m uvicorn app.main:app --reload
```

L'API est accessible à l'adresse :

http://127.0.0.1:8000

La documentation interactive Swagger UI est disponible à :

http://127.0.0.1:8000/docs

## 10. API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | /health | Vérifier si l'API fonctionne |
| GET | /ready | Vérifier si le modèle est chargé |
| POST | /predict | Effectuer une prédiction |

### Exemple de requête POST /predict

Les données suivantes sont fictives.

```json
{
    "male": 1,
    "age": 55,
    "education": 2,
    "currentSmoker": 1,
    "cigsPerDay": 15,
    "BPMeds": 0,
    "prevalentStroke": 0,
    "prevalentHyp": 1,
    "diabetes": 0,
    "totChol": 240,
    "sysBP": 140,
    "diaBP": 90,
    "BMI": 27.5,
    "heartRate": 75,
    "glucose": 95
}
```

### Exemple de réponse

```json
{
    "prediction": 1,
    "probability": 0.8356
}
```

La réponse contient la classe prédite et la probabilité
de la classe positive calculée par le modèle.

### HTTP Status Codes

| Code | Description |
|---|---|
| 200 | Requête réussie |
| 422 | Données invalides |
| 500 | Erreur interne de prédiction |
| 503 | Modèle indisponible |

## 11. Tests automatisés

Les tests de l'API sont réalisés avec Pytest.

Pour exécuter les tests :

```bash
python -m pytest test/test_api.py -v
```

Les tests couvrent :

- La disponibilité de l'API.
- Le chargement du modèle.
- La prédiction avec des données valides.
- Les Features manquantes.
- Les valeurs invalides.
- Les Features inconnues.

## 12. Limites de la solution

Ce projet est réalisé dans un cadre académique.

Les performances dépendent des données utilisées pour
l'entraînement et l'évaluation du modèle.

Les probabilités retournées par l'API ne représentent
pas des estimations cliniquement validées du risque
cardiovasculaire individuel.

Le dataset n'est pas inclus dans le Repository.
Il est nécessaire pour réexécuter le Notebook,
mais pas pour utiliser l'API avec le modèle sauvegardé.

## 13. Références

- Framingham Heart Study Dataset
- Documentation Scikit-learn
- Documentation MLflow
- Documentation FastAPI
- Documentation Pytest
- Supports de cours du Collège La Cité