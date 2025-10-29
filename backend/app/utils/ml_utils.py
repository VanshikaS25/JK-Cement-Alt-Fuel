import joblib, json
from app.core.config import settings

def load_model():
    return joblib.load(settings.MODEL_PATH)

def load_known_features():
    with open(settings.FEATURE_PATH) as f:
        return json.load(f)
