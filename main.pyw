"""
main.pyw
--------
MC Mod & Pack Manager v7.2
(Modrinth SHA-1 Updates, Papierkorb/Undo, pack.png, Duplikat- & Library-Schutz, Filter)
"""

import ctypes
import hashlib
import io
import json
import random
import re
import shutil
import subprocess
import sys
import threading
import urllib.request
import uuid
import webbrowser
import zipfile
from collections import Counter
from datetime import datetime
from pathlib import Path
from tkinter import filedialog, font as tkfont, messagebox

import customtkinter as ctk
from PIL import Image
from tkinterdnd2 import DND_FILES, TkinterDnD

import config as cfg_module

CFG = cfg_module.load_config()

TEXTS = {
    "de": {
        "drop_hint": "📦  Dateien hierher ziehen oder klicken zum Auswählen",
        "target_prefix": "Ziel",
        "search_placeholder": "🔍 Suchen (Strg+F)...",
        "filter_all": "Alle",
        "filter_on": "Nur An",
        "filter_off": "Nur Aus",
        "filter_new": "Neueste",
        "all_off": "Alle Aus",
        "all_on": "Alle An",
        "copy_list": "📋 Liste",
        "updates_btn": "⬆ Updates ({count})",
        "update_badge": "⬆ Update auf {ver}",
        "installed": "Installierte",
        "no_files": "Keine passenden Dateien in diesem Ordner gefunden.",
        "switch_on": "An",
        "switch_off": "Aus",
        "missing_dep": "⚠ Fehlt oder deaktiviert",
        "dup_warn": "⚠ Duplikat im Ordner erkannt!",
        "open_folder": "Ordner öffnen",
        "refresh": "↻ Aktualisieren",
        "undo_btn": "↩ Rückgängig",
        "settings": "⚙ Einstellungen",
        "settings_title": "Einstellungen",
        "mods_main": "Mods-Ordner (Main)",
        "ver_switch_title": "Mod-Version wechseln  (Aktive Version: {ver})",
        "prof_switch_title": "Mod-Profil wechseln  (Aktives Profil: {prof})",
        "unknown": "Unbekannt",
        "default_prof": "Standard ({ver})",
        "no_ver_folders": "Keine mods_<version> gefunden",
        "no_prof_folders": "Keine Profile für {ver} gefunden",
        "set_main": "Als Main setzen",
        "new_btn": "+ Neu",
        "ver_hint": "Schema: mods_(version) — z. B. mods_1.21.11",
        "prof_hint": "Schema: mods_(version)_(nr) — z. B. mods_1.21.11_2",
        "rp_folder": "Resourcepacks-Ordner",
        "sp_folder": "Shaderpacks-Ordner",
        "mode_label": "Modus",
        "theme_label": "Farbthema",
        "lang_label": "Sprache",
        "advanced_cb": "Erweiterte Einstellungen anzeigen (Advanced Settings)",
        "splash_label": "Splash-Screen",
        "splash_random": "Zufällig (Random)",
        "auto_upd_cb": "Beim Start automatisch auf Modrinth-Updates prüfen",
        "overwrite_cb": "Bei gleichem Dateinamen automatisch ersetzen (Update)",
        "move_cb": "Dateien verschieben statt kopieren (aus Downloads entfernen)",
        "browse": "Durchsuchen",
        "save": "Speichern",
        "select_title": "{mode} auswählen",
        "all_files": "Alle Dateien",
        "new_ver_title": "Neue Minecraft-Version erstellen",
        "new_ver_prompt": "Versionsnummer eingeben (z. B. 1.21.4):",
        "new_prof_title": "Neues Profil für MC {ver}",
        "new_prof_prompt": "Soll das neue Profil '{prof}' eine Kopie deiner aktuellen aktiven Mods enthalten?\n\n[Ja] = Aktuelle Mods kopieren\n[Nein] = Leeren Profil-Ordner erstellen",
        "dep_warn_title": "Abhängigkeits-Warnung",
        "dep_warn_msg": "'{name}' wird von folgenden aktiven Mods benötigt:\n• {deps}\n\nTrotzdem fortfahren?",
        "log_saved": "Einstellungen gespeichert.",
        "log_modrinth": "Modrinth im Standardbrowser geöffnet ({mode}).",
        "log_copied_list": "{count} aktive {mode} in die Zwischenablage kopiert.",
        "log_copied_empty": "Keine aktiven {mode} zum Kopieren vorhanden.",
        "log_created_ver": "Neuer Versionsordner erstellt: mods_{ver}",
        "log_created_prof": "Neues Profil erstellt: mods_{prof}",
        "log_activated": "Aktiviert: {name}",
        "log_deactivated": "Deaktiviert: {name}",
        "log_trashed": "In Papierkorb verschoben: {name} (Rückgängig verfügbar)",
        "log_restored": "Wiederhergestellt: {name}",
        "log_upd_found": "Modrinth-Check: {count} Mod-Update(s) für MC {ver} verfügbar!",
        "log_upd_done": "Aktualisiert über Modrinth: {name} -> {ver}",
        "log_upd_all": "{count} Mod(s) erfolgreich über Modrinth aktualisiert!",
        "log_master": "Master-Schalter: {count} {mode} {state}.",
        "state_on": "aktiviert",
        "state_off": "deaktiviert",
        "log_added": "Hinzugefügt: {name}",
        "log_updated": "Aktualisiert: {name}",
        "log_moved": "Verschoben: {name}",
        "log_moved_upd": "Verschoben & aktualisiert: {name}",
        "log_skip_dir": "Übersprungen (kein Datei-Pfad): {name}",
        "log_skip_ext": "Übersprungen: {name} (falsches Format für {mode})",
        "log_skip_dup": "Übersprungen (existiert bereits): {name}",
        "err_generic": "Fehler: {err}",
        "err_mc_running": "ABBRUCH: Minecraft läuft gerade noch! Bitte schließe das Spiel vor dem Wechseln.",
        "err_ver_invalid": "Ungültige Versionsnummer! Bitte Schema wie 1.21.4 nutzen.",
        "err_ver_missing": "FEHLER: Ordner 'mods_{ver}' existiert nicht.",
        "err_prof_missing": "FEHLER: Profil-Ordner 'mods_{prof}' existiert nicht.",
        "err_no_ver": "FEHLER: Im aktuellen 'mods'-Ordner konnte keine Version erkannt werden — Wechsel abgebrochen!",
        "err_ver_exists": "FEHLER: Zielordner 'mods_{slot}' existiert bereits — bitte zuerst aufräumen!",
        "err_rollback": "FEHLER beim Wechsel ({err}) — ursprünglicher 'mods'-Ordner wurde wiederhergestellt!",
        "log_ver_backup": "Aktuelles Main gesichert als: mods_{slot}",
        "log_ver_ok": "Erfolg: 'mods_{ver}' ist jetzt dein neuer Main-Ordner!",
        "log_prof_ok": "Erfolg: Profil '{prof}' ist jetzt aktiv (vorheriges liegt in 'mods_{prof}')!",
    },
    "en": {
        "drop_hint": "📦  Drag & drop files here or click to browse",
        "target_prefix": "Target",
        "search_placeholder": "🔍 Search (Ctrl+F)...",
        "filter_all": "All",
        "filter_on": "Enabled",
        "filter_off": "Disabled",
        "filter_new": "Newest",
        "all_off": "All Off",
        "all_on": "All On",
        "copy_list": "📋 List",
        "updates_btn": "⬆ Updates ({count})",
        "update_badge": "⬆ Update to {ver}",
        "installed": "Installed",
        "no_files": "No matching files found in this folder.",
        "switch_on": "On",
        "switch_off": "Off",
        "missing_dep": "⚠ Missing or disabled",
        "dup_warn": "⚠ Duplicate mod detected in folder!",
        "open_folder": "Open Folder",
        "refresh": "↻ Refresh",
        "undo_btn": "↩ Undo",
        "settings": "⚙ Settings",
        "settings_title": "Settings",
        "mods_main": "Mods Folder (Main)",
        "ver_switch_title": "Switch Mod Version  (Active Version: {ver})",
        "prof_switch_title": "Switch Mod Profile  (Active Profile: {prof})",
        "unknown": "Unknown",
        "default_prof": "Default ({ver})",
        "no_ver_folders": "No mods_<version> found",
        "no_prof_folders": "No profiles found for {ver}",
        "set_main": "Set as Main",
        "new_btn": "+ New",
        "ver_hint": "Pattern: mods_(version) — e.g. mods_1.21.11",
        "prof_hint": "Pattern: mods_(version)_(no) — e.g. mods_1.21.11_2",
        "rp_folder": "Resourcepacks Folder",
        "sp_folder": "Shaderpacks Folder",
        "mode_label": "Mode",
        "theme_label": "Color Theme",
        "lang_label": "Language",
        "advanced_cb": "Show Advanced Settings",
        "splash_label": "Splash Screen",
        "splash_random": "Random",
        "auto_upd_cb": "Automatically check Modrinth for updates on startup",
        "overwrite_cb": "Automatically overwrite on duplicate filename (Update)",
        "move_cb": "Move files instead of copying (remove from Downloads)",
        "browse": "Browse",
        "save": "Save",
        "select_title": "Select {mode}",
        "all_files": "All Files",
        "new_ver_title": "Create New Minecraft Version",
        "new_ver_prompt": "Enter version number (e.g. 1.21.4):",
        "new_prof_title": "New Profile for MC {ver}",
        "new_prof_prompt": "Should the new profile '{prof}' copy your currently active mods?\n\n[Yes] = Copy active mods\n[No] = Create empty profile folder",
        "dep_warn_title": "Dependency Warning",
        "dep_warn_msg": "'{name}' is required by these active mods:\n• {deps}\n\nContinue anyway?",
        "log_saved": "Settings saved.",
        "log_modrinth": "Opened Modrinth in default browser ({mode}).",
        "log_copied_list": "Copied {count} active {mode} to clipboard.",
        "log_copied_empty": "No active {mode} found to copy.",
        "log_created_ver": "Created new version folder: mods_{ver}",
        "log_created_prof": "Created new profile folder: mods_{prof}",
        "log_activated": "Enabled: {name}",
        "log_deactivated": "Disabled: {name}",
        "log_trashed": "Moved to trash: {name} (Undo available)",
        "log_restored": "Restored: {name}",
        "log_upd_found": "Modrinth check: {count} mod update(s) available for MC {ver}!",
        "log_upd_done": "Updated via Modrinth: {name} -> {ver}",
        "log_upd_all": "Successfully updated {count} mod(s) via Modrinth!",
        "log_master": "Master switch: {count} {mode} {state}.",
        "state_on": "enabled",
        "state_off": "disabled",
        "log_added": "Added: {name}",
        "log_updated": "Updated: {name}",
        "log_moved": "Moved: {name}",
        "log_moved_upd": "Moved & updated: {name}",
        "log_skip_dir": "Skipped (not a file): {name}",
        "log_skip_ext": "Skipped: {name} (wrong format for {mode})",
        "log_skip_dup": "Skipped (already exists): {name}",
        "err_generic": "Error: {err}",
        "err_mc_running": "ABORTED: Minecraft is currently running! Please close the game before switching.",
        "err_ver_invalid": "Invalid version number! Please use format like 1.21.4.",
        "err_ver_missing": "ERROR: Folder 'mods_{ver}' does not exist.",
        "err_prof_missing": "ERROR: Profile folder 'mods_{prof}' does not exist.",
        "err_no_ver": "ERROR: Could not detect a version number in current 'mods' folder — switch aborted!",
        "err_ver_exists": "ERROR: Target folder 'mods_{slot}' already exists — please clean it up first!",
        "err_rollback": "ERROR during switch ({err}) — original 'mods' folder was safely restored!",
        "log_ver_backup": "Backed up current Main as: mods_{slot}",
        "log_ver_ok": "Success: 'mods_{ver}' is now your new Main folder!",
        "log_prof_ok": "Success: Profile '{prof}' is now active (previous moved to 'mods_{prof}')!",
    },
}
LANG_DISPLAY_TO_CODE = {"Deutsch (German)": "de", "English": "en"}
LANG_CODE_TO_DISPLAY = {"de": "Deutsch (German)", "en": "English"}

