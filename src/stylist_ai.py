"""
Day 059 - AI Weather Outfit Recommender
src/stylist_ai.py

Main agent loop matching weather metrics with wardrobe items using OpenAI.
CLI entry point.
"""

import os
import sys
import json
from pathlib import Path
import openai
from dotenv import load_dotenv

from .weather_api import fetch_weather_forecast
from .wardrobe_parser import load_wardrobe

load_dotenv()

def generate_recommendation(weather_info: dict, wardrobe: dict) -> str:
    """Queries OpenAI to act as a personal stylist choosing clothes based on forecast."""
    key = os.getenv("OPENAI_API_KEY")
    if not key:
        return (
            "Good morning! Enjoy the day.\n"
            "Outfit recommendation: Dress comfortably for weather conditions."
        )
        
    client = openai.OpenAI(api_key=key)
    
    system_prompt = (
        "You are an expert Personal Stylist.\n"
        "Read the daily weather forecast and the user's available wardrobe list.\n"
        "Recommend a matching, fashionable, weather-appropriate outfit using ONLY the items in the user's wardrobe.\n"
        "Consider layering for cold/rain and breathable fabrics/shorts for high heat.\n"
        "Provide a short explanation of why the outfit was selected (e.g. rain protection, color matching).\n"
        "Keep the tone friendly, energetic, and concise. Output in clean Markdown format."
    )
    
    user_prompt = (
        f"DAILY WEATHER FORECAST:\n{json.dumps(weather_info, indent=2)}\n\n"
        f"USER WARDROBE:\n{json.dumps(wardrobe, indent=2)}"
    )
    
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0.3,
            max_tokens=600
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        print(f"⚠️ OpenAI Stylist generation failed: {e}")
        return "Enjoy your day! Dress comfortably for weather conditions."

def main():
    if len(sys.argv) < 2:
        print("Usage: python -m stylist_ai [zip_code] [wardrobe_directory]")
        print("Example: python -m stylist_ai 78701 .")
        sys.exit(1)
        
    zip_code = sys.argv[1]
    base_dir = Path(sys.argv[2]) if len(sys.argv) > 2 else Path(".")
    
    print(f"🕷️ Fetching weather details for Zip Code: {zip_code}...")
    weather = fetch_weather_forecast(zip_code)
    
    print("📂 Loading wardrobe inventory items...")
    wardrobe = load_wardrobe(base_dir)
    
    if not wardrobe:
        print("❌ Error: Wardrobe database is empty.")
        sys.exit(1)
        
    print("🧠 Custom styling outfit matches via AI...")
    recommendation = generate_recommendation(weather, wardrobe)
    
    print("\n" + "="*50)
    print("🧥 DAILY OUTFIT RECOMMENDATION")
    print("="*50)
    print(recommendation)
    print("="*50 + "\n")

if __name__ == "__main__":
    main()
