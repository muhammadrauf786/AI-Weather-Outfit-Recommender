import sys
from pathlib import Path
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from wardrobe_parser import load_wardrobe, WARDROBE_FILE

def test_wardrobe_json_creation(tmp_path):
    # Should create default wardrobe.json if missing
    wardrobe = load_wardrobe(tmp_path)
    
    assert (tmp_path / WARDROBE_FILE).exists()
    assert len(wardrobe["outerwear"]) == 3
    assert wardrobe["tops"][0] == "White Cotton T-Shirt"