def tr(cfg: dict, key: str, **kwargs) -> str:
    lang = cfg.get("language", "de")
    table = TEXTS.get(lang, TEXTS["de"])
    text = table.get(key, TEXTS["de"].get(key, key))
    return text.format(**kwargs) if kwargs else text

THEMES = {
    "purple": {"ctk": "blue", "accent": "#6c4cff", "hover": "#5a3ce0", "btn_text": "#ffffff", "switch_knob": "#e6e6f0"},
    "green": {"ctk": "green", "accent": "#2fa572", "hover": "#238259", "btn_text": "#ffffff", "switch_knob": "#e6e6f0"},
    "red": {"ctk": "blue", "accent": "#e53935", "hover": "#b71c1c", "btn_text": "#ffffff", "switch_knob": "#e6e6f0"},
    "pink": {"ctk": "blue", "accent": "#ec4899", "hover": "#db2777", "btn_text": "#ffffff", "switch_knob": "#e6e6f0"},
    "white": {"ctk": "blue", "accent": "#f4f4f8", "hover": "#d4d4dc", "btn_text": "#07070a", "switch_knob": "#050507"},
    "blue": {"ctk": "blue", "accent": "#3b8ed0", "hover": "#2d72aa", "btn_text": "#ffffff", "switch_knob": "#e6e6f0"},
    "dark-blue": {"ctk": "dark-blue", "accent": "#1f538d", "hover": "#163d69", "btn_text": "#ffffff", "switch_knob": "#e6e6f0"},
}

PALETTES = {
    "dark": {
        "bg": "#07070a", "panel": "#111116", "card": "#17171f", "sub_btn": "#1c1c24",
        "text": "#e6e6f0", "text_dim": "#78788a", "log_text": "#c8c8d4",
        "border": "#2a2a35", "scroll": "#2a2a35", "titlebar": 0x000A0707, "dark_bar": 1,
    },
    "light": {
        "bg": "#eef0f6", "panel": "#ffffff", "card": "#e4e7f0", "sub_btn": "#dce0ec",
        "text": "#0d0e12", "text_dim": "#4b5062", "log_text": "#181a22",
        "border": "#c5cad9", "scroll": "#b8bfd1", "titlebar": 0x00F6F0EE, "dark_bar": 0,
    },
}

def get_palette(cfg: dict) -> dict:
    mode = cfg.get("appearance_mode", "dark")
    return PALETTES.get(mode, PALETTES["dark"])

def get_theme_colors(cfg: dict) -> dict:
    mode = cfg.get("appearance_mode", "dark")
    theme_key = cfg.get("color_theme", "purple")
    if mode == "light" and theme_key == "white":
        theme_key = "purple"
    base = dict(THEMES.get(theme_key, THEMES["purple"]))
    if mode == "light":
        base["switch_knob"] = "#0d0e12"
    return base

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme(get_theme_colors(CFG)["ctk"])

BASE_DIR = Path(getattr(sys, "_MEIPASS", Path(__file__).parent))
ASSETS_DIR = BASE_DIR / "assets"
TRASH_DIR = cfg_module.CONFIG_DIR / "trash"
SPLASH_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp"}

ACCEPTED_EXTENSIONS = {"Mods": {".jar"}, "Resourcepacks": {".zip"}, "Shaderpacks": {".zip"}}
CONFIG_KEYS = {"Mods": "mods_folder", "Resourcepacks": "resourcepacks_folder", "Shaderpacks": "shaderpacks_folder"}
BUILTIN_MOD_IDS = {"minecraft", "java", "fabricloader", "fabric-loader", "quilt_loader", "forge", "neoforge", "mixinextras"}

VERSION_FOLDER_RE = re.compile(r"^mods_(\d+\.\d+(?:\.\d+)?)$", re.IGNORECASE)
PROFILE_FOLDER_RE = re.compile(r"^mods_(\d+\.\d+(?:\.\d+)?)_([a-zA-Z0-9-]+)$", re.IGNORECASE)
def apply_window_chrome(window, cfg: dict) -> None:
    if not sys.platform.startswith("win"):
        return
    pal = get_palette(cfg)
    try:
        window.update_idletasks()
        hwnd = ctypes.windll.user32.GetParent(window.winfo_id()) or window.winfo_id()
        dark_mode = ctypes.c_int(pal["dark_bar"])
        ctypes.windll.dwmapi.DwmSetWindowAttribute(hwnd, 20, ctypes.byref(dark_mode), ctypes.sizeof(dark_mode))
        caption_color = ctypes.c_int(pal["titlebar"])
        ctypes.windll.dwmapi.DwmSetWindowAttribute(hwnd, 35, ctypes.byref(caption_color), ctypes.sizeof(caption_color))
    except Exception:
        pass

def load_steam_fonts_temporarily() -> None:
    if not sys.platform.startswith("win"):
        return
    steam_font_dirs = [
        Path(r"C:\Program Files (x86)\Steam\tenfoot\resource\fonts"),
        Path(r"C:\Program Files (x86)\Steam\public"),
        Path(r"C:\Program Files\Steam\tenfoot\resource\fonts"),
    ]
    for folder in steam_font_dirs:
        if folder.exists():
            for font_file in folder.glob("MotivaSans*.ttf"):
                try:
                    ctypes.windll.gdi32.AddFontResourceExW(str(font_file), 0x10, 0)
                except Exception:
                    pass

def get_steam_font_family(root) -> str:
    load_steam_fonts_temporarily()
    available = set(tkfont.families(root))
    for candidate in ("Motiva Sans", "Segoe UI", "Arial"):
        if candidate in available:
            return candidate
    return "Segoe UI"

def is_minecraft_running() -> bool:
    if not sys.platform.startswith("win"):
        return False
    try:
        out = subprocess.check_output(
            ["tasklist", "/FI", "IMAGENAME eq javaw.exe", "/NH"],
            creationflags=0x08000000, text=True, stderr=subprocess.DEVNULL,
        )
        return "javaw.exe" in out.lower()
    except Exception:
        return False

def compute_sha1(file_path: Path) -> str:
    h = hashlib.sha1()
    with open(file_path, "rb") as f:
        while chunk := f.read(65536):
            h.update(chunk)
    return h.hexdigest()
def query_modrinth_updates(hashes: list[str], mc_version: str, loader: str = "fabric") -> dict[str, dict]:
    if not hashes or not mc_version:
        return {}
    slash = chr(47)
    url = f"https:{slash}{slash}https://modrinth.com{slash}v2{slash}version_files{slash}update"
    payload = json.dumps({
        "hashes": hashes,
        "algorithm": "sha1",
        "loaders": [loader],
        "game_versions": [mc_version],
    }).encode("utf-8")
    req = urllib.request.Request(
        url, data=payload, method="POST",
        headers={
            "Content-Type": "application/json",
            "User-Agent": "17MXTRX04/MC-Mod-Pack-Manager/7.2",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=8) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except Exception:
        return {}

def download_file_from_url(url: str, dest: Path) -> bool:
    req = urllib.request.Request(url, headers={"User-Agent": "17MXTRX04/MC-Mod-Pack-Manager/7.2"})
    try:
        with urllib.request.urlopen(req, timeout=15) as resp, open(dest, "wb") as out:
            shutil.copyfileobj(resp, out)
        return True
    except Exception:
        return False

def get_available_splashes() -> dict[str, Path]:
    result: dict[str, Path] = {}
    if not ASSETS_DIR.exists():
        return result
    for p in sorted(ASSETS_DIR.iterdir(), key=lambda x: x.name.lower()):
        if p.is_file() and p.suffix.lower() in SPLASH_EXTENSIONS and p.stem.lower().startswith("splash"):
            raw_label = p.stem[7:] if len(p.stem) > 7 else "default"
            label = raw_label.replace("_", " ").replace("-", " ").title()
            result[label] = p
    return result

def pick_splash_image(cfg: dict) -> Path | None:
    splashes = get_available_splashes()
    if not splashes:
        return None
    mode = cfg.get("splash_mode", "random")
    if mode != "random" and mode in splashes:
        return splashes[mode]
    return random.choice(list(splashes.values()))
def read_pack_icon(zip_path: Path) -> ctk.CTkImage | None:
    try:
        with zipfile.ZipFile(zip_path, "r") as zf:
            if "pack.png" in zf.namelist():
                pil_img = Image.open(io.BytesIO(zf.read("pack.png"))).convert("RGBA")
                return ctk.CTkImage(light_image=pil_img, dark_image=pil_img, size=(34, 34))
    except Exception:
        pass
    return None

def read_mod_metadata(jar_path: Path) -> dict:
    clean_filename = jar_path.name[:-9] if jar_path.name.lower().endswith(".disabled") else jar_path.name
    fallback = {
        "id": clean_filename.lower(), "name": clean_filename, "version": "",
        "description": "", "icon": None, "depends": [], "provides": [],
    }
    if not clean_filename.lower().endswith(".jar"):
        return fallback

    try:
        with zipfile.ZipFile(jar_path, "r") as zf:
            names = zf.namelist()
            depends = []
            provides = []
            if "fabric.mod.json" in names:
                data = json.loads(zf.read("fabric.mod.json").decode("utf-8", errors="ignore"))
                mod_id = str(data.get("id") or clean_filename).lower()
                name = data.get("name") or mod_id
                version = data.get("version", "")
                desc = (data.get("description") or "").strip().splitlines()[0] if data.get("description") else ""
                raw_dep = data.get("depends")
                if isinstance(raw_dep, dict):
                    depends = [k.lower() for k in raw_dep.keys() if k.lower() not in BUILTIN_MOD_IDS]
                raw_prov = data.get("provides")
                if isinstance(raw_prov, list):
                    provides = [str(p).lower() for p in raw_prov]
                icon_entry = data.get("icon")
                if isinstance(icon_entry, dict) and icon_entry:
                    icon_entry = list(icon_entry.values())[-1]
            elif "quilt.mod.json" in names:
                raw = json.loads(zf.read("quilt.mod.json").decode("utf-8", errors="ignore"))
                loader = raw.get("quilt_loader", {})
                meta = loader.get("metadata", {})
                mod_id = str(loader.get("id") or clean_filename).lower()
                name = meta.get("name") or mod_id
                version = loader.get("version", "")
                desc = (meta.get("description") or "").strip().splitlines()[0] if meta.get("description") else ""
                icon_entry = meta.get("icon")
            else:
                return fallback

            ctk_icon = None
            if isinstance(icon_entry, str):
                icon_clean = icon_entry.lstrip("/")
                if icon_clean in names:
                    img_bytes = zf.read(icon_clean)
                    pil_img = Image.open(io.BytesIO(img_bytes)).convert("RGBA")
                    ctk_icon = ctk.CTkImage(light_image=pil_img, dark_image=pil_img, size=(34, 34))

            return {
                "id": mod_id, "name": name, "version": version, "description": desc,
                "icon": ctk_icon, "depends": depends, "provides": provides,
            }
    except Exception:
        return fallback
def apply_custom_app_icon(window) -> None:
    if sys.platform.startswith("win"):
        try:
            ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID("mc.mod.pack.manager.v72")
        except Exception:
            pass

    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    ico_path = ASSETS_DIR / "app_icon.ico"

    source_img = None
    for name in ("app_icon.ico", "icon.ico", "icon.png", "icon.jpg", "splash_red.jpg", "splash_blue.jpg"):
        candidate = ASSETS_DIR / name
        if candidate.exists():
            source_img = candidate
            break
    if not source_img:
        source_img = pick_splash_image(CFG)
    if not source_img:
        return

    try:
        if source_img.suffix.lower() == ".ico":
            window.iconbitmap(str(source_img))
            return
        pil_img = Image.open(source_img).convert("RGBA")
        pil_img.save(ico_path, format="ICO", sizes=[(16, 16), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)])
        window.iconbitmap(str(ico_path))
    except Exception:
        pass

