from pydantic import BaseModel, Field
from typing import List
from datetime import datetime

class SensorDataPoint(BaseModel):
    timestamp: datetime
    kiln_temp: float
    coal_feed_rate: float
    alt_fuel_rate: float
    alt_fuel_type: str | None = None
    alt_fuel_heating_value: float | None = None
    moisture_content: float | None = None
    production_rate: float | None = None
    o2_content: float | None = None
    co_content: float | None = None
    nox_content: float | None = None
    ambient_temp: float | None = None
    humidity: float | None = None

class TimeSeriesInput(BaseModel):
    sensor_points: List[SensorDataPoint]

class CurrentState(BaseModel):
    timestamp: datetime
    snapshot: dict
