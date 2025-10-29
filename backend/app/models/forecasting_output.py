from pydantic import BaseModel
from typing import Optional

class PredictedFutureState(BaseModel):
    predicted_burning_zone_temp: float
    predicted_clinker_free_lime: float
    predicted_nox_ppm: float
    horizon_minutes: int
    model_version: Optional[str] = "proto-v0.1"
    prediction_interval: Optional[dict] = None  # {"lower":..., "upper":...}
