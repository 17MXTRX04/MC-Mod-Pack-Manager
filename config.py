"""
config.py
---------
Lädt und speichert Einstellungen (Ordnerpfade, Theme, Profile, Splash, Fenster) in JSON.
"""

import json
import os
import platform
from pathlib import Path

APP_NAME = "MC Mod & Pack Manager"
CONFIG_DIR = Path.home() / ".mc_mod_manager"
CONFIG_FILE = CONFIG_DIR / "config.json"

def detect_minecraft_folder() -> Path:
    system = platform.system()
    if system == "Windows":
        appdata = os.getenv("APPDATA", str(Path.home() / "AppData" / "Roaming"))
        return Path(appdata) / ".minecraft"
    elif system == "Darwin":
        return Path.home() / "Library" / "Application Support" / "minecraft"
    return Path.home() / ".minecraft"

def default_config() -> dict:
    mc_folder = detect_minecraft_folder()
    return {
        "mods_folder": str(mc_folder / "mods"),
        "resourcepacks_folder": str(mc_folder / "resourcepacks"),
        "shaderpacks_folder": str(mc_folder / "shaderpacks"),
        "appearance_mode": "dark",
        "color_theme": "purple",
        "language": "de",
        "splash_mode": "random",
        "active_version": "",
        "active_profile": "",
        "window_geometry": "830x700",
        "auto_check_updates": True,
        "overwrite_on_duplicate": True,
        "move_files": False,
    }

def load_config() -> dict:
    CONFIG_DIR.mkdir(parents=True, exist_ok=True)
    if not CONFIG_FILE.exists():
        cfg = default_config()
        save_config(cfg)
        return cfg
    try:
        with open(CONFIG_FILE, "r", encoding="utf-8") as f:
            cfg = json.load(f)
        merged = default_config()
        merged.update(cfg)
        return merged
    except (json.JSONDecodeError, OSError):
        cfg = default_config()
        save_config(cfg)
        return cfg

def save_config(cfg: dict) -> None:
    CONFIG_DIR.mkdir(parents=True, exist_ok=True)
    with open(CONFIG_FILE, "w", encoding="utf-8") as f:
        json.dump(cfg, f, indent=2, ensure_ascii=False)
