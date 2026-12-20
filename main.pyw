"""
main.pyw
--------
MC Mod & Pack Manager v6.0 (Deutsch & Englisch + Live-Umschaltung)
"""

import ctypes
import io
import json
import random
import re
import shutil
import subprocess
import sys
import urllib.parse
import webbrowser
import zipfile
from collections import Counter
from datetime import datetime
from pathlib import Path
from tkinter import filedialog, font as tkfont

import customtkinter as ctk
from PIL import Image
from tkinterdnd2 import DND_FILES, TkinterDnD

import config as cfg_module

CFG = cfg_module.load_config()

TEXTS = {
    "de": {
        "drop_hint": "📦  Dateien hierher ziehen oder klicken zum Auswählen",
        "target_prefix": "Ziel",
        "search_placeholder": "🔍 Suchen...",
        "all_off": "Alle Aus",
        "all_on": "Alle An",
        "installed": "Installierte",
        "no_files": "Keine passenden Dateien in diesem Ordner gefunden.",
        "switch_on": "An",
        "switch_off": "Aus",
        "missing_dep": "⚠ Fehlt oder deaktiviert",
        "open_folder": "Ordner öffnen",
        "refresh": "↻ Aktualisieren",
        "settings": "⚙ Einstellungen",
        "settings_title": "Einstellungen",
        "mods_main": "Mods-Ordner (Main)",
        "ver_switch_title": "Mod-Version wechseln  (Aktives Main-Profil: {ver})",
        "unknown": "Unbekannt",
        "no_ver_folders": "Keine mods_<version> gefunden",
        "set_main": "Als Main setzen",
        "ver_hint": "Erkennt automatisch Ordner nach dem Schema: mods_(version)  —  Beispiel: mods_1.21.11",
        "rp_folder": "Resourcepacks-Ordner",
        "sp_folder": "Shaderpacks-Ordner",
        "theme_label": "Farbthema",
        "lang_label": "Sprache",
        "overwrite_cb": "Bei gleichem Dateinamen automatisch ersetzen (Update)",
        "move_cb": "Dateien verschieben statt kopieren (aus Downloads entfernen)",
        "browse": "Durchsuchen",
        "save": "Speichern",
        "select_title": "{mode} auswählen",
        "all_files": "Alle Dateien",
        "log_saved": "Einstellungen gespeichert.",
        "log_modrinth": "Modrinth im Standardbrowser geöffnet ({mode}).",
        "log_activated": "Aktiviert: {name}",
        "log_deactivated": "Deaktiviert: {name}",
        "log_deleted": "Gelöscht: {name}",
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
        "err_ver_missing": "FEHLER: Ordner 'mods_{ver}' existiert nicht.",
        "err_no_ver": "FEHLER: Im aktuellen 'mods'-Ordner konnte keine Versionszahl erkannt werden — Wechsel abgebrochen!",
        "err_ver_exists": "FEHLER: Zielordner 'mods_{ver}' existiert bereits — bitte zuerst aufräumen!",
        "log_ver_backup": "Aktuelles Main gesichert als: mods_{ver}",
        "log_ver_ok": "Erfolg: 'mods_{ver}' ist jetzt dein neuer Main-Ordner!",
    },
    "en": {
        "drop_hint": "📦  Drag & drop files here or click to browse",
        "target_prefix": "Target",
        "search_placeholder": "🔍 Search...",
        "all_off": "All Off",
        "all_on": "All On",
        "installed": "Installed",
        "no_files": "No matching files found in this folder.",
        "switch_on": "On",
        "switch_off": "Off",
        "missing_dep": "⚠ Missing or disabled",
        "open_folder": "Open Folder",
        "refresh": "↻ Refresh",
        "settings": "⚙ Settings",
        "settings_title": "Settings",
        "mods_main": "Mods Folder (Main)",
        "ver_switch_title": "Switch Mod Version  (Active Main Profile: {ver})",
        "unknown": "Unknown",
        "no_ver_folders": "No mods_<version> found",
        "set_main": "Set as Main",
        "ver_hint": "Automatically detects folders matching: mods_(version)  —  Example: mods_1.21.11",
        "rp_folder": "Resourcepacks Folder",
        "sp_folder": "Shaderpacks Folder",
        "theme_label": "Color Theme",
        "lang_label": "Language",
        "overwrite_cb": "Automatically overwrite on duplicate filename (Update)",
        "move_cb": "Move files instead of copying (remove from Downloads)",
        "browse": "Browse",
        "save": "Save",
        "select_title": "Select {mode}",
        "all_files": "All Files",
        "log_saved": "Settings saved.",
        "log_modrinth": "Opened Modrinth in default browser ({mode}).",
        "log_activated": "Enabled: {name}",
        "log_deactivated": "Disabled: {name}",
        "log_deleted": "Deleted: {name}",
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
        "err_ver_missing": "ERROR: Folder 'mods_{ver}' does not exist.",
        "err_no_ver": "ERROR: Could not detect a version number in current 'mods' folder — switch aborted!",
        "err_ver_exists": "ERROR: Target folder 'mods_{ver}' already exists — please clean it up first!",
        "log_ver_backup": "Backed up current Main as: mods_{ver}",
        "log_ver_ok": "Success: 'mods_{ver}' is now your new Main folder!",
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
    "purple": {"ctk": "blue", "accent": "#6c4cff", "hover": "#5a3ce0"},
    "green": {"ctk": "green", "accent": "#2fa572", "hover": "#238259"},
    "red": {"ctk": "blue", "accent": "#e53935", "hover": "#b71c1c"},
    "blue": {"ctk": "blue", "accent": "#3b8ed0", "hover": "#2d72aa"},
    "dark-blue": {"ctk": "dark-blue", "accent": "#1f538d", "hover": "#163d69"},
}

def get_theme_colors(cfg: dict) -> dict:
    return THEMES.get(cfg.get("color_theme", "purple"), THEMES["purple"])

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme(get_theme_colors(CFG)["ctk"])

BASE_DIR = Path(getattr(sys, "_MEIPASS", Path(__file__).parent))
ASSETS_DIR = BASE_DIR / "assets"
SPLASH_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp"}
COLOR_BG = "#07070a"
COLOR_PANEL = "#111116"
COLOR_CARD = "#17171f"

ACCEPTED_EXTENSIONS = {"Mods": {".jar"}, "Resourcepacks": {".zip"}, "Shaderpacks": {".zip"}}
CONFIG_KEYS = {"Mods": "mods_folder", "Resourcepacks": "resourcepacks_folder", "Shaderpacks": "shaderpacks_folder"}
BUILTIN_MOD_IDS = {"minecraft", "java", "fabricloader", "fabric-loader", "quilt_loader", "forge", "neoforge", "mixinextras"}
def set_dark_titlebar(window) -> None:
    if not sys.platform.startswith("win"):
        return
    try:
        window.update_idletasks()
        hwnd = ctypes.windll.user32.GetParent(window.winfo_id()) or window.winfo_id()
        dark_mode = ctypes.c_int(1)
        ctypes.windll.dwmapi.DwmSetWindowAttribute(
            hwnd, 20, ctypes.byref(dark_mode), ctypes.sizeof(dark_mode)
        )
        caption_color = ctypes.c_int(0x000A0707)
        ctypes.windll.dwmapi.DwmSetWindowAttribute(
            hwnd, 35, ctypes.byref(caption_color), ctypes.sizeof(caption_color)
        )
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

def pick_random_splash() -> Path | None:
    if not ASSETS_DIR.exists():
        return None
    images = [
        p for p in ASSETS_DIR.iterdir()
        if p.is_file() and p.suffix.lower() in SPLASH_EXTENSIONS
    ]
    return random.choice(images) if images else None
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
            ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID("mc.mod.pack.manager.v6")
        except Exception:
            pass

    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    ico_path = ASSETS_DIR / "app_icon.ico"

    source_img = None
    for name in ("app_icon.ico", "icon.ico", "icon.png", "icon.jpg", "splash.png", "splash.jpg"):
        candidate = ASSETS_DIR / name
        if candidate.exists():
            source_img = candidate
            break
    if not source_img:
        source_img = pick_random_splash()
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

def find_version_folders(mods_path: Path) -> list[str]:
    parent = mods_path.parent
    if not parent.exists():
        return []
    versions = []
    for entry in parent.iterdir():
        if entry.is_dir() and entry.name.lower().startswith("mods_") and len(entry.name) > 5:
            versions.append(entry.name[5:])
    return sorted(versions)

def detect_active_mc_version(mods_path: Path) -> str | None:
    if not mods_path.exists():
        return None
    found = []
    pattern = re.compile(r"(?:mc|for[-_]?mc|[-_+])(\d+\.\d+(?:\.\d+)?)", re.IGNORECASE)
    for entry in mods_path.iterdir():
        if not entry.is_file():
            continue
        name = entry.name[:-9] if entry.name.lower().endswith(".disabled") else entry.name
        if not name.lower().endswith(".jar"):
            continue
        matches = pattern.findall(name)
        if matches:
            found.append(matches[-1])
    if not found:
        return None
    return Counter(found).most_common(1)[0][0]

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
    WIDTH, HEIGHT = 480, 420
    splash = ctk.CTkToplevel(root)
    splash.overrideredirect(True)
    splash.configure(fg_color=COLOR_BG)
    splash.update_idletasks()
    sw, sh = splash.winfo_screenwidth(), splash.winfo_screenheight()
    splash.geometry(f"{WIDTH}x{HEIGHT}+{(sw - WIDTH) // 2}+{(sh - HEIGHT) // 2}")

    splash_path = pick_random_splash()
    if splash_path and splash_path.exists():
        pil_img = Image.open(splash_path)
        ctk_img = ctk.CTkImage(light_image=pil_img, dark_image=pil_img, size=(300, 300))
        ctk.CTkLabel(splash, image=ctk_img, text="", fg_color=COLOR_BG).pack(pady=(45, 16))
    else:
        ctk.CTkLabel(
            splash, text="⛏", font=ctk.CTkFont(family=font_family, size=48), fg_color=COLOR_BG
        ).pack(pady=(60, 16))

    ctk.CTkLabel(
        splash, text=cfg_module.APP_NAME,
        font=ctk.CTkFont(family=font_family, size=18, weight="bold"),
        fg_color=COLOR_BG, text_color="#e6e6f0",
    ).pack(pady=(0, 20))

    progress = ctk.CTkProgressBar(
        splash, mode="indeterminate", width=280, height=4,
        fg_color=COLOR_PANEL, progress_color=colors["accent"],
    )
    progress.pack(pady=8)
    progress.start()

    def finish():
        progress.stop()
        splash.destroy()
        root.deiconify()
        set_dark_titlebar(root)
        apply_custom_app_icon(root)
        on_done()

    splash.after(duration_ms, finish)

class SettingsDialog(ctk.CTkToplevel):
    def __init__(self, master, cfg: dict, font_family: str, on_save, on_switch_version):
        super().__init__(master)
        self.cfg = cfg
        self.font_family = font_family
        self.on_save = on_save
        self.on_switch_version = on_switch_version
        colors = get_theme_colors(cfg)

        self.title(tr(cfg, "settings_title"))
        self.geometry("590x575")
        self.resizable(False, False)
        self.configure(fg_color=COLOR_BG)
        self.grab_set()
        self.after(10, lambda: set_dark_titlebar(self))
        self.after(20, lambda: apply_custom_app_icon(self))

        pad = {"padx": 20, "pady": (10, 4)}
        ctk.CTkLabel(
            self, text=tr(cfg, "mods_main"), anchor="w",
            font=ctk.CTkFont(family=font_family, size=13)
        ).pack(fill="x", **pad)
        self.mods_entry = self._folder_row(self.cfg["mods_folder"])

        ver_box = ctk.CTkFrame(self, fg_color=COLOR_PANEL, corner_radius=10)
        ver_box.pack(fill="x", padx=20, pady=(12, 4))

        mods_path = Path(self.cfg["mods_folder"])
        active_ver = detect_active_mc_version(mods_path) or tr(cfg, "unknown")
        ctk.CTkLabel(
            ver_box,
            text=tr(cfg, "ver_switch_title", ver=active_ver),
            anchor="w", font=ctk.CTkFont(family=font_family, size=13, weight="bold"),
            text_color="#e6e6f0",
        ).pack(fill="x", padx=12, pady=(10, 6))

        ver_row = ctk.CTkFrame(ver_box, fg_color="transparent")
        ver_row.pack(fill="x", padx=12, pady=(0, 4))

        versions = find_version_folders(mods_path)
        dropdown_values = versions if versions else [tr(cfg, "no_ver_folders")]
        self.ver_menu = ctk.CTkOptionMenu(
            ver_row, values=dropdown_values, width=240, fg_color=COLOR_CARD,
            button_color=colors["accent"], button_hover_color=colors["hover"],
            font=ctk.CTkFont(family=font_family, size=12),
        )
        self.ver_menu.set(dropdown_values[0])
        self.ver_menu.pack(side="left")

        self.switch_btn = ctk.CTkButton(
            ver_row, text=tr(cfg, "set_main"), width=140,
            fg_color=colors["accent"], hover_color=colors["hover"],
            font=ctk.CTkFont(family=font_family, size=12, weight="bold"),
            command=self._trigger_version_switch,
            state="normal" if versions else "disabled",
        )
        self.switch_btn.pack(side="right")

        ctk.CTkLabel(
            ver_box,
            text=tr(cfg, "ver_hint"),
            anchor="w", text_color="gray55", font=ctk.CTkFont(family=font_family, size=11),
        ).pack(fill="x", padx=12, pady=(2, 10))
        ctk.CTkLabel(
            self, text=tr(self.cfg, "rp_folder"), anchor="w",
            font=ctk.CTkFont(family=font_family, size=13)
        ).pack(fill="x", **pad)
        self.rp_entry = self._folder_row(self.cfg["resourcepacks_folder"])

        ctk.CTkLabel(
            self, text=tr(self.cfg, "sp_folder"), anchor="w",
            font=ctk.CTkFont(family=font_family, size=13)
        ).pack(fill="x", **pad)
        self.sp_entry = self._folder_row(self.cfg["shaderpacks_folder"])

        row = ctk.CTkFrame(self, fg_color="transparent")
        row.pack(fill="x", padx=20, pady=(14, 4))

        ctk.CTkLabel(
            row, text=tr(self.cfg, "theme_label"), font=ctk.CTkFont(family=font_family, size=13)
        ).grid(row=0, column=0, sticky="w")
        self.theme_menu = ctk.CTkOptionMenu(
            row, values=["purple", "green", "red", "blue", "dark-blue"], width=135,
            fg_color=COLOR_CARD, button_color=colors["accent"], button_hover_color=colors["hover"],
            command=self._preview_theme, font=ctk.CTkFont(family=font_family, size=12),
        )
        current_theme = self.cfg.get("color_theme", "purple")
        self.theme_menu.set(current_theme if current_theme in THEMES else "purple")
        self.theme_menu.grid(row=0, column=1, padx=(8, 22))

        ctk.CTkLabel(
            row, text=tr(self.cfg, "lang_label"), font=ctk.CTkFont(family=font_family, size=13)
        ).grid(row=0, column=2, sticky="w")
        self.lang_menu = ctk.CTkOptionMenu(
            row, values=list(LANG_DISPLAY_TO_CODE.keys()), width=175,
            fg_color=COLOR_CARD, button_color=colors["accent"], button_hover_color=colors["hover"],
            font=ctk.CTkFont(family=font_family, size=12),
        )
        self.lang_menu.set(LANG_CODE_TO_DISPLAY.get(self.cfg.get("language", "de"), "Deutsch (German)"))
        self.lang_menu.grid(row=0, column=3, padx=(8, 0))

        self.overwrite_var = ctk.BooleanVar(value=self.cfg.get("overwrite_on_duplicate", True))
        self.overwrite_cb = ctk.CTkCheckBox(
            self, text=tr(self.cfg, "overwrite_cb"),
            variable=self.overwrite_var, fg_color=colors["accent"], hover_color=colors["hover"],
            font=ctk.CTkFont(family=font_family, size=13),
        )
        self.overwrite_cb.pack(anchor="w", padx=20, pady=(12, 4))

        self.move_var = ctk.BooleanVar(value=self.cfg.get("move_files", False))
        self.move_cb = ctk.CTkCheckBox(
            self, text=tr(self.cfg, "move_cb"),
            variable=self.move_var, fg_color=colors["accent"], hover_color=colors["hover"],
            font=ctk.CTkFont(family=font_family, size=13),
        )
        self.move_cb.pack(anchor="w", padx=20, pady=(6, 4))

        self.save_btn = ctk.CTkButton(
            self, text=tr(self.cfg, "save"), command=self._save, fg_color=colors["accent"],
            hover_color=colors["hover"], font=ctk.CTkFont(family=font_family, size=13, weight="bold"),
        )
        self.save_btn.pack(pady=14)

    def _preview_theme(self, choice: str):
        c = THEMES.get(choice, THEMES["purple"])
        self.ver_menu.configure(button_color=c["accent"], button_hover_color=c["hover"])
        self.switch_btn.configure(fg_color=c["accent"], hover_color=c["hover"])
        self.theme_menu.configure(button_color=c["accent"], button_hover_color=c["hover"])
        self.lang_menu.configure(button_color=c["accent"], button_hover_color=c["hover"])
        self.overwrite_cb.configure(fg_color=c["accent"], hover_color=c["hover"])
        self.move_cb.configure(fg_color=c["accent"], hover_color=c["hover"])
        self.save_btn.configure(fg_color=c["accent"], hover_color=c["hover"])

    def _trigger_version_switch(self):
        selected_version = self.ver_menu.get()
        self.destroy()
        self.on_switch_version(selected_version)

    def _folder_row(self, initial_value: str) -> ctk.CTkEntry:
        row = ctk.CTkFrame(self, fg_color="transparent")
        row.pack(fill="x", padx=20)
        entry = ctk.CTkEntry(
            row, fg_color=COLOR_PANEL, border_color="#2a2a35",
            font=ctk.CTkFont(family=self.font_family, size=12)
        )
        entry.insert(0, initial_value)
        entry.pack(side="left", fill="x", expand=True)

        def browse():
            chosen = filedialog.askdirectory(initialdir=initial_value or str(Path.home()))
            if chosen:
                entry.delete(0, "end")
                entry.insert(0, chosen)

        ctk.CTkButton(
            row, text=tr(self.cfg, "browse"), width=100, command=browse,
            fg_color=COLOR_PANEL, hover_color="#1c1c24",
            font=ctk.CTkFont(family=self.font_family, size=12),
        ).pack(side="left", padx=(8, 0))
        return entry

    def _save(self):
        self.cfg["mods_folder"] = self.mods_entry.get().strip()
        self.cfg["resourcepacks_folder"] = self.rp_entry.get().strip()
        self.cfg["shaderpacks_folder"] = self.sp_entry.get().strip()
        self.cfg["color_theme"] = self.theme_menu.get()
        self.cfg["language"] = LANG_DISPLAY_TO_CODE.get(self.lang_menu.get(), "de")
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
        self.meta_cache: dict[tuple[str, float], dict] = {}

        root.title(cfg_module.APP_NAME)
        root.geometry("760x680")
        root.minsize(640, 560)
        root.configure(bg=COLOR_BG)
        set_dark_titlebar(root)
        apply_custom_app_icon(root)

        self._build_topbar()
        self._build_dropzone()
        self._build_file_manager()
        self._build_log()
        self._build_bottombar()
        self._update_target_label()
        self._refresh_file_list()

    def _build_topbar(self):
        bar = ctk.CTkFrame(self.root, fg_color="transparent")
        bar.pack(fill="x", padx=20, pady=(18, 8))
        ctk.CTkLabel(
            bar, text=cfg_module.APP_NAME,
            font=ctk.CTkFont(family=self.font_family, size=18, weight="bold"),
            text_color="#e6e6f0",
        ).pack(side="left")

        self.mode_switch = ctk.CTkSegmentedButton(
            bar, values=["Mods", "Resourcepacks", "Shaderpacks"],
            command=self._on_mode_change, fg_color=COLOR_PANEL,
            selected_color=self.colors["accent"], selected_hover_color=self.colors["hover"],
            unselected_color=COLOR_PANEL,
            font=ctk.CTkFont(family=self.font_family, size=12, weight="bold"),
        )
        self.mode_switch.set("Mods")
        self.mode_switch.pack(side="right")

    def _build_dropzone(self):
        self.drop_frame = ctk.CTkFrame(
            self.root, height=115, border_width=2, corner_radius=14,
            border_color="#2a2a35", fg_color=COLOR_PANEL,
        )
        self.drop_frame.pack(fill="x", padx=20, pady=(6, 10))
        self.drop_frame.pack_propagate(False)

        self.drop_label = ctk.CTkLabel(
            self.drop_frame, text=tr(self.cfg, "drop_hint"),
            font=ctk.CTkFont(family=self.font_family, size=15, weight="bold"),
            text_color="#e6e6f0",
        )
        self.drop_label.place(relx=0.5, rely=0.38, anchor="center")

        self.target_label = ctk.CTkLabel(
            self.drop_frame, text="", text_color="gray55",
            font=ctk.CTkFont(family=self.font_family, size=12),
        )
        self.target_label.place(relx=0.5, rely=0.68, anchor="center")

        ev_drop = chr(60) * 2 + "Drop" + chr(62) * 2
        ev_enter = chr(60) * 2 + "DropEnter" + chr(62) * 2
        ev_leave = chr(60) * 2 + "DropLeave" + chr(62) * 2
        ev_click = chr(60) + "Button-1" + chr(62)

        for widget in (self.drop_frame, self.drop_label, self.target_label):
            widget.drop_target_register(DND_FILES)
            widget.dnd_bind(ev_drop, self._on_drop)
            widget.dnd_bind(ev_enter, lambda e: self._set_drop_highlight(True))
            widget.dnd_bind(ev_leave, lambda e: self._set_drop_highlight(False))
            widget.bind(ev_click, lambda e: self._browse_files_to_add())

    def _build_file_manager(self):
        container = ctk.CTkFrame(self.root, fg_color=COLOR_PANEL, corner_radius=14)
        container.pack(fill="both", expand=True, padx=20, pady=(0, 10))

        header = ctk.CTkFrame(container, fg_color="transparent")
        header.pack(fill="x", padx=14, pady=(10, 6))
        self.list_title = ctk.CTkLabel(
            header, text="",
            font=ctk.CTkFont(family=self.font_family, size=13, weight="bold"),
            text_color="#e6e6f0",
        )
        self.list_title.pack(side="left")

        self.search_var = ctk.StringVar()
        self.search_var.trace_add("write", lambda *_: self._refresh_file_list())
        self.search_entry = ctk.CTkEntry(
            header, placeholder_text=tr(self.cfg, "search_placeholder"), textvariable=self.search_var,
            width=165, height=28, fg_color=COLOR_CARD, border_color="#2a2a35",
            font=ctk.CTkFont(family=self.font_family, size=12),
        )
        self.search_entry.pack(side="right")

        self.all_off_btn = ctk.CTkButton(
            header, text=tr(self.cfg, "all_off"), width=70, height=28, fg_color=COLOR_CARD,
            hover_color="#262632", font=ctk.CTkFont(family=self.font_family, size=11),
            command=lambda: self._set_all_files_state(False),
        )
        self.all_off_btn.pack(side="right", padx=(0, 6))

        self.all_on_btn = ctk.CTkButton(
            header, text=tr(self.cfg, "all_on"), width=68, height=28, fg_color=COLOR_CARD,
            hover_color="#262632", font=ctk.CTkFont(family=self.font_family, size=11),
            command=lambda: self._set_all_files_state(True),
        )
        self.all_on_btn.pack(side="right", padx=(0, 6))

        self.file_scroll = ctk.CTkScrollableFrame(
            container, fg_color="transparent", scrollbar_button_color="#2a2a35"
        )
        self.file_scroll.pack(fill="both", expand=True, padx=8, pady=(0, 8))

    def _build_log(self):
        self.log_box = ctk.CTkTextbox(
            self.root, height=80, state="disabled", fg_color=COLOR_PANEL,
            text_color="#c8c8d4", font=ctk.CTkFont(family=self.font_family, size=12),
        )
        self.log_box.pack(fill="x", padx=20, pady=(0, 10))

    def _build_bottombar(self):
        bar = ctk.CTkFrame(self.root, fg_color="transparent")
        bar.pack(fill="x", padx=20, pady=(0, 18))
        self.open_folder_btn = ctk.CTkButton(
            bar, text=tr(self.cfg, "open_folder"), command=self._open_current_folder, width=120,
            fg_color=COLOR_PANEL, hover_color="#1c1c24",
            font=ctk.CTkFont(family=self.font_family, size=12),
        )
        self.open_folder_btn.pack(side="left")
        self.refresh_btn = ctk.CTkButton(
            bar, text=tr(self.cfg, "refresh"), command=self._refresh_file_list, width=105,
            fg_color=COLOR_PANEL, hover_color="#1c1c24",
            font=ctk.CTkFont(family=self.font_family, size=12),
        )
        self.refresh_btn.pack(side="left", padx=(8, 0))
        ctk.CTkButton(
            bar, text="🌐 Modrinth", command=self._open_modrinth, width=115,
            fg_color=COLOR_PANEL, hover_color="#1c1c24", border_width=1, border_color="#2f2f3d",
            font=ctk.CTkFont(family=self.font_family, size=12, weight="bold"),
        ).pack(side="left", padx=(8, 0))
        self.settings_btn = ctk.CTkButton(
            bar, text=tr(self.cfg, "settings"), command=self._open_settings, width=140,
            fg_color=self.colors["accent"], hover_color=self.colors["hover"],
            font=ctk.CTkFont(family=self.font_family, size=12, weight="bold"),
        )
        self.settings_btn.pack(side="right")
    def _get_cached_metadata(self, file_path: Path) -> dict:
        try:
            key = (str(file_path), file_path.stat().st_mtime)
        except OSError:
            key = (str(file_path), 0.0)
        if key not in self.meta_cache:
            self.meta_cache[key] = read_mod_metadata(file_path)
        return self.meta_cache[key]

    def _refresh_file_list(self):
        for widget in self.file_scroll.winfo_children():
            widget.destroy()
        folder = self._current_target_folder()
        folder.mkdir(parents=True, exist_ok=True)
        allowed = ACCEPTED_EXTENSIONS[self.current_mode]
        query = self.search_var.get().strip().lower()

        all_entries = []
        active_ids: set[str] = set()

        for entry in sorted(folder.iterdir(), key=lambda p: p.name.lower()):
            if not entry.is_file():
                continue
            name_lower = entry.name.lower()
            is_disabled = name_lower.endswith(".disabled")
            base_suffix = Path(entry.stem).suffix.lower() if is_disabled else entry.suffix.lower()
            if base_suffix not in allowed:
                continue
            meta = self._get_cached_metadata(entry) if self.current_mode == "Mods" else {
                "id": "", "name": entry.name[:-9] if is_disabled else entry.name,
                "version": "", "description": "", "icon": None, "depends": [], "provides": [],
            }
            if not is_disabled and self.current_mode == "Mods":
                active_ids.add(meta["id"])
                for p in meta.get("provides", []):
                    active_ids.add(p)
            all_entries.append((entry, not is_disabled, meta, name_lower))

        items = []
        for entry, is_enabled, meta, name_lower in all_entries:
            missing = []
            if is_enabled and self.current_mode == "Mods":
                missing = [d for d in meta.get("depends", []) if d not in active_ids]
            searchable = f"{name_lower} {meta['name'].lower()} {meta['description'].lower()}"
            if not query or query in searchable:
                items.append((entry, is_enabled, meta, missing))

        ver_tag = ""
        if self.current_mode == "Mods":
            detected = detect_active_mc_version(folder)
            if detected:
                ver_tag = f" — MC {detected}"

        self.list_title.configure(
            text=f"{tr(self.cfg, 'installed')} {self.current_mode} ({len(items)}){ver_tag}"
        )
        if not items:
            ctk.CTkLabel(
                self.file_scroll, text=tr(self.cfg, "no_files"),
                text_color="gray50", font=ctk.CTkFont(family=self.font_family, size=12),
            ).pack(pady=24)
            return
        for file_path, is_enabled, meta, missing in items:
            self._create_file_row(file_path, is_enabled, meta, missing)

    def _create_file_row(self, file_path: Path, is_enabled: bool, meta: dict, missing: list[str]):
        has_warning = bool(missing)
        row = ctk.CTkFrame(
            self.file_scroll,
            fg_color=COLOR_CARD,
            corner_radius=10,
            border_width=1 if has_warning else 0,
            border_color="#f59e0b" if has_warning else COLOR_CARD,
        )
        row.pack(fill="x", pady=4, padx=4)

        if meta.get("icon"):
            ctk.CTkLabel(row, image=meta["icon"], text="").pack(side="left", padx=(10, 8), pady=8)
        else:
            badge = "📦" if self.current_mode == "Mods" else "🎨"
            ctk.CTkLabel(
                row, text=badge, width=34, height=34, fg_color=COLOR_PANEL, corner_radius=8,
                font=ctk.CTkFont(family=self.font_family, size=16),
            ).pack(side="left", padx=(10, 8), pady=8)

        info_box = ctk.CTkFrame(row, fg_color="transparent")
        info_box.pack(side="left", fill="x", expand=True, pady=6)

        title_text = meta["name"]
        if meta.get("version"):
            title_text += f"  ({meta['version']})"

        ctk.CTkLabel(
            info_box, text=title_text, anchor="w",
            text_color="#e6e6f0" if is_enabled else "gray45",
            font=ctk.CTkFont(family=self.font_family, size=13, weight="bold"),
        ).pack(fill="x")

        if has_warning:
            sub_text = f"{tr(self.cfg, 'missing_dep')}: {', '.join(missing)}"
            sub_color = "#fbbf24"
        else:
            sub_text = meta["description"] if meta.get("description") else file_path.name
            if len(sub_text) > 78:
                sub_text = sub_text[:75] + "..."
            sub_color = "gray55" if is_enabled else "gray35"

        ctk.CTkLabel(
            info_box, text=sub_text, anchor="w", text_color=sub_color,
            font=ctk.CTkFont(family=self.font_family, size=11),
        ).pack(fill="x")

        ctk.CTkButton(
            row, text="🗑", width=32, height=28, fg_color="transparent",
            hover_color="#3b1822", text_color="#ff6b81",
            command=lambda p=file_path: self._delete_file(p),
        ).pack(side="right", padx=(4, 10))

        switch_var = ctk.BooleanVar(value=is_enabled)
        ctk.CTkSwitch(
            row, text=tr(self.cfg, "switch_on") if is_enabled else tr(self.cfg, "switch_off"),
            width=68, variable=switch_var,
            progress_color=self.colors["accent"], font=ctk.CTkFont(family=self.font_family, size=11),
            command=lambda p=file_path: self._toggle_file(p),
        ).pack(side="right", padx=6)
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
        try:
            if file_path.name.lower().endswith(".disabled"):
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
        try:
            file_path.unlink()
            self._log(tr(self.cfg, "log_deleted", name=file_path.name))
        except OSError as e:
            self._log(tr(self.cfg, "err_generic", err=e))
        self._refresh_file_list()

    def _switch_mod_version(self, target_version: str):
        mods_path = Path(self.cfg["mods_folder"])
        parent = mods_path.parent
        new_main_src = parent / f"mods_{target_version}"

        if not new_main_src.exists():
            self._log(tr(self.cfg, "err_ver_missing", ver=target_version))
            return

        if mods_path.exists():
            if any(mods_path.iterdir()):
                current_ver = detect_active_mc_version(mods_path)
                if not current_ver:
                    self._log(tr(self.cfg, "err_no_ver"))
                    return
                backup_dest = parent / f"mods_{current_ver}"
                if backup_dest.exists():
                    self._log(tr(self.cfg, "err_ver_exists", ver=current_ver))
                    return
                try:
                    mods_path.rename(backup_dest)
                    self._log(tr(self.cfg, "log_ver_backup", ver=current_ver))
                except OSError as e:
                    self._log(tr(self.cfg, "err_generic", err=e))
                    return
            else:
                mods_path.rmdir()

        try:
            new_main_src.rename(mods_path)
            self._log(tr(self.cfg, "log_ver_ok", ver=target_version))
        except OSError as e:
            self._log(tr(self.cfg, "err_generic", err=e))

        self.mode_switch.set("Mods")
        self._on_mode_change("Mods")

    def _current_target_folder(self) -> Path:
        return Path(self.cfg[CONFIG_KEYS[self.current_mode]])

    def _update_target_label(self):
        self.target_label.configure(
            text=f"{tr(self.cfg, 'target_prefix')}: {self._current_target_folder()}"
        )

    def _on_mode_change(self, value: str):
        self.current_mode = value
        self._update_target_label()
        self._refresh_file_list()

    def _set_drop_highlight(self, active: bool):
        self.drop_frame.configure(border_color=self.colors["accent"] if active else "#2a2a35")

    def _open_current_folder(self):
        open_folder_in_explorer(self._current_target_folder())

    def _open_modrinth(self):
        slug_map = {"Mods": "mods", "Resourcepacks": "resourcepacks", "Shaderpacks": "shaders"}
        section = slug_map.get(self.current_mode, "mods")
        slash = chr(47)
        url = f"https:{slash}{slash}modrinth.com{slash}{section}"

        if self.current_mode == "Mods":
            detected = detect_active_mc_version(self._current_target_folder())
            if detected:
                url += f"?v={urllib.parse.quote(detected)}&g=categories:fabric"
            else:
                url += "?g=categories:fabric"

        webbrowser.open(url)
        self._log(tr(self.cfg, "log_modrinth", mode=self.current_mode))

    def _open_settings(self):
        SettingsDialog(
            self.root, self.cfg, self.font_family,
            on_save=self._apply_settings,
            on_switch_version=self._switch_mod_version,
        )

    def _apply_settings(self, new_cfg: dict):
        self.cfg = new_cfg
        self.colors = get_theme_colors(new_cfg)
        self.mode_switch.configure(
            selected_color=self.colors["accent"],
            selected_hover_color=self.colors["hover"],
        )
        self.settings_btn.configure(
            text=tr(new_cfg, "settings"),
            fg_color=self.colors["accent"],
            hover_color=self.colors["hover"],
        )
        self.drop_label.configure(text=tr(new_cfg, "drop_hint"))
        self.search_entry.configure(placeholder_text=tr(new_cfg, "search_placeholder"))
        self.all_off_btn.configure(text=tr(new_cfg, "all_off"))
        self.all_on_btn.configure(text=tr(new_cfg, "all_on"))
        self.open_folder_btn.configure(text=tr(new_cfg, "open_folder"))
        self.refresh_btn.configure(text=tr(new_cfg, "refresh"))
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
