import requests
import os
from dotenv import load_dotenv
from app.utils.logger import logger

# Load .env file
load_dotenv()
API_KEY = os.getenv("OPENWEATHER_API_KEY")

def get_weather(location: str) -> dict:
    try:
        # Add default country code if missing
        if "," not in location:
            location = f"{location},IN"

        url = f"http://api.openweathermap.org/data/2.5/weather?q={location}&appid={API_KEY}&units=metric"
        resp = requests.get(url).json()

        if "main" not in resp:
            logger.warning(f"No weather data for {location}, using fallback")
            return {
                "temp": 30,
                "humidity": 60,
                "rain_chance": 50
            }

        data = {
            "temp": resp["main"]["temp"],
            "humidity": resp["main"]["humidity"],
            "rain_chance": resp["clouds"]["all"]
        }

        logger.info(f"Weather fetched for {location}: {data}")
        return data

    except Exception as e:
        logger.error(f"Failed to fetch weather for {location}: {e}")
        return {"error": str(e)}
