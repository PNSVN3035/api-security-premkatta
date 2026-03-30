import os
import requests
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

API_KEY = os.getenv("OPENWEATHER_API_KEY")

if not API_KEY:
    raise ValueError("API_KEY is not set. Please configure it in the .env file.")

BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

def get_weather(city):
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    response = requests.get(BASE_URL, params=params)

    # Task 2 handled below
    if response.status_code == 200:
        data = response.json()
        temp = data["main"]["temp"]
        print(f"Temperature in {city}: {temp}°C")

    elif response.status_code == 429:
        print("️Rate limit exceeded. Please try again later.")

    else:
        print(f"Failed to fetch weather data (Error {response.status_code})")


    # Do not log user location (city) to respect privacy laws such as GDPR and follow data minimization principles.
