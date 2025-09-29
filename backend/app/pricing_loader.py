# backend/app/pricing_loader.py
import json
import os
from typing import Dict, Optional

class PricingLoader:
   """Load pricing JSON files (blue/green) and provide accessor + reload."""


def __init__(self, data_dir: str = "data"):
    self.data_dir = data_dir
    self.cache: Dict[str, dict] = {}
    self.load_all()


def load_all(self) -> None:
    for fname in ("blue.json", "green.json"):
        path = os.path.join(self.data_dir, fname)
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            try:
                self.cache[fname.split(".")[0]] = json.load(f)
            except json.JSONDecodeError:
                self.cache[fname.split(".")[0]] = {"error": "invalid json"}


def get(self, version: str) -> Optional[dict]:
    return self.cache.get(version)


def reload(self) -> None:
    self.cache = {}
    self.load_all()