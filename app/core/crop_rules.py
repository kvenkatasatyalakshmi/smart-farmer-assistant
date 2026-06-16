from app.utils.logger import logger

def recommend_crop(weather: dict, soil: str | None, season: str) -> dict:
    try:
        temp, humidity, rain = weather["temp"], weather["humidity"], weather["rain_chance"]

        # --- Weather-based rules ---
        if rain > 60 and humidity > 70:
            crop = "Rice"
            reason = "High rainfall & humidity"
        elif temp < 25 and humidity < 50:
            crop = "Wheat"
            reason = "Cool & dry climate"
        elif temp > 35 and rain < 40:
            crop = "Millets"
            reason = "Hot & dry climate"
        else:
            crop = None
            reason = None

        # --- Soil + Season overrides ---
        if soil == "Black soil" and season in ["June", "July", "August", "September"]:
            crop, reason = "Cotton", "Black soil is ideal for cotton in monsoon"
        elif soil == "Alluvial soil" and season in ["November", "December", "January", "February"]:
            crop, reason = "Wheat", "Alluvial soil supports wheat in winter"
        elif soil == "Red soil" and season in ["March", "April", "May"]:
            crop, reason = "Groundnut", "Red soil favors groundnut in summer"
        elif soil == "Laterite soil" and season in ["June", "July", "August"]:
            crop, reason = "Cashew", "Laterite soil suits cashew in monsoon"
        elif soil == "Desert soil":
            crop, reason = "Bajra", "Desert soil supports bajra in arid conditions"
        elif soil == "Mountain soil" and season in ["April", "May", "June"]:
            crop, reason = "Tea", "Mountain soil is suitable for tea in summer"
        elif soil == "Loamy soil":
            crop, reason = "Rice", "Loamy soil is versatile for rice"
        elif soil == "Peaty soil":
            crop, reason = "Vegetables", "Peaty soil is rich in organic matter"
        elif soil == "Sandy soil" and season in ["January", "February", "March"]:
            crop, reason = "Potato", "Sandy soil is good for potato in cool season"
        elif soil == "Clay soil":
            crop, reason = "Sugarcane", "Clay soil retains moisture for sugarcane"

        # --- Fallback ---
        if not crop:
            if 20 < temp < 35 and 40 < humidity < 70:
                crop, reason = "Tomato", "Moderate conditions"
            else:
                crop, reason = "Maize", "Versatile crop for mixed conditions"

        logger.info(f"Crop recommended: {crop} | soil={soil}, season={season}, weather={weather}")
        return {"crop": crop, "reason": reason}

    except Exception as e:
        logger.error(f"Crop recommendation failed: {e}")
        raise
