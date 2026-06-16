from app.core.orchestrator import run_pipeline
from colorama import Fore, Style

def main():
    print(Fore.GREEN + "🌾 Smart Farmer Assistant 🌾" + Style.RESET_ALL)
    while True:
        location = input(Fore.CYAN + "Enter location (or 'quit'): " + Style.RESET_ALL)
        if location.lower() == "quit":
            break
        soil = input(Fore.CYAN + "Enter soil type: " + Style.RESET_ALL)
        season = input(Fore.CYAN + "Enter season/month: " + Style.RESET_ALL)

        result = run_pipeline(location, soil, season)
        print(Fore.YELLOW + "\n--- Result ---" + Style.RESET_ALL)
        print("Weather:", result["weather"])
        print("Recommendation:", result["recommendation"])
        print("Advice:", result["advice"])
        print("\n")

if __name__ == "__main__":
    main()
