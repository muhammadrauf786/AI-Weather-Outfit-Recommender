# AI Weather Outfit Recommender: Weather to Wardrobe, Honest Limits

A small Python lifestyle sketch that fetches current weather for a United States zip code, loads a wardrobe inventory from JSON, and asks a language model to suggest an outfit using only the listed clothes.

Write-up with honest limits: https://muhammadrauf.com/ai-weather-outfit-recommender-weather-wardrobe/

## Honest scope

- Credit: separate weather, wardrobe and stylist modules, ten second weather timeout, specific stylist prompt at temperature 0.3, grouped wardrobe categories.
- Current weather endpoint labelled daily forecast, no hourly data, wind, feels like or ultraviolet index. Precipitation chance invented locally, 10 for clear and 50 otherwise, verified.
- Missing weather key returns a fixed mock day, not found and network failure return a different mock, empty payload becomes a default clear day, all verified and unlabelled in the recommendation.
- United States zip and imperial units hardcoded, verified with a London postcode. Bare numbers sent to the model with no unit label.
- Missing wardrobe.json auto creates a sample wardrobe and styles from it. List, string and wrong shaped inventories load without schema checks, missing directory crashes, all verified.
- Only your clothes is a prompt instruction: an invented purple spacesuit reply returned verbatim, verified. Empty reply and provider failure become generic advice.
- No occasion, dress code, preferences, laundry, warmth, waterproofing or yesterday memory. Wardrobe data sent raw to a model provider with no privacy note.
- Usage line names the wrong module, licence file was empty, one test covers sample wardrobe creation only.

## Installation

```bash
git clone https://github.com/muhammadrauf786/AI-Weather-Outfit-Recommender.git
cd AI-Weather-Outfit-Recommender
pip install -r requirements.txt
# Create a .env file with OPENWEATHER_API_KEY and OPENAI_API_KEY, then:
python -m src.stylist_ai 78701 .
```

## Usage

Write your own wardrobe.json before the first run, or the tool creates a sample wardrobe and styles from clothes you may not own. Check both keys loaded, and read the warning lines: mock weather and generic advice are not labelled in the recommendation text.

## Testing

Syntax checks passed on all five Python files on 28 December 2026. Weather, wardrobe and stylist functions executed directly with stubbed model, HTTP and dotenv dependencies covering missing keys, snow, empty and not found weather responses, a non United States postcode, list, string, wrong shaped and broken wardrobe files, a missing directory, an invented item reply and an empty reply. Existing test suite not run, pytest, the model library, requests and dotenv are not installed. No live weather or model call made.

## Build order

1. Label mock weather, sample wardrobe and generic advice in the output.
2. Real hourly forecast, explicit country and units, validated zip code.
3. Wardrobe schema with warmth, waterproofing, formality, colour and laundry.
4. Occasion and preference inputs, reply checked against inventory.
5. Timeout, retry, caching, privacy note, fixed usage line and broader tests.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Keep fallback labelling and honest limits explicit in any change.

## License

MIT, see [LICENSE](LICENSE).
