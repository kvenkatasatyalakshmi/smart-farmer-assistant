from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def explain_recommendation(crop: str, reason: str, weather: dict) -> str:
    return f"""{crop} is recommended because {reason}.
Tip: Ensure proper irrigation.
Tip: Rotate with legumes for soil health."""
from app.utils.logger import logger

def generate_advice(crop, reason):
    try:
        advice = f"{crop} is recommended because {reason}. Tip: Ensure proper irrigation."
        logger.info(f"Advice generated for {crop}: {advice}")
        return advice
    except Exception as e:
        logger.error(f"Advice generation failed: {e}")
        raise

