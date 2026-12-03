# AI Weather Outfit Recommender

A lifestyle agent that recommends a weather-appropriate outfit every day.

## What it does

- Fetches the daily weather forecast (high/low, humidity, precipitation chance) for a zip code via the OpenWeatherMap API
- Reads your available clothes from a local `wardrobe.json` file
- Uses an LLM as a personal stylist to generate a stylish, weather-appropriate outfit recommendation
- Prints a friendly morning greeting and the recommendation to the terminal

## Features

- **Weather fetching:** High/Low temps, humidity and precipitation chance
- **Inventory mapping:** Parses a local JSON wardrobe list (e.g. "Blue Jeans", "Heavy Wool Coat", "Linen Shirt")
- **Stylist prompting:** Considers layering for cold, breathable fabrics for heat, and color matching

## Tech Stack

- Python 3.9+
- `python-dotenv`, `openai`, `requests`
- `sys.argv` for command-line arguments

## Usage

1. Install dependencies: `pip install -r requirements.txt`
2. Add your OpenWeatherMap API key to a `.env` file
3. Create a `wardrobe.json` file listing your clothes
4. Run the recommender with your zip code to get the outfit of the day

## Project Structure

- `src/weather_api.py` — fetches the forecast
- `src/wardrobe_parser.py` — reads the wardrobe file
- `src/stylist_ai.py` — LLM stylist logic

## License

MIT — see the LICENSE file.
