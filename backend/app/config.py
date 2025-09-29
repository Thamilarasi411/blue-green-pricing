# backend/app/config.py
import os
import yaml
from typing import Any, Dict




def load_config(path: str | None = None) -> Dict[str, Any]:
 """Load YAML config and apply environment overrides."""
path = path or os.environ.get("CONFIG_PATH", "config.yaml")
with open(path, "r") as f:
  cfg = yaml.safe_load(f) or {}


# secret key (for signing cookies) — allow override by environment
cfg["secret_key"] = os.environ.get("SECRET_KEY", cfg.get("secret_key") or "dev-secret")


# admin token (optional, used by admin endpoints)
cfg["admin_token"] = os.environ.get("ADMIN_TOKEN", cfg.get("admin_token"))
return cfg