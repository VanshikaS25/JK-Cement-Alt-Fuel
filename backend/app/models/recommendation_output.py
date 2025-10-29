from pydantic import BaseModel
from typing import Dict, Any, Optional

class OptimizationRecommendation(BaseModel):
    action_text: str
    current_state: Dict[str, Any]
    predicted_state: Dict[str, Any]
    optimal_control_parameters: Dict[str, Any]
    meta: Optional[Dict[str, Any]] = None
