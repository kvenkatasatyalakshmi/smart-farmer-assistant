# 🌱 Smart Farmer Assistant

Smart Farmer Assistant is a Python‑based project designed to help farmers make better decisions using AI, weather data, and language translation.  
It integrates multiple services:
- **Weather API**: Provides real‑time weather updates.
- **LLM Service**: Uses AI models for intelligent recommendations.
- **Translation Service**: Supports multiple languages for accessibility.
- **Streamlit UI**: Simple web interface for interaction.

---

## 🚀 Features
- Crop recommendations based on weather and rules
- AI‑powered assistant for queries
- Multi‑language support
- Logging and monitoring
- Modular design with `app/core`, `app/services`, `app/utils`, and `app/ui`

---

## 📂 Project Structure
SMART-FARMER-ASSISTANT/
│
├── app/
│   ├── core/                # Core logic (rules, orchestrator, schemas)
│   ├── services/            # Weather, LLM, translation services
│   ├── ui/                  # Streamlit app
│   └── utils/               # Logger and helpers
│
├── .env                     # Environment variables (ignored by Git)
├── .gitignore               # Ignore secrets, logs, caches
├── farmer_assistant.log     # Log file (ignored by Git)
├── main.py                  # Entry point
└── README.md                # Project documentation

Code

---

## ⚙️ Setup

1. **Clone the repo**
   ```bash
   git clone https://github.com/<your-username>/smart-farmer-assistant.git
   cd smart-farmer-assistant
Create a virtual environment

bash
python -m venv venv
source venv/bin/activate   # On Linux/Mac
venv\Scripts\activate      # On Windows
Install dependencies

bash
pip install -r requirements.txt
Configure environment variables  
Create a .env file in the project root:

Code
OPENAI_API_KEY=your_openai_key_here
OPENWEATHER_API_KEY=your_openweather_key_here
Run the app

bash
streamlit run app/ui/streamlit_app.py
🛡️ Security
Secrets (.env) are ignored via .gitignore.

Never commit API keys to GitHub.

Use environment variables for sensitive data.

📌 Future Improvements
Add more crop rules

Enhance UI with charts and maps

Integrate farmer feedback loop

Deploy on cloud for wider access

🤝 Contributing
Pull requests are welcome. For major changes, please open an issue first to discuss what you’d like to change.

📜 License
This project is licensed under the MIT License.

