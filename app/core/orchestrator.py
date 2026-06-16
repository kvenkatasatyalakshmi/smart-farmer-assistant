from app.utils.logger import logger
from app.services.weather_api import get_weather
from app.core.crop_rules import recommend_crop
from app.services.llm_service import explain_recommendation

def run_pipeline(location: str, soil: str, season: str):
    logger.info(f"Pipeline started for location={location}, soil={soil}, season={season}")

    try:
        # Step 1: Weather
        weather = get_weather(location)

        # Step 2: Crop Recommendation
        crop_result = recommend_crop(weather, soil, season)

        # Step 3: Explanation
        advice = explain_recommendation(crop_result["crop"], crop_result["reason"], weather)

        logger.info(f"Pipeline completed with recommendation={crop_result}, advice={advice}")

        return {
            "weather": weather,
            "recommendation": crop_result,
            "advice": advice
        }

    except Exception as e:
        logger.error(f"Pipeline failed: {e}")
        return {"error": str(e)}
