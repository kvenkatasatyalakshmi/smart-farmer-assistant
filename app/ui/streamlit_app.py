import streamlit as st
import pandas as pd
from app.core.orchestrator import run_pipeline
from app.services.translation_service import translate, UI_STRINGS, SOIL_MAP, SEASON_MAP, CITY_MAP   # 👈 import translations

# Language dropdown first
lang = st.selectbox("Choose language", ["English", "Telugu", "Hindi"])
labels = UI_STRINGS[lang]

# Title
st.title(labels["title"])

# Dropdowns instead of free text
soil = st.selectbox(labels["choose_soil"], labels["soil_options"])
season = st.selectbox(labels["choose_season"], labels["season_options"])
default_city = st.selectbox(labels["quick_city"], labels["city_options"])
custom_city = st.text_input(labels["custom_city"])

location = custom_city if custom_city else default_city

if st.button(labels["button"]):
    try:
        # Normalize inputs back to English
        soil_input = SOIL_MAP.get(lang, {}).get(soil, soil)
        season_input = SEASON_MAP.get(lang, {}).get(season, season)
        location_input = CITY_MAP.get(lang, {}).get(location, location)

        result = run_pipeline(location_input, soil_input, season_input)


        if "error" in result:
            st.error(f"❌ Something went wrong: {result['error']}")
        else:
            st.subheader(labels["weather"])
            weather = result["weather"]

            # Text output
            st.write(f"🌡️ {labels['weather_labels'][0]}: {weather['temp']} °C")
            st.write(f"💧 {labels['weather_labels'][1]}: {weather['humidity']} %")
            st.write(f"☔ {labels['weather_labels'][2]}: {weather['rain_chance']} %")

            # Chart output
            weather_data = pd.DataFrame({
                "Metric": labels["weather_labels"],
                "Value": [weather['temp'], weather['humidity'], weather['rain_chance']]
            })
            st.bar_chart(weather_data.set_index("Metric"))

            # Recommendation
            st.subheader(labels["recommendation"])
            rec = result["recommendation"]
            rec_text = f"{rec['crop']} is recommended because {rec['reason']}."

            # Advice
            advice = result["advice"]

            # Translate outputs if needed
            # Translate outputs if needed
            if lang == "Telugu":
             rec_text = translate(rec_text, "te")
              # split advice into sentences and translate each
             advice_lines = [translate(line.strip(), "te") for line in advice.split(".") if line.strip()]
             advice = ". ".join(advice_lines)

            elif lang == "Hindi":
             rec_text = translate(rec_text, "hi")
             advice_lines = [translate(line.strip(), "hi") for line in advice.split(".") if line.strip()]
             advice = ". ".join(advice_lines)


            st.write(rec_text)
            st.subheader(labels["advice"])
            st.write(advice)

    except Exception as e:
        st.error(f"⚠️ Unexpected error: {e}")

