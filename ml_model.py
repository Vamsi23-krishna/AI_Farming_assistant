import pandas as pd
import numpy as np
import joblib
import os
from sklearn.model_selection import train_test_split, GridSearchCV, cross_val_score
from sklearn.ensemble import RandomForestClassifier
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "crop_recommendation_model.pkl")
DATA_PATH = os.path.join(BASE_DIR, "Crop_recommendation.csv")

model = None

def load_model():
    global model

    if model is None:
        if not os.path.exists(MODEL_PATH):
            raise FileNotFoundError(
                " Model not found. Please run training first using: python ml_model.py"
            )
        model = joblib.load(MODEL_PATH)

def predict_crop(n, p, k, temperature, humidity, ph, rainfall):
    """
    Predict best crop based on soil & weather conditions.
    """

    load_model()  

    data = pd.DataFrame(
        [[n, p, k, temperature, humidity, ph, rainfall]],
        columns=['N', 'P', 'K', 'temperature', 'humidity', 'ph', 'rainfall']
    )

    prediction = model.predict(data)[0]
    confidence = np.max(model.predict_proba(data))

    return prediction, float(confidence)

def train():

    if not os.path.exists(DATA_PATH):
        raise FileNotFoundError(" Dataset not found!")

    df = pd.read_csv(DATA_PATH)

    X = df.drop('label', axis=1)
    y = df['label']

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    pipeline = Pipeline([
        ('scaler', StandardScaler()),
        ('rf', RandomForestClassifier(random_state=42))
    ])

    param_grid = {
        'rf__n_estimators': [100, 200],
        'rf__max_depth': [None, 10, 20],
        'rf__min_samples_split': [2, 5]
    }

    grid_search = GridSearchCV(
        pipeline,
        param_grid,
        cv=5,
        n_jobs=-1,
        verbose=1
    )

    print(" Training model...")
    grid_search.fit(X_train, y_train)

    best_model = grid_search.best_estimator_

    print("\n Best Parameters:", grid_search.best_params_)

    y_pred = best_model.predict(X_test)

    print("\n Accuracy:", accuracy_score(y_test, y_pred))
    print("\n Classification Report:\n", classification_report(y_test, y_pred))
    print("\n Confusion Matrix:\n", confusion_matrix(y_test, y_pred))

    cv_scores = cross_val_score(best_model, X, y, cv=5)
    print("\n Cross Validation Accuracy:", np.mean(cv_scores))

    joblib.dump(best_model, MODEL_PATH)

    print(f"\n Model saved at: {MODEL_PATH}")

if __name__ == "__main__":
    train()