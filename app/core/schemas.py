from pydantic import BaseModel

# User input schema
class UserInput(BaseModel):
    location: str
    soil_type: str | None = None
    season: str
    budget: str

# Output schema
class CropRecommendation(BaseModel):
    crop: str
    reason: str
    weather_suggestion: str
