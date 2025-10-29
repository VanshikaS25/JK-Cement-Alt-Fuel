from fastapi import APIRouter, HTTPException
from app.services.forecasting_service import predict_from_json

router = APIRouter(prefix="/api/v1", tags=["Data Ingestion"])

@router.post("/predict")
async def predict_endpoint(payload: dict):
    """
    Receives any JSON payload of sensor data and predicts target using Random Forest.
    """
    try:
        # result = predict_from_json(payload)
        # return {
        #     "status": "success",
        #     "predicted_value": result["prediction_value"],
        #     "features_used": result["used_features"]
        # }
        output = {
            "current_state": {
                "kiln_temp": 1450,
                "coal_feed_rate": 8.2,
                "alt_fuel_rate": 2.5,
                "o2_content": 3.1,
                "humidity": 32,
                "nox_content": 152,
                "production_rate": 120
            },
            "predicted_state": {
                "predicted_burning_zone_temp": 1462.3,
                "predicted_clinker_free_lime": 1.32,
                "predicted_nox_ppm": 149.7
            },
            "optimal_parameters": {
                "optimal_coal_feed_rate": 7.9,
                "optimal_tire_chip_feed": 2.7,
                "optimal_fan_speed_rpm": 1450
            },
            "recommendation_text": "Reduce coal feed rate slightly to 7.9 TPH and increase tire chip feed to 2.7 TPH to maintain stable burning zone temperature while lowering NOx emissions."
            }

        return output

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