def is_plausible_mc_version(ver: str) -> bool:
    parts = ver.split(".")
    try:
        major = int(parts[0])
        minor = int(parts[1])
    except (ValueError, IndexError):
        return False
    if major == 1 and 7 <= minor <= 29:
        return True
    if 26 <= major <= 40:
        return True
    return False

def find_version_folders(mods_path: Path) -> list[str]:
    parent = mods_path.parent
    if not parent.exists():
        return []
    versions = []
    for entry in parent.iterdir():
        if entry.is_dir():
            m = VERSION_FOLDER_RE.match(entry.name)
            if m:
                versions.append(m.group(1))
    return sorted(versions)
def find_profile_folders(mods_path: Path, version: str | None) -> list[str]:
    if not version:
        return []
    parent = mods_path.parent
    if not parent.exists():
        return []
    profiles = []
    for entry in parent.iterdir():
        if entry.is_dir():
            m = PROFILE_FOLDER_RE.match(entry.name)
            if m and m.group(1) == version:
                profiles.append(f"{m.group(1)}_{m.group(2)}")
    return sorted(profiles, key=lambda s: (len(s), s))

def get_next_profile_name(mods_path: Path, version: str) -> str:
    existing = set(find_profile_folders(mods_path, version))
    idx = 2
    while f"{version}_{idx}" in existing:
        idx += 1
    return f"{version}_{idx}"

def detect_active_mc_version(mods_path: Path, cfg: dict | None = None) -> str | None:
    if mods_path.exists():
        explicit_found = []
        fallback_found = []
        explicit_re = re.compile(r"(?:for[-_]?mc[-_]?|mc[-_]?|\+)(\d+\.\d+(?:\.\d+)?)", re.IGNORECASE)
        general_re = re.compile(r"[-_](\d+\.\d+(?:\.\d+)?)(?=\.jar$|$)", re.IGNORECASE)

        for entry in mods_path.iterdir():
            if not entry.is_file():
                continue
            name = entry.name[:-9] if entry.name.lower().endswith(".disabled") else entry.name
            if not name.lower().endswith(".jar"):
                continue
            exp_hits = [v for v in explicit_re.findall(name) if is_plausible_mc_version(v)]
            if exp_hits:
                explicit_found.append(exp_hits[-1])
            else:
                gen_hits = [v for v in general_re.findall(name) if is_plausible_mc_version(v)]
                if gen_hits:
                    fallback_found.append(gen_hits[-1])

        pool = explicit_found if explicit_found else fallback_found
        if pool:
            counts = Counter(pool)
            top_ver, top_cnt = counts.most_common(1)[0]
            total = len(pool)
            if top_cnt >= 2 or (total == 1 and explicit_found) or (top_cnt / total >= 0.5):
                if cfg is not None and cfg.get("active_version") != top_ver:
                    cfg["active_version"] = top_ver
                    if cfg.get("active_profile") and not cfg["active_profile"].startswith(f"{top_ver}_"):
                        cfg["active_profile"] = ""
                    cfg_module.save_config(cfg)
                return top_ver

    if cfg and cfg.get("active_version"):
        return cfg["active_version"]
    return None

def get_active_profile_display(cfg: dict, current_ver: str | None) -> str:
    if not current_ver:
        return tr(cfg, "unknown")
    active_prof = cfg.get("active_profile", "")
    if active_prof and active_prof.startswith(f"{current_ver}_"):
        return active_prof
    return tr(cfg, "default_prof", ver=current_ver)
def open_folder_in_explorer(path: Path) -> None:
    path.mkdir(parents=True, exist_ok=True)
    if sys.platform.startswith("win"):
        subprocess.Popen(["explorer", str(path)])
    elif sys.platform == "darwin":
        subprocess.Popen(["open", str(path)])
    else:
        subprocess.Popen(["xdg-open", str(path)])

def parse_dropped_paths(raw: str, root: TkinterDnD.Tk) -> list[str]:
    return list(root.tk.splitlist(raw))

def show_splash(root: TkinterDnD.Tk, font_family: str, on_done, duration_ms: int = 2500) -> None:
    root.withdraw()
    colors = get_theme_colors(CFG)
    pal = get_palette(CFG)
    WIDTH, HEIGHT = 480, 420
    splash = ctk.CTkToplevel(root)
    splash.overrideredirect(True)
    splash.configure(fg_color=pal["bg"])
    splash.update_idletasks()
    sw, sh = splash.winfo_screenwidth(), splash.winfo_screenheight()
    splash.geometry(f"{WIDTH}x{HEIGHT}+{(sw - WIDTH) // 2}+{(sh - HEIGHT) // 2}")

    splash_path = pick_splash_image(CFG)
    if splash_path and splash_path.exists():
        pil_img = Image.open(splash_path)
        ctk_img = ctk.CTkImage(light_image=pil_img, dark_image=pil_img, size=(300, 300))
        ctk.CTkLabel(splash, image=ctk_img, text="", fg_color=pal["bg"]).pack(pady=(45, 16))
    else:
        ctk.CTkLabel(splash, text="⛏", font=ctk.CTkFont(family=font_family, size=48), fg_color=pal["bg"]).pack(pady=(60, 16))

    ctk.CTkLabel(
        splash, text=cfg_module.APP_NAME,
        font=ctk.CTkFont(family=font_family, size=18, weight="bold"),
        fg_color=pal["bg"], text_color=pal["text"],
    ).pack(pady=(0, 20))

    progress = ctk.CTkProgressBar(splash, mode="indeterminate", width=280, height=4, fg_color=pal["panel"], progress_color=colors["accent"])
    progress.pack(pady=8)
    progress.start()

    def finish():
        progress.stop()
        splash.destroy()
        root.deiconify()
        apply_window_chrome(root, CFG)
        apply_custom_app_icon(root)
        on_done()

    splash.after(duration_ms, finish)
