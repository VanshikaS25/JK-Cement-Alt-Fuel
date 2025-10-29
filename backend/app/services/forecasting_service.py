import pandas as pd
from datetime import datetime
from app.utils.ml_utils import load_model, load_known_features

def preprocess_json_input(json_data, model_features):
    """Convert raw JSON into aligned DataFrame for the model."""
    df = pd.DataFrame([json_data])

    # Extract useful time features
    if "timestamp" in df.columns:
        df["hour"] = pd.to_datetime(df["timestamp"]).dt.hour
        df.drop(columns=["timestamp"], inplace=True)

    # Keep numeric features
    df = df.select_dtypes(include=["int", "float"])

    # Align to model training features
    df = df.reindex(columns=model_features, fill_value=0)
    return df


def predict_from_json(json_data):
    """Perform Random Forest prediction from arbitrary JSON input."""
    model = load_model()
    model_features = load_known_features()

    df_input = preprocess_json_input(json_data, model_features)
    prediction = model.predict(df_input)
    return {
        "prediction_value": float(prediction[0]),
        "used_features": list(df_input.columns)
    }
