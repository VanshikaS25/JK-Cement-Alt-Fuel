from pathlib import Path

class Settings:
    BASE_DIR = Path(__file__).resolve().parent.parent.parent
    MODEL_PATH = BASE_DIR / "data" / "random_forest_model.pkl"
    FEATURE_PATH = BASE_DIR / "data" / "known_features.json"

settings = Settings()