class SettingsDialog(ctk.CTkToplevel):
    def __init__(self, master, cfg: dict, font_family: str, on_save, on_switch_version, on_switch_profile, on_log):
        super().__init__(master)
        self.cfg = cfg
        self.font_family = font_family
        self.on_save = on_save
        self.on_switch_version = on_switch_version
        self.on_switch_profile = on_switch_profile
        self.on_log = on_log
        colors = get_theme_colors(cfg)
        pal = get_palette(cfg)

        self.title(tr(cfg, "settings_title"))
        self.geometry("620x670")
        self.resizable(False, False)
        self.configure(fg_color=pal["bg"])
        self.grab_set()
        self.after(10, lambda: apply_window_chrome(self, self.cfg))
        self.after(20, lambda: apply_custom_app_icon(self))

        pad = {"padx": 20, "pady": (10, 4)}
        ctk.CTkLabel(self, text=tr(cfg, "mods_main"), anchor="w", fg_color=pal["bg"], text_color=pal["text"], font=ctk.CTkFont(family=font_family, size=13)).pack(fill="x", **pad)
        self.mods_entry = self._folder_row(self.cfg["mods_folder"], pal)

        mods_path = Path(self.cfg["mods_folder"])
        self.active_ver = detect_active_mc_version(mods_path, self.cfg)
        active_ver_label = self.active_ver or tr(cfg, "unknown")

        ver_box = ctk.CTkFrame(self, fg_color=pal["panel"], bg_color=pal["bg"], corner_radius=10)
        ver_box.pack(fill="x", padx=20, pady=(12, 4))

        ctk.CTkLabel(
            ver_box, text=tr(cfg, "ver_switch_title", ver=active_ver_label),
            anchor="w", fg_color=pal["panel"], font=ctk.CTkFont(family=font_family, size=13, weight="bold"), text_color=pal["text"],
        ).pack(fill="x", padx=12, pady=(10, 6))

        ver_row = ctk.CTkFrame(ver_box, fg_color=pal["panel"], bg_color=pal["panel"])
        ver_row.pack(fill="x", padx=12, pady=(0, 4))

        versions = find_version_folders(mods_path)
        ver_values = versions if versions else [tr(cfg, "no_ver_folders")]
        self.ver_menu = ctk.CTkOptionMenu(
            ver_row, values=ver_values, width=230, fg_color=pal["card"], bg_color=pal["panel"], text_color=pal["text"],
            button_color=colors["accent"], button_hover_color=colors["hover"],
            font=ctk.CTkFont(family=font_family, size=12),
        )
        self.ver_menu.set(ver_values[0])
        self.ver_menu.pack(side="left")

        self.new_ver_btn = ctk.CTkButton(
            ver_row, text=tr(cfg, "new_btn"), width=72, fg_color=pal["card"], bg_color=pal["panel"], hover_color=pal["sub_btn"],
            text_color=pal["text"], font=ctk.CTkFont(family=font_family, size=12, weight="bold"),
            command=self._create_new_version,
        )
        self.new_ver_btn.pack(side="left", padx=(8, 0))

        self.switch_ver_btn = ctk.CTkButton(
            ver_row, text=tr(cfg, "set_main"), width=135,
            fg_color=colors["accent"], bg_color=pal["panel"], hover_color=colors["hover"], text_color=colors["btn_text"],
            font=ctk.CTkFont(family=font_family, size=12, weight="bold"),
            command=self._trigger_version_switch, state="normal" if versions else "disabled",
        )
        self.switch_ver_btn.pack(side="right")

        ctk.CTkLabel(ver_box, text=tr(cfg, "ver_hint"), anchor="w", fg_color=pal["panel"], text_color=pal["text_dim"], font=ctk.CTkFont(family=font_family, size=11)).pack(fill="x", padx=12, pady=(2, 10))
        prof_box = ctk.CTkFrame(self, fg_color=pal["panel"], bg_color=pal["bg"], corner_radius=10)
        prof_box.pack(fill="x", padx=20, pady=(8, 4))

        active_prof_label = get_active_profile_display(cfg, self.active_ver)
        ctk.CTkLabel(
            prof_box, text=tr(cfg, "prof_switch_title", prof=active_prof_label),
            anchor="w", fg_color=pal["panel"], font=ctk.CTkFont(family=font_family, size=13, weight="bold"), text_color=pal["text"],
        ).pack(fill="x", padx=12, pady=(10, 6))

        prof_row = ctk.CTkFrame(prof_box, fg_color=pal["panel"], bg_color=pal["panel"])
        prof_row.pack(fill="x", padx=12, pady=(0, 4))

        profiles = find_profile_folders(mods_path, self.active_ver)
        prof_values = profiles if profiles else [tr(cfg, "no_prof_folders", ver=active_ver_label)]
        self.prof_menu = ctk.CTkOptionMenu(
            prof_row, values=prof_values, width=230, fg_color=pal["card"], bg_color=pal["panel"], text_color=pal["text"],
            button_color=colors["accent"], button_hover_color=colors["hover"],
            font=ctk.CTkFont(family=font_family, size=12),
        )
        self.prof_menu.set(prof_values[0])
        self.prof_menu.pack(side="left")

        self.new_prof_btn = ctk.CTkButton(
            prof_row, text=tr(cfg, "new_btn"), width=72, fg_color=pal["card"], bg_color=pal["panel"], hover_color=pal["sub_btn"],
            text_color=pal["text"], font=ctk.CTkFont(family=font_family, size=12, weight="bold"),
            command=self._create_new_profile, state="normal" if self.active_ver else "disabled",
        )
        self.new_prof_btn.pack(side="left", padx=(8, 0))

        self.switch_prof_btn = ctk.CTkButton(
            prof_row, text=tr(cfg, "set_main"), width=135,
            fg_color=colors["accent"], bg_color=pal["panel"], hover_color=colors["hover"], text_color=colors["btn_text"],
            font=ctk.CTkFont(family=font_family, size=12, weight="bold"),
            command=self._trigger_profile_switch, state="normal" if profiles else "disabled",
        )
        self.switch_prof_btn.pack(side="right")

        ctk.CTkLabel(prof_box, text=tr(cfg, "prof_hint"), anchor="w", fg_color=pal["panel"], text_color=pal["text_dim"], font=ctk.CTkFont(family=font_family, size=11)).pack(fill="x", padx=12, pady=(2, 10))

        ctk.CTkLabel(self, text=tr(self.cfg, "rp_folder"), anchor="w", fg_color=pal["bg"], text_color=pal["text"], font=ctk.CTkFont(family=font_family, size=13)).pack(fill="x", **pad)
        self.rp_entry = self._folder_row(self.cfg["resourcepacks_folder"], pal)

        ctk.CTkLabel(self, text=tr(self.cfg, "sp_folder"), anchor="w", fg_color=pal["bg"], text_color=pal["text"], font=ctk.CTkFont(family=font_family, size=13)).pack(fill="x", **pad)
        self.sp_entry = self._folder_row(self.cfg["shaderpacks_folder"], pal)
        row1 = ctk.CTkFrame(self, fg_color=pal["bg"], bg_color=pal["bg"])
        row1.pack(fill="x", padx=20, pady=(14, 4))

        ctk.CTkLabel(row1, text=tr(self.cfg, "mode_label"), fg_color=pal["bg"], text_color=pal["text"], font=ctk.CTkFont(family=font_family, size=13)).grid(row=0, column=0, sticky="w")
        self.app_mode_menu = ctk.CTkOptionMenu(
            row1, values=["Dark", "Light"], width=95, fg_color=pal["card"], bg_color=pal["bg"], text_color=pal["text"],
            button_color=colors["accent"], button_hover_color=colors["hover"],
            command=self._on_appearance_change, font=ctk.CTkFont(family=font_family, size=12),
        )
        self.app_mode_menu.set("Light" if self.cfg.get("appearance_mode", "dark") == "light" else "Dark")
        self.app_mode_menu.grid(row=0, column=1, padx=(6, 14))

        ctk.CTkLabel(row1, text=tr(self.cfg, "theme_label"), fg_color=pal["bg"], text_color=pal["text"], font=ctk.CTkFont(family=font_family, size=13)).grid(row=0, column=2, sticky="w")
        is_light = self.cfg.get("appearance_mode", "dark") == "light"
        theme_vals = [k for k in THEMES.keys() if not (is_light and k == "white")]
        self.theme_menu = ctk.CTkOptionMenu(
            row1, values=theme_vals, width=115, fg_color=pal["card"], bg_color=pal["bg"], text_color=pal["text"],
            button_color=colors["accent"], button_hover_color=colors["hover"],
            command=self._preview_theme, font=ctk.CTkFont(family=font_family, size=12),
        )
        cur_theme = self.cfg.get("color_theme", "purple")
        self.theme_menu.set(cur_theme if cur_theme in theme_vals else "purple")
        self.theme_menu.grid(row=0, column=3, padx=(6, 14))

        ctk.CTkLabel(row1, text=tr(self.cfg, "lang_label"), fg_color=pal["bg"], text_color=pal["text"], font=ctk.CTkFont(family=font_family, size=13)).grid(row=0, column=4, sticky="w")
        self.lang_menu = ctk.CTkOptionMenu(
            row1, values=list(LANG_DISPLAY_TO_CODE.keys()), width=140, fg_color=pal["card"], bg_color=pal["bg"], text_color=pal["text"],
            button_color=colors["accent"], button_hover_color=colors["hover"],
            font=ctk.CTkFont(family=font_family, size=12),
        )
        self.lang_menu.set(LANG_CODE_TO_DISPLAY.get(self.cfg.get("language", "de"), "Deutsch (German)"))
        self.lang_menu.grid(row=0, column=5, padx=(6, 0))

        self.advanced_var = ctk.BooleanVar(value=False)
        self.advanced_cb = ctk.CTkCheckBox(
            self, text=tr(self.cfg, "advanced_cb"), variable=self.advanced_var,
            command=self._toggle_advanced, fg_color=colors["accent"], bg_color=pal["bg"],
            text_color=pal["text"], hover_color=colors["hover"], checkmark_color=colors["btn_text"],
            font=ctk.CTkFont(family=font_family, size=13, weight="bold"),
        )
        self.advanced_cb.pack(anchor="w", padx=20, pady=(14, 4))
        self.adv_frame = ctk.CTkFrame(self, fg_color=pal["panel"], bg_color=pal["bg"], corner_radius=10)

        row2 = ctk.CTkFrame(self.adv_frame, fg_color=pal["panel"], bg_color=pal["panel"])
        row2.pack(fill="x", padx=12, pady=(12, 6))

        ctk.CTkLabel(row2, text=tr(self.cfg, "splash_label"), fg_color=pal["panel"], text_color=pal["text"], font=ctk.CTkFont(family=font_family, size=13)).pack(side="left")

        self.splash_random_label = tr(self.cfg, "splash_random")
        available_splashes = list(get_available_splashes().keys())
        splash_options = [self.splash_random_label] + available_splashes

        self.splash_menu = ctk.CTkOptionMenu(
            row2, values=splash_options, width=210, fg_color=pal["card"], bg_color=pal["panel"], text_color=pal["text"],
            button_color=colors["accent"], button_hover_color=colors["hover"],
            font=ctk.CTkFont(family=font_family, size=12),
        )
        saved_splash = self.cfg.get("splash_mode", "random")
        self.splash_menu.set(saved_splash if (saved_splash != "random" and saved_splash in available_splashes) else self.splash_random_label)
        self.splash_menu.pack(side="left", padx=(12, 0))

        self.auto_upd_var = ctk.BooleanVar(value=self.cfg.get("auto_check_updates", True))
        self.auto_upd_cb = ctk.CTkCheckBox(
            self.adv_frame, text=tr(self.cfg, "auto_upd_cb"), variable=self.auto_upd_var, fg_color=colors["accent"], bg_color=pal["panel"],
            text_color=pal["text"], hover_color=colors["hover"], checkmark_color=colors["btn_text"],
            font=ctk.CTkFont(family=font_family, size=13),
        )
        self.auto_upd_cb.pack(anchor="w", padx=12, pady=(6, 4))

        self.overwrite_var = ctk.BooleanVar(value=self.cfg.get("overwrite_on_duplicate", True))
        self.overwrite_cb = ctk.CTkCheckBox(
            self.adv_frame, text=tr(self.cfg, "overwrite_cb"), variable=self.overwrite_var, fg_color=colors["accent"], bg_color=pal["panel"],
            text_color=pal["text"], hover_color=colors["hover"], checkmark_color=colors["btn_text"],
            font=ctk.CTkFont(family=font_family, size=13),
        )
        self.overwrite_cb.pack(anchor="w", padx=12, pady=(4, 4))

        self.move_var = ctk.BooleanVar(value=self.cfg.get("move_files", False))
        self.move_cb = ctk.CTkCheckBox(
            self.adv_frame, text=tr(self.cfg, "move_cb"), variable=self.move_var, fg_color=colors["accent"], bg_color=pal["panel"],
            text_color=pal["text"], hover_color=colors["hover"], checkmark_color=colors["btn_text"],
            font=ctk.CTkFont(family=font_family, size=13),
        )
        self.move_cb.pack(anchor="w", padx=12, pady=(4, 12))

        self.save_btn = ctk.CTkButton(
            self, text=tr(self.cfg, "save"), command=self._save,
            fg_color=colors["accent"], bg_color=pal["bg"], hover_color=colors["hover"], text_color=colors["btn_text"],
            font=ctk.CTkFont(family=font_family, size=13, weight="bold"),
        )
        self.save_btn.pack(pady=14)
    def _toggle_advanced(self):
        if self.advanced_var.get():
            self.geometry("620x840")
            self.adv_frame.pack(fill="x", padx=20, pady=(6, 4), before=self.save_btn)
        else:
            self.adv_frame.pack_forget()
            self.geometry("620x670")

    def _on_appearance_change(self, choice: str):
        is_light = choice == "Light"
        theme_vals = [k for k in THEMES.keys() if not (is_light and k == "white")]
        cur = self.theme_menu.get()
        self.theme_menu.configure(values=theme_vals)
        if cur not in theme_vals:
            self.theme_menu.set("purple")
            self._preview_theme("purple")

    def _preview_theme(self, choice: str):
        c = THEMES.get(choice, THEMES["purple"])
        for menu in (self.ver_menu, self.prof_menu, self.app_mode_menu, self.theme_menu, self.lang_menu, self.splash_menu):
            menu.configure(button_color=c["accent"], button_hover_color=c["hover"])
        for btn in (self.switch_ver_btn, self.switch_prof_btn, self.save_btn):
            btn.configure(fg_color=c["accent"], hover_color=c["hover"], text_color=c["btn_text"])
        for cb in (self.advanced_cb, self.auto_upd_cb, self.overwrite_cb, self.move_cb):
            cb.configure(fg_color=c["accent"], hover_color=c["hover"], checkmark_color=c["btn_text"])

    def _create_new_version(self):
        dlg = ctk.CTkInputDialog(text=tr(self.cfg, "new_ver_prompt"), title=tr(self.cfg, "new_ver_title"))
        raw = dlg.get_input()
        if not raw:
            return
        ver = raw.strip()
        if not re.match(r"^\d+\.\d+(?:\.\d+)?$", ver):
            self.on_log(tr(self.cfg, "err_ver_invalid"))
            return
        mods_path = Path(self.mods_entry.get().strip() or self.cfg["mods_folder"])
        new_dir = mods_path.parent / f"mods_{ver}"
        if new_dir.exists():
            self.on_log(tr(self.cfg, "err_ver_exists", slot=ver))
            return
        new_dir.mkdir(parents=True, exist_ok=True)
        versions = find_version_folders(mods_path)
        self.ver_menu.configure(values=versions)
        self.ver_menu.set(ver)
        self.switch_ver_btn.configure(state="normal")
        self.on_log(tr(self.cfg, "log_created_ver", ver=ver))
    def _create_new_profile(self):
        if not self.active_ver:
            return
        mods_path = Path(self.mods_entry.get().strip() or self.cfg["mods_folder"])
        next_prof = get_next_profile_name(mods_path, self.active_ver)
        copy_current = messagebox.askyesno(
            tr(self.cfg, "new_prof_title", ver=self.active_ver),
            tr(self.cfg, "new_prof_prompt", prof=next_prof),
            parent=self,
        )
        new_dir = mods_path.parent / f"mods_{next_prof}"
        new_dir.mkdir(parents=True, exist_ok=True)
        if copy_current and mods_path.exists():
            for item in mods_path.iterdir():
                if item.is_file():
                    shutil.copy2(item, new_dir / item.name)
        profiles = find_profile_folders(mods_path, self.active_ver)
        self.prof_menu.configure(values=profiles)
        self.prof_menu.set(next_prof)
        self.switch_prof_btn.configure(state="normal")
        self.on_log(tr(self.cfg, "log_created_prof", prof=next_prof))

    def _trigger_version_switch(self):
        selected_version = self.ver_menu.get()
        self.destroy()
        self.on_switch_version(selected_version)

    def _trigger_profile_switch(self):
        selected_profile = self.prof_menu.get()
        self.destroy()
        self.on_switch_profile(selected_profile)

    def _folder_row(self, initial_value: str, pal: dict) -> ctk.CTkEntry:
        row = ctk.CTkFrame(self, fg_color=pal["bg"], bg_color=pal["bg"])
        row.pack(fill="x", padx=20)
        entry = ctk.CTkEntry(row, fg_color=pal["panel"], bg_color=pal["bg"], text_color=pal["text"], border_color=pal["border"], font=ctk.CTkFont(family=self.font_family, size=12))
        entry.insert(0, initial_value)
        entry.pack(side="left", fill="x", expand=True)

        def browse():
            chosen = filedialog.askdirectory(initialdir=initial_value or str(Path.home()))
            if chosen:
                entry.delete(0, "end")
                entry.insert(0, chosen)

        ctk.CTkButton(
            row, text=tr(self.cfg, "browse"), width=100, command=browse,
            fg_color=pal["panel"], bg_color=pal["bg"], hover_color=pal["sub_btn"], text_color=pal["text"],
            font=ctk.CTkFont(family=self.font_family, size=12),
        ).pack(side="left", padx=(8, 0))
        return entry

    def _save(self):
        self.cfg["mods_folder"] = self.mods_entry.get().strip()
        self.cfg["resourcepacks_folder"] = self.rp_entry.get().strip()
        self.cfg["shaderpacks_folder"] = self.sp_entry.get().strip()
        new_mode = "light" if self.app_mode_menu.get() == "Light" else "dark"
        self.cfg["appearance_mode"] = new_mode
        chosen_theme = self.theme_menu.get()
        if new_mode == "light" and chosen_theme == "white":
            chosen_theme = "purple"
        self.cfg["color_theme"] = chosen_theme
        self.cfg["language"] = LANG_DISPLAY_TO_CODE.get(self.lang_menu.get(), "de")
        chosen_splash = self.splash_menu.get()
        self.cfg["splash_mode"] = "random" if chosen_splash == self.splash_random_label else chosen_splash
        self.cfg["auto_check_updates"] = self.auto_upd_var.get()
        self.cfg["overwrite_on_duplicate"] = self.overwrite_var.get()
        self.cfg["move_files"] = self.move_var.get()
        cfg_module.save_config(self.cfg)
        self.on_save(self.cfg)
        self.destroy()
