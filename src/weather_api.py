"""
Day 059 - AI Weather Outfit Recommender
src/weather_api.py

Fetches daily weather metrics using OpenWeatherMap API with mock fallbacks.
"""

import os
import requests
from dotenv import load_dotenv
from typing import Dict

load_dotenv()

def fetch_weather_forecast(zip_code: str) -> Dict[str, any]:
    """
    Downloads weather forecast details for zip code. 
    Gracefully falls back to mock data if API key is missing.
    """
    api_key = os.getenv("OPENWEATHER_API_KEY")
    if not api_key:
        print("⚠️ Warning: OPENWEATHER_API_KEY not configured. Returning mock weather forecast.")
        return {
            "temp_high": 78,
            "temp_low": 62,
            "condition": "Cloudy with chance of light rain",
            "precipitation_chance": 45,
            "humidity": 70
        }
        
    url = f"https://api.openweathermap.org/data/2.5/weather?zip={zip_code},us&appid={api_key}&units=imperial"
    try:
        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            data = response.json()
            main = data.get("main", {})
            weather = data.get("weather", [{}])[0]
            
            return {
                "temp_high": round(main.get("temp_max", 70)),
                "temp_low": round(main.get("temp_min", 60)),
                "condition": weather.get("description", "Clear"),
                "precipitation_chance": 10 if "clear" in weather.get("main", "").lower() else 50,
                "humidity": main.get("humidity", 50)
            }
        else:
            print(f"⚠️ OpenWeatherMap returned status: {response.status_code}. Using mock fallback.")
    except Exception as e:
        print(f"⚠️ OpenWeatherMap request failed: {e}. Using mock fallback.")
        
    return {
        "temp_high": 72,
        "temp_low": 55,
        "condition": "Partly Cloudy",
        "precipitation_chance": 10,
        "humidity": 50
    }
