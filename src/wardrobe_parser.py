"""
Day 059 - AI Weather Outfit Recommender
src/wardrobe_parser.py

Handles loading user wardrobe items from a local JSON database.
"""

import json
from pathlib import Path

WARDROBE_FILE = "wardrobe.json"

def init_wardrobe_json(base_dir: Path):
    """Creates a sample wardrobe database if missing."""
    wardrobe_path = base_dir / WARDROBE_FILE
    if not wardrobe_path.exists():
        default_wardrobe = {
            "outerwear": [
                "Heavy Wool Coat",
                "Light Denim Jacket",
                "Waterproof Windbreaker"
            ],
            "tops": [
                "White Cotton T-Shirt",
                "Blue Linen Long-Sleeve Shirt",
                "Grey Cashmere Sweater"
            ],
            "bottoms": [
                "Dark Blue Jeans",
                "Beige Chino Shorts",
                "Black Work Slacks"
            ],
            "shoes": [
                "White Leather Sneakers",
                "Brown Leather Boots",
                "Waterproof Running Shoes"
            ]
        }
        wardrobe_path.write_text(json.dumps(default_wardrobe, indent=2), encoding="utf-8")
        print(f"Created default wardrobe inventory database: {wardrobe_path}")

def load_wardrobe(base_dir: Path) -> dict:
    """Reads clothing inventory from JSON."""
    init_wardrobe_json(base_dir)
    wardrobe_path = base_dir / WARDROBE_FILE
    
    try:
        return json.loads(wardrobe_path.read_text(encoding="utf-8"))
    except Exception as e:
        print(f"⚠️ Failed to load wardrobe: {e}")
        return {}