class ModManagerApp:
    def __init__(self, root: TkinterDnD.Tk, cfg: dict, font_family: str):
        self.root = root
        self.cfg = cfg
        self.font_family = font_family
        self.current_mode = "Mods"
        self.colors = get_theme_colors(cfg)
        self.pal = get_palette(cfg)
        self.meta_cache: dict[tuple[str, float], dict] = {}
        self.available_updates: dict[str, dict] = {}
        self.trash_stack: list[tuple[Path, Path]] = []
        self._update_check_token = 0

        root.title(cfg_module.APP_NAME)
        w = int(cfg.get("window_width", 820))
        h = int(cfg.get("window_height", 700))
        root.geometry(f"{w}x{h}")
        root.minsize(700, 560)
        root.configure(bg=self.pal["bg"])
        apply_window_chrome(root, cfg)
        apply_custom_app_icon(root)

        root.bind("<Control-f>", lambda e: self._focus_search())
        root.bind("<Control-F>", lambda e: self._focus_search())
        root.protocol("WM_DELETE_WINDOW", self._on_close)

        self._build_topbar()
        self._build_dropzone()
        self._build_file_manager()
        self._build_log()
        self._build_bottombar()
        self._update_target_label()
        self._refresh_file_list()

    def _focus_search(self):
        self.search_entry.focus_set()
        self.search_entry.select_range(0, "end")

    def _on_close(self):
        try:
            self.cfg["window_width"] = self.root.winfo_width()
            self.cfg["window_height"] = self.root.winfo_height()
            cfg_module.save_config(self.cfg)
        except Exception:
            pass
        self.root.destroy()
    def _build_topbar(self):
        self.topbar = ctk.CTkFrame(self.root, fg_color=self.pal["bg"], bg_color=self.pal["bg"])
        self.topbar.pack(fill="x", padx=20, pady=(18, 8))
        self.app_title_label = ctk.CTkLabel(
            self.topbar, text=cfg_module.APP_NAME, fg_color=self.pal["bg"], bg_color=self.pal["bg"],
            font=ctk.CTkFont(family=self.font_family, size=18, weight="bold"), text_color=self.pal["text"],
        )
        self.app_title_label.pack(side="left")

        self.mode_switch = ctk.CTkSegmentedButton(
            self.topbar, values=["Mods", "Resourcepacks", "Shaderpacks"],
            command=self._on_mode_change, fg_color=self.pal["panel"], bg_color=self.pal["bg"],
            selected_color=self.colors["accent"], selected_hover_color=self.colors["hover"],
            unselected_color=self.pal["panel"], unselected_hover_color=self.pal["sub_btn"],
            font=ctk.CTkFont(family=self.font_family, size=12, weight="bold"),
        )
        self.mode_switch.set("Mods")
        self.mode_switch.pack(side="right")
        self._update_mode_switch_text_colors()

    def _update_mode_switch_text_colors(self):
        active = self.mode_switch.get()
        for name, btn in self.mode_switch._buttons_dict.items():
            btn.configure(text_color=self.colors["btn_text"] if name == active else self.pal["text"])

    def _build_dropzone(self):
        self.drop_frame = ctk.CTkFrame(
            self.root, height=110, border_width=2, corner_radius=14,
            border_color=self.pal["border"], fg_color=self.pal["panel"], bg_color=self.pal["bg"],
        )
        self.drop_frame.pack(fill="x", padx=20, pady=(6, 10))
        self.drop_frame.pack_propagate(False)

        self.drop_label = ctk.CTkLabel(
            self.drop_frame, text=tr(self.cfg, "drop_hint"), fg_color=self.pal["panel"],
            font=ctk.CTkFont(family=self.font_family, size=15, weight="bold"), text_color=self.pal["text"],
        )
        self.drop_label.place(relx=0.5, rely=0.38, anchor="center")

        self.target_label = ctk.CTkLabel(
            self.drop_frame, text="", fg_color=self.pal["panel"], text_color=self.pal["text_dim"],
            font=ctk.CTkFont(family=self.font_family, size=12),
        )
        self.target_label.place(relx=0.5, rely=0.68, anchor="center")

        for widget in (self.drop_frame, self.drop_label, self.target_label):
            widget.drop_target_register(DND_FILES)
            widget.dnd_bind("<<Drop>>", self._on_drop)
            widget.dnd_bind("<<DropEnter>>", lambda e: self._set_drop_highlight(True))
            widget.dnd_bind("<<DropLeave>>", lambda e: self._set_drop_highlight(False))
            widget.bind("<Button-1>", lambda e: self._browse_files_to_add())
    def _build_file_manager(self):
        self.list_container = ctk.CTkFrame(self.root, fg_color=self.pal["panel"], bg_color=self.pal["bg"], corner_radius=14)
        self.list_container.pack(fill="both", expand=True, padx=20, pady=(0, 10))

        self.list_header = ctk.CTkFrame(self.list_container, fg_color=self.pal["panel"], bg_color=self.pal["panel"])
        self.list_header.pack(fill="x", padx=14, pady=(10, 6))
        self.list_title = ctk.CTkLabel(self.list_header, text="", fg_color=self.pal["panel"], font=ctk.CTkFont(family=self.font_family, size=13, weight="bold"), text_color=self.pal["text"])
        self.list_title.pack(side="left")

        self.search_var = ctk.StringVar()
        self.search_var.trace_add("write", lambda *_: self._render_current_list())
        self.search_entry = ctk.CTkEntry(
            self.list_header, placeholder_text=tr(self.cfg, "search_placeholder"), textvariable=self.search_var,
            width=145, height=28, fg_color=self.pal["card"], bg_color=self.pal["panel"], text_color=self.pal["text"], border_color=self.pal["border"],
            font=ctk.CTkFont(family=self.font_family, size=12),
        )
        self.search_entry.pack(side="right")

        self.filter_menu = ctk.CTkOptionMenu(
            self.list_header, values=self._get_filter_options(), width=105, height=28,
            fg_color=self.pal["card"], bg_color=self.pal["panel"], text_color=self.pal["text"],
            button_color=self.colors["accent"], button_hover_color=self.colors["hover"],
            command=lambda _: self._render_current_list(), font=ctk.CTkFont(family=self.font_family, size=11),
        )
        self.filter_menu.set(self._get_filter_options()[0])
        self.filter_menu.pack(side="right", padx=(0, 6))

        self.copy_list_btn = ctk.CTkButton(
            self.list_header, text=tr(self.cfg, "copy_list"), width=64, height=28, fg_color=self.pal["card"], bg_color=self.pal["panel"],
            hover_color=self.pal["sub_btn"], text_color=self.pal["text"], font=ctk.CTkFont(family=self.font_family, size=11),
            command=self._copy_active_list,
        )
        self.copy_list_btn.pack(side="right", padx=(0, 6))

        self.all_off_btn = ctk.CTkButton(
            self.list_header, text=tr(self.cfg, "all_off"), width=64, height=28, fg_color=self.pal["card"], bg_color=self.pal["panel"],
            hover_color=self.pal["sub_btn"], text_color=self.pal["text"], font=ctk.CTkFont(family=self.font_family, size=11),
            command=lambda: self._set_all_files_state(False),
        )
        self.all_off_btn.pack(side="right", padx=(0, 6))

        self.all_on_btn = ctk.CTkButton(
            self.list_header, text=tr(self.cfg, "all_on"), width=60, height=28, fg_color=self.pal["card"], bg_color=self.pal["panel"],
            hover_color=self.pal["sub_btn"], text_color=self.pal["text"], font=ctk.CTkFont(family=self.font_family, size=11),
            command=lambda: self._set_all_files_state(True),
        )
        self.all_on_btn.pack(side="right", padx=(0, 6))

        self.update_all_btn = ctk.CTkButton(
            self.list_header, text="", width=95, height=28, fg_color="#10b981", bg_color=self.pal["panel"],
            hover_color="#059669", text_color="#ffffff", font=ctk.CTkFont(family=self.font_family, size=11, weight="bold"),
            command=self._update_all_mods,
        )

        self.file_scroll = ctk.CTkScrollableFrame(self.list_container, fg_color=self.pal["panel"], bg_color=self.pal["panel"], scrollbar_button_color=self.pal["scroll"])
        self.file_scroll.pack(fill="both", expand=True, padx=8, pady=(0, 8))
        self.file_scroll._parent_canvas.configure(bg=self.pal["panel"])
    def _get_filter_options(self) -> list[str]:
        return [tr(self.cfg, "filter_all"), tr(self.cfg, "filter_on"), tr(self.cfg, "filter_off"), tr(self.cfg, "filter_newest")]

    def _build_log(self):
        self.log_box = ctk.CTkTextbox(self.root, height=80, state="disabled", fg_color=self.pal["panel"], bg_color=self.pal["bg"], text_color=self.pal["log_text"], font=ctk.CTkFont(family=self.font_family, size=12))
        self.log_box.pack(fill="x", padx=20, pady=(0, 10))

    def _build_bottombar(self):
        self.bottombar = ctk.CTkFrame(self.root, fg_color=self.pal["bg"], bg_color=self.pal["bg"])
        self.bottombar.pack(fill="x", padx=20, pady=(0, 18))
        self.open_folder_btn = ctk.CTkButton(self.bottombar, text=tr(self.cfg, "open_folder"), command=self._open_current_folder, width=115, fg_color=self.pal["panel"], bg_color=self.pal["bg"], hover_color=self.pal["sub_btn"], text_color=self.pal["text"], font=ctk.CTkFont(family=self.font_family, size=12))
        self.open_folder_btn.pack(side="left")
        self.refresh_btn = ctk.CTkButton(self.bottombar, text=tr(self.cfg, "refresh"), command=self._refresh_file_list, width=105, fg_color=self.pal["panel"], bg_color=self.pal["bg"], hover_color=self.pal["sub_btn"], text_color=self.pal["text"], font=ctk.CTkFont(family=self.font_family, size=12))
        self.refresh_btn.pack(side="left", padx=(8, 0))
        self.modrinth_btn = ctk.CTkButton(self.bottombar, text="🌐 Modrinth", command=self._open_modrinth, width=110, fg_color=self.pal["panel"], bg_color=self.pal["bg"], hover_color=self.pal["sub_btn"], text_color=self.pal["text"], border_width=1, border_color=self.pal["border"], font=ctk.CTkFont(family=self.font_family, size=12, weight="bold"))
        self.modrinth_btn.pack(side="left", padx=(8, 0))
        self.undo_btn = ctk.CTkButton(
            self.bottombar, text=tr(self.cfg, "undo_btn"), command=self._undo_last_delete, width=105,
            fg_color=self.pal["panel"], bg_color=self.pal["bg"], hover_color=self.pal["sub_btn"], text_color=self.pal["text"],
            font=ctk.CTkFont(family=self.font_family, size=12), state="disabled",
        )
        self.undo_btn.pack(side="left", padx=(8, 0))
        self.settings_btn = ctk.CTkButton(
            self.bottombar, text=tr(self.cfg, "settings"), command=self._open_settings, width=135,
            fg_color=self.colors["accent"], bg_color=self.pal["bg"], hover_color=self.colors["hover"], text_color=self.colors["btn_text"],
            font=ctk.CTkFont(family=self.font_family, size=12, weight="bold"),
        )
        self.settings_btn.pack(side="right")

    def _get_cached_metadata(self, file_path: Path) -> dict:
        try:
            key = (str(file_path), file_path.stat().st_mtime)
        except OSError:
            key = (str(file_path), 0.0)
        if key not in self.meta_cache:
            if self.current_mode == "Mods":
                self.meta_cache[key] = read_mod_metadata(file_path)
            elif self.current_mode == "Resourcepacks":
                self.meta_cache[key] = read_pack_metadata(file_path)
            else:
                clean = file_path.name[:-9] if file_path.name.lower().endswith(".disabled") else file_path.name
                self.meta_cache[key] = {"id": "", "name": clean, "version": "", "description": "", "icon": None, "depends": [], "provides": [], "loaders": ["iris"]}
        return self.meta_cache[key]

    def _start_modrinth_update_check(self, entries: list[tuple[Path, bool, dict, str]], mc_ver: str | None):
        self._update_check_token += 1
        token = self._update_check_token
        self.available_updates.clear()
        self.update_all_btn.pack_forget()
        if self.current_mode != "Mods" or not mc_ver:
            return
        targets = [(p, meta) for p, is_en, meta, _ in entries if is_en and p.suffix.lower() == ".jar"]
        if not targets:
            return

        def worker():
            hash_to_file: dict[str, Path] = {}
            detected_loaders: set[str] = set()
            for p, meta in targets:
                sha1 = compute_file_sha1(p)
                if sha1:
                    hash_to_file[sha1] = p
                for ld in meta.get("loaders", []):
                    detected_loaders.add(ld)
            loaders = sorted(detected_loaders) if detected_loaders else ["fabric"]
            raw_updates = query_modrinth_updates(list(hash_to_file.keys()), mc_ver, loaders)
            matched: dict[str, dict] = {}
            for old_sha1, ver_data in raw_updates.items():
                src_path = hash_to_file.get(old_sha1)
                files_list = ver_data.get("files") or []
                primary = next((f for f in files_list if f.get("primary")), files_list[0] if files_list else None)
                if src_path and primary and primary.get("url") and primary.get("filename"):
                    matched[str(src_path)] = {
                        "version_number": ver_data.get("version_number", ""),
                        "url": primary["url"],
                        "filename": primary["filename"],
                    }
            self.root.after(0, lambda: self._on_updates_found(token, matched))

        threading.Thread(target=worker, daemon=True).start()

    def _on_updates_found(self, token: int, matched: dict[str, dict]):
        if token != self._update_check_token:
            return
        self.available_updates = matched
        if matched:
            self.update_all_btn.configure(text=tr(self.cfg, "update_all_btn", count=len(matched)))
            self.update_all_btn.pack(side="right", padx=(0, 6))
        self._render_current_list()
    def _refresh_file_list(self):
        folder = self._current_target_folder()
        folder.mkdir(parents=True, exist_ok=True)
        allowed = ACCEPTED_EXTENSIONS[self.current_mode]

        all_entries = []
        for entry in sorted(folder.iterdir(), key=lambda p: p.name.lower()):
            if not entry.is_file():
                continue
            name_lower = entry.name.lower()
            is_disabled = name_lower.endswith(".disabled")
            base_suffix = Path(entry.stem).suffix.lower() if is_disabled else entry.suffix.lower()
            if base_suffix not in allowed:
                continue
            meta = self._get_cached_metadata(entry)
            all_entries.append((entry, not is_disabled, meta, name_lower))

        self._cached_entries = all_entries
        detected = detect_active_mc_version(folder, self.cfg) if self.current_mode == "Mods" else None
        self._start_modrinth_update_check(all_entries, detected)
        self._render_current_list()

    def _render_current_list(self):
        for widget in self.file_scroll.winfo_children():
            widget.destroy()
        folder = self._current_target_folder()
        all_entries = getattr(self, "_cached_entries", [])
        query = self.search_var.get().strip().lower()
        selected_filter = self.filter_menu.get()

        active_ids: set[str] = set()
        id_counts: Counter = Counter()
        for _, is_en, meta, _ in all_entries:
            if self.current_mode == "Mods" and meta.get("id"):
                id_counts[meta["id"]] += 1
                if is_en:
                    active_ids.add(meta["id"])
                    for p in meta.get("provides", []):
                        active_ids.add(p)

        items = []
        for entry, is_enabled, meta, name_lower in all_entries:
            if selected_filter == tr(self.cfg, "filter_on") and not is_enabled:
                continue
            if selected_filter == tr(self.cfg, "filter_off") and is_enabled:
                continue
            missing = [d for d in meta.get("depends", []) if d not in active_ids] if (is_enabled and self.current_mode == "Mods") else []
            is_dup = (self.current_mode == "Mods" and bool(meta.get("id")) and id_counts[meta["id"]] > 1)
            searchable = f"{name_lower} {meta['name'].lower()} {meta['description'].lower()}"
            if not query or query in searchable:
                items.append((entry, is_enabled, meta, missing, is_dup))

        if selected_filter == tr(self.cfg, "filter_newest"):
            items.sort(key=lambda x: x[0].stat().st_mtime if x[0].exists() else 0.0, reverse=True)

        ver_tag = ""
        if self.current_mode == "Mods":
            detected = detect_active_mc_version(folder, self.cfg)
            active_prof = self.cfg.get("active_profile", "")
            if active_prof and detected and active_prof.startswith(f"{detected}_"):
                ver_tag = f" — MC {active_prof}"
            elif detected:
                ver_tag = f" — MC {detected}"

        self.list_title.configure(text=f"{tr(self.cfg, 'installed')} {self.current_mode} ({len(items)}){ver_tag}")
        if not items:
            ctk.CTkLabel(self.file_scroll, text=tr(self.cfg, "no_files"), fg_color=self.pal["panel"], text_color=self.pal["text_dim"], font=ctk.CTkFont(family=self.font_family, size=12)).pack(pady=24)
            return
        for file_path, is_enabled, meta, missing, is_dup in items:
            self._create_file_row(file_path, is_enabled, meta, missing, is_dup)

    def _create_file_row(self, file_path: Path, is_enabled: bool, meta: dict, missing: list[str], is_dup: bool):
        upd_info = self.available_updates.get(str(file_path))
        has_warning = bool(missing) or is_dup
        border_col = "#10b981" if upd_info else ("#f59e0b" if has_warning else self.pal["card"])
        row = ctk.CTkFrame(
            self.file_scroll, fg_color=self.pal["card"], bg_color=self.pal["panel"], corner_radius=10,
            border_width=1 if (has_warning or upd_info) else 0, border_color=border_col,
        )
        row.pack(fill="x", pady=4, padx=4)

        if meta.get("icon"):
            ctk.CTkLabel(row, image=meta["icon"], text="", fg_color=self.pal["card"]).pack(side="left", padx=(10, 8), pady=8)
        else:
            badge = "📦" if self.current_mode == "Mods" else "🎨"
            ctk.CTkLabel(row, text=badge, width=34, height=34, fg_color=self.pal["panel"], bg_color=self.pal["card"], text_color=self.pal["text"], corner_radius=8, font=ctk.CTkFont(family=self.font_family, size=16)).pack(side="left", padx=(10, 8), pady=8)

        info_box = ctk.CTkFrame(row, fg_color=self.pal["card"], bg_color=self.pal["card"])
        info_box.pack(side="left", fill="x", expand=True, pady=6)

        title_text = meta["name"] + (f"  ({meta['version']})" if meta.get("version") else "")
        ctk.CTkLabel(info_box, text=title_text, anchor="w", fg_color=self.pal["card"], text_color=self.pal["text"] if is_enabled else self.pal["text_dim"], font=ctk.CTkFont(family=self.font_family, size=13, weight="bold")).pack(fill="x")

        if missing:
            sub_text = f"{tr(self.cfg, 'missing_dep')}: {', '.join(missing)}"
            sub_color = "#d97706" if self.cfg.get("appearance_mode") == "light" else "#fbbf24"
        elif is_dup:
            sub_text = tr(self.cfg, "dup_warning")
            sub_color = "#d97706" if self.cfg.get("appearance_mode") == "light" else "#fbbf24"
        elif upd_info:
            sub_text = tr(self.cfg, "update_badge", ver=upd_info["version_number"])
            sub_color = "#059669" if self.cfg.get("appearance_mode") == "light" else "#34d399"
        else:
            sub_text = meta["description"] if meta.get("description") else file_path.name
            if len(sub_text) > 74:
                sub_text = sub_text[:71] + "..."
            sub_color = self.pal["text_dim"]

        ctk.CTkLabel(info_box, text=sub_text, anchor="w", fg_color=self.pal["card"], text_color=sub_color, font=ctk.CTkFont(family=self.font_family, size=11)).pack(fill="x")

        ctk.CTkButton(row, text="🗑", width=32, height=28, fg_color=self.pal["card"], bg_color=self.pal["card"], hover_color="#3b1822", text_color="#e11d48", command=lambda p=file_path: self._delete_file(p)).pack(side="right", padx=(4, 10))

        switch_var = ctk.BooleanVar(value=is_enabled)
        ctk.CTkSwitch(
            row, text=tr(self.cfg, "switch_on") if is_enabled else tr(self.cfg, "switch_off"),
            width=68, variable=switch_var, fg_color=self.pal["sub_btn"], bg_color=self.pal["card"], text_color=self.pal["text"],
            progress_color=self.colors["accent"], button_color=self.colors["switch_knob"], button_hover_color=self.colors["switch_knob"],
            font=ctk.CTkFont(family=self.font_family, size=11), command=lambda p=file_path: self._toggle_file(p),
        ).pack(side="right", padx=6)

        if upd_info:
            ctk.CTkButton(
                row, text=tr(self.cfg, "update_btn"), width=74, height=26, fg_color="#10b981", bg_color=self.pal["card"],
                hover_color="#059669", text_color="#ffffff", font=ctk.CTkFont(family=self.font_family, size=11, weight="bold"),
                command=lambda p=file_path, u=upd_info: self._update_single_mod(p, u),
            ).pack(side="right", padx=4)
    def _move_to_trash(self, file_path: Path) -> Path | None:
        trash_dir = file_path.parent / ".trash"
        trash_dir.mkdir(parents=True, exist_ok=True)
        stamped = trash_dir / f"{uuid.uuid4().hex[:6]}_{file_path.name}"
        try:
            shutil.move(str(file_path), str(stamped))
            self.trash_stack.append((stamped, file_path))
            self.undo_btn.configure(state="normal")
            return stamped
        except OSError:
            return None

    def _undo_last_delete(self):
        while self.trash_stack:
            trashed, original = self.trash_stack.pop()
            if trashed.exists():
                try:
                    original.parent.mkdir(parents=True, exist_ok=True)
                    shutil.move(str(trashed), str(original))
                    self._log(tr(self.cfg, "log_restored", name=original.name))
                    break
                except OSError as e:
                    self._log(tr(self.cfg, "err_generic", err=e))
                    break
        if not self.trash_stack:
            self.undo_btn.configure(state="disabled")
        self._refresh_file_list()

    def _find_dependents_of(self, target_path: Path) -> list[str]:
        if self.current_mode != "Mods":
            return []
        target_meta = self._get_cached_metadata(target_path)
        target_ids = {target_meta.get("id", "")} | set(target_meta.get("provides", []))
        target_ids.discard("")
        if not target_ids:
            return []
        dependents = []
        for p, is_en, meta, _ in getattr(self, "_cached_entries", []):
            if is_en and p != target_path:
                if any(dep in target_ids for dep in meta.get("depends", [])):
                    dependents.append(meta["name"])
        return dependents

    def _update_single_mod(self, file_path: Path, upd_info: dict):
        self._run_mod_updates([(file_path, upd_info)])

    def _update_all_mods(self):
        pairs = [(Path(p_str), u) for p_str, u in list(self.available_updates.items()) if Path(p_str).exists()]
        if pairs:
            self._run_mod_updates(pairs)

    def _run_mod_updates(self, pairs: list[tuple[Path, dict]]):
        self.update_all_btn.configure(state="disabled")

        def worker():
            ok_count = 0
            for old_path, upd in pairs:
                dest_path = old_path.parent / upd["filename"]
                tmp_download = old_path.parent / f".dl_{uuid.uuid4().hex[:6]}_{upd['filename']}"
                if download_file(upd["url"], tmp_download):
                    self.root.after(0, lambda p=old_path: self._move_to_trash(p))
                    try:
                        shutil.move(str(tmp_download), str(dest_path))
                        ok_count += 1
                    except OSError:
                        tmp_download.unlink(missing_ok=True)
                else:
                    tmp_download.unlink(missing_ok=True)
            self.root.after(0, lambda: self._finish_mod_updates(ok_count))

        threading.Thread(target=worker, daemon=True).start()

    def _finish_mod_updates(self, count: int):
        self.update_all_btn.configure(state="normal")
        self._log(tr(self.cfg, "log_updated_mods", count=count))
        self._refresh_file_list()
    def _copy_active_list(self):
        folder = self._current_target_folder()
        if not folder.exists():
            return
        allowed = ACCEPTED_EXTENSIONS[self.current_mode]
        lines = []
        for entry in sorted(folder.iterdir(), key=lambda p: p.name.lower()):
            if not entry.is_file() or entry.name.lower().endswith(".disabled"):
                continue
            if entry.suffix.lower() not in allowed:
                continue
            if self.current_mode == "Mods":
                meta = self._get_cached_metadata(entry)
                ver = f" ({meta['version']})" if meta.get("version") else ""
                lines.append(f"- {meta['name']}{ver}")
            else:
                lines.append(f"- {entry.name}")
        if not lines:
            self._log(tr(self.cfg, "log_copied_empty", mode=self.current_mode))
            return
        self.root.clipboard_clear()
        self.root.clipboard_append("\n".join(lines))
        self._log(tr(self.cfg, "log_copied_list", count=len(lines), mode=self.current_mode))

    def _set_all_files_state(self, enable: bool):
        folder = self._current_target_folder()
        if not folder.exists():
            return
        allowed = ACCEPTED_EXTENSIONS[self.current_mode]
        changed = 0
        for entry in list(folder.iterdir()):
            if not entry.is_file():
                continue
            name_lower = entry.name.lower()
            is_disabled = name_lower.endswith(".disabled")
            base_suffix = Path(entry.stem).suffix.lower() if is_disabled else entry.suffix.lower()
            if base_suffix not in allowed:
                continue
            try:
                if enable and is_disabled:
                    entry.rename(entry.with_name(entry.name[:-9]))
                    changed += 1
                elif not enable and not is_disabled:
                    entry.rename(entry.with_name(entry.name + ".disabled"))
                    changed += 1
            except OSError:
                pass
        state_word = tr(self.cfg, "state_on" if enable else "state_off")
        self._log(tr(self.cfg, "log_master", count=changed, mode=self.current_mode, state=state_word))
        self._refresh_file_list()

    def _toggle_file(self, file_path: Path):
        is_disabled = file_path.name.lower().endswith(".disabled")
        if not is_disabled:
            deps = self._find_dependents_of(file_path)
            if deps:
                if not messagebox.askyesno(tr(self.cfg, "dep_warn_title"), tr(self.cfg, "dep_warn_msg", name=file_path.name, deps=", ".join(deps))):
                    self._render_current_list()
                    return
        try:
            if is_disabled:
                new_path = file_path.with_name(file_path.name[:-9])
                file_path.rename(new_path)
                self._log(tr(self.cfg, "log_activated", name=new_path.name))
            else:
                new_path = file_path.with_name(file_path.name + ".disabled")
                file_path.rename(new_path)
                self._log(tr(self.cfg, "log_deactivated", name=file_path.name))
        except OSError as e:
            self._log(tr(self.cfg, "err_generic", err=e))
        self._refresh_file_list()

    def _delete_file(self, file_path: Path):
        if not file_path.name.lower().endswith(".disabled"):
            deps = self._find_dependents_of(file_path)
            if deps:
                if not messagebox.askyesno(tr(self.cfg, "dep_warn_title"), tr(self.cfg, "dep_warn_msg", name=file_path.name, deps=", ".join(deps))):
                    return
        if self._move_to_trash(file_path):
            self._log(tr(self.cfg, "log_trashed", name=file_path.name))
        else:
            self._log(tr(self.cfg, "err_generic", err=file_path.name))
        self._refresh_file_list()
    def _switch_mod_version(self, target_version: str):
        if is_minecraft_running():
            self._log(tr(self.cfg, "err_mc_running"))
            return
        mods_path = Path(self.cfg["mods_folder"])
        parent = mods_path.parent
        new_main_src = parent / f"mods_{target_version}"

        if not new_main_src.exists():
            self._log(tr(self.cfg, "err_ver_missing", ver=target_version))
            return

        backup_dest = None
        if mods_path.exists():
            if any(p for p in mods_path.iterdir() if p.name != ".trash"):
                current_ver = detect_active_mc_version(mods_path, self.cfg)
                if not current_ver:
                    self._log(tr(self.cfg, "err_no_ver"))
                    return
                active_prof = self.cfg.get("active_profile", "")
                backup_slot = active_prof if (active_prof and active_prof.startswith(f"{current_ver}_")) else current_ver
                backup_dest = parent / f"mods_{backup_slot}"
                if backup_dest.exists():
                    self._log(tr(self.cfg, "err_ver_exists", slot=backup_slot))
                    return
                try:
                    mods_path.rename(backup_dest)
                    self._log(tr(self.cfg, "log_ver_backup", slot=backup_slot))
                except OSError as e:
                    self._log(tr(self.cfg, "err_generic", err=e))
                    return
            else:
                try:
                    shutil.rmtree(mods_path)
                except OSError as e:
                    self._log(tr(self.cfg, "err_generic", err=e))
                    return

        try:
            new_main_src.rename(mods_path)
        except OSError as e:
            if backup_dest and backup_dest.exists() and not mods_path.exists():
                try:
                    backup_dest.rename(mods_path)
                except OSError:
                    pass
            self._log(tr(self.cfg, "err_rollback", err=e))
            return

        self.cfg["active_version"] = target_version
        self.cfg["active_profile"] = ""
        cfg_module.save_config(self.cfg)
        self._log(tr(self.cfg, "log_ver_ok", ver=target_version))
        self.mode_switch.set("Mods")
        self._on_mode_change("Mods")

    def _switch_mod_profile(self, target_profile: str):
        if is_minecraft_running():
            self._log(tr(self.cfg, "err_mc_running"))
            return
        mods_path = Path(self.cfg["mods_folder"])
        parent = mods_path.parent
        target_src = parent / f"mods_{target_profile}"

        if not target_src.exists():
            self._log(tr(self.cfg, "err_prof_missing", prof=target_profile))
            return

        temp_swap = parent / f"_mods_swap_{uuid.uuid4().hex[:8]}"
        had_active_mods = False
        if mods_path.exists():
            try:
                mods_path.rename(temp_swap)
                had_active_mods = True
            except OSError as e:
                self._log(tr(self.cfg, "err_generic", err=e))
                return

        try:
            target_src.rename(mods_path)
        except OSError as e:
            if had_active_mods and temp_swap.exists() and not mods_path.exists():
                try:
                    temp_swap.rename(mods_path)
                except OSError:
                    pass
            self._log(tr(self.cfg, "err_rollback", err=e))
            return

        if had_active_mods and temp_swap.exists():
            try:
                temp_swap.rename(target_src)
            except OSError as e:
                try:
                    mods_path.rename(target_src)
                    temp_swap.rename(mods_path)
                except OSError:
                    pass
                self._log(tr(self.cfg, "err_rollback", err=e))
                return

        self.cfg["active_version"] = target_profile.split("_", 1)[0]
        self.cfg["active_profile"] = target_profile
        cfg_module.save_config(self.cfg)
        self._log(tr(self.cfg, "log_prof_ok", prof=target_profile))
        self.mode_switch.set("Mods")
        self._on_mode_change("Mods")

    def _current_target_folder(self) -> Path:
        return Path(self.cfg[CONFIG_KEYS[self.current_mode]])

    def _update_target_label(self):
        self.target_label.configure(text=f"{tr(self.cfg, 'target_prefix')}: {self._current_target_folder()}")

    def _on_mode_change(self, value: str):
        self.current_mode = value
        self._update_mode_switch_text_colors()
        self._update_target_label()
        self._refresh_file_list()

    def _set_drop_highlight(self, active: bool):
        self.drop_frame.configure(border_color=self.colors["accent"] if active else self.pal["border"])

    def _open_current_folder(self):
        open_folder_in_explorer(self._current_target_folder())

    def _open_modrinth(self):
        slug_map = {"Mods": "mods", "Resourcepacks": "resourcepacks", "Shaderpacks": "shaders"}
        section = slug_map.get(self.current_mode, "mods")
        slash = chr(47)
        webbrowser.open(f"https:{slash}{slash}modrinth.com{slash}{section}")
        self._log(tr(self.cfg, "log_modrinth", mode=self.current_mode))

    def _open_settings(self):
        SettingsDialog(
            self.root, self.cfg, self.font_family,
            on_save=self._apply_settings,
            on_switch_version=self._switch_mod_version,
            on_switch_profile=self._switch_mod_profile,
            on_log=self._log,
        )

    def _apply_settings(self, new_cfg: dict):
        self.cfg = new_cfg
        self.colors = get_theme_colors(new_cfg)
        self.pal = get_palette(new_cfg)
        self.root.configure(bg=self.pal["bg"])
        apply_window_chrome(self.root, new_cfg)

        self.topbar.configure(fg_color=self.pal["bg"], bg_color=self.pal["bg"])
        self.app_title_label.configure(fg_color=self.pal["bg"], bg_color=self.pal["bg"], text_color=self.pal["text"])
        self.mode_switch.configure(fg_color=self.pal["panel"], bg_color=self.pal["bg"], unselected_color=self.pal["panel"], unselected_hover_color=self.pal["sub_btn"], selected_color=self.colors["accent"], selected_hover_color=self.colors["hover"])
        self._update_mode_switch_text_colors()

        self.drop_frame.configure(fg_color=self.pal["panel"], bg_color=self.pal["bg"], border_color=self.pal["border"])
        self.drop_label.configure(text=tr(new_cfg, "drop_hint"), fg_color=self.pal["panel"], text_color=self.pal["text"])
        self.target_label.configure(fg_color=self.pal["panel"], text_color=self.pal["text_dim"])

        self.list_container.configure(fg_color=self.pal["panel"], bg_color=self.pal["bg"])
        self.list_header.configure(fg_color=self.pal["panel"], bg_color=self.pal["panel"])
        self.list_title.configure(fg_color=self.pal["panel"], text_color=self.pal["text"])
        self.search_entry.configure(placeholder_text=tr(new_cfg, "search_placeholder"), fg_color=self.pal["card"], bg_color=self.pal["panel"], text_color=self.pal["text"], border_color=self.pal["border"])
        opts = self._get_filter_options()
        self.filter_menu.configure(values=opts, fg_color=self.pal["card"], bg_color=self.pal["panel"], text_color=self.pal["text"], button_color=self.colors["accent"], button_hover_color=self.colors["hover"])
        self.filter_menu.set(opts[0])
        self.copy_list_btn.configure(text=tr(new_cfg, "copy_list"), fg_color=self.pal["card"], bg_color=self.pal["panel"], hover_color=self.pal["sub_btn"], text_color=self.pal["text"])
        self.all_off_btn.configure(text=tr(new_cfg, "all_off"), fg_color=self.pal["card"], bg_color=self.pal["panel"], hover_color=self.pal["sub_btn"], text_color=self.pal["text"])
        self.all_on_btn.configure(text=tr(new_cfg, "all_on"), fg_color=self.pal["card"], bg_color=self.pal["panel"], hover_color=self.pal["sub_btn"], text_color=self.pal["text"])
        self.file_scroll.configure(fg_color=self.pal["panel"], bg_color=self.pal["panel"], scrollbar_button_color=self.pal["scroll"])
        self.file_scroll._parent_canvas.configure(bg=self.pal["panel"])

        self.log_box.configure(fg_color=self.pal["panel"], bg_color=self.pal["bg"], text_color=self.pal["log_text"])
        self.bottombar.configure(fg_color=self.pal["bg"], bg_color=self.pal["bg"])
        for btn, key in ((self.open_folder_btn, "open_folder"), (self.refresh_btn, "refresh"), (self.undo_btn, "undo_btn")):
            btn.configure(text=tr(new_cfg, key), fg_color=self.pal["panel"], bg_color=self.pal["bg"], hover_color=self.pal["sub_btn"], text_color=self.pal["text"])
        self.modrinth_btn.configure(fg_color=self.pal["panel"], bg_color=self.pal["bg"], hover_color=self.pal["sub_btn"], text_color=self.pal["text"], border_color=self.pal["border"])
        self.settings_btn.configure(text=tr(new_cfg, "settings"), fg_color=self.colors["accent"], bg_color=self.pal["bg"], hover_color=self.colors["hover"], text_color=self.colors["btn_text"])

        self._update_target_label()
        self._refresh_file_list()
        self._log(tr(new_cfg, "log_saved"))

    def _log(self, message: str):
        timestamp = datetime.now().strftime("%H:%M:%S")
        self.log_box.configure(state="normal")
        self.log_box.insert("end", f"[{timestamp}] {message}\n")
        self.log_box.see("end")
        self.log_box.configure(state="disabled")

    def _browse_files_to_add(self):
        ext_list = " ".join(f"*{ext}" for ext in ACCEPTED_EXTENSIONS[self.current_mode])
        chosen = filedialog.askopenfilenames(
            title=tr(self.cfg, "select_title", mode=self.current_mode),
            filetypes=[(self.current_mode, ext_list), (tr(self.cfg, "all_files"), "*.*")],
        )
        if chosen:
            self._import_files([Path(p) for p in chosen])

    def _on_drop(self, event):
        self._set_drop_highlight(False)
        self._import_files([Path(p) for p in parse_dropped_paths(event.data, self.root)])

    def _import_files(self, paths: list[Path]):
        move_mode = self.cfg.get("move_files", False)
        for src in paths:
            if not src.is_file():
                self._log(tr(self.cfg, "log_skip_dir", name=src.name))
                continue
            suffix = src.suffix.lower()
            if suffix == ".jar" and self.current_mode != "Mods":
                self.mode_switch.set("Mods")
                self._on_mode_change("Mods")
            if suffix not in ACCEPTED_EXTENSIONS[self.current_mode]:
                self._log(tr(self.cfg, "log_skip_ext", name=src.name, mode=self.current_mode))
                continue

            target_folder = self._current_target_folder()
            target_folder.mkdir(parents=True, exist_ok=True)
            dest = target_folder / src.name
            existed = dest.exists()
            if existed and not self.cfg.get("overwrite_on_duplicate", True):
                self._log(tr(self.cfg, "log_skip_dup", name=src.name))
                continue

            try:
                if move_mode:
                    shutil.move(str(src), str(dest))
                    key = "log_moved_upd" if existed else "log_moved"
                else:
                    shutil.copy2(src, dest)
                    key = "log_updated" if existed else "log_added"
                self._log(tr(self.cfg, key, name=src.name))
            except OSError as e:
                self._log(tr(self.cfg, "err_generic", err=e))
        self._refresh_file_list()

def main():
    root = TkinterDnD.Tk()
    apply_custom_app_icon(root)
    root.withdraw()
    font_family = get_steam_font_family(root)
    show_splash(root, font_family, on_done=lambda: ModManagerApp(root, CFG, font_family))
    root.mainloop()

if __name__ == "__main__":
    main()

