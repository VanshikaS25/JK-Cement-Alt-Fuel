from pydantic import BaseModel
from typing import Dict, Optional

class OptimalControlParameters(BaseModel):
    optimal_coal_feed_rate: float
    optimal_tire_chip_feed: float
    optimal_fan_speed_rpm: float
    expected_outcome: Dict[str, float]
    score: float
    engine_version: Optional[str] = "gridsearch-proto-v0.1"
