# ⛏ MC Mod & Pack Manager (v7.2)

A modern, lightweight manager for **Minecraft Mods, Resourcepacks, and Shaderpacks** on Windows, macOS, and Linux — built with Python & CustomTkinter.

---

## ✨ Features

* **Drag & Drop + File Dialog:** Simply drag `.jar` or `.zip` files into the window (or click the dropzone) — `.jar` files automatically switch to the **Mods** tab.
* **Modrinth One-Click Updates (SHA-1):** Automatically checks your active mods against the Modrinth API using SHA-1 hashes for your detected Minecraft version and lets you update individual mods or all at once.
* **Real Metadata & Icons (Mods & Resourcepacks):** Reads `fabric.mod.json`, `quilt.mod.json`, and `pack.png` inside resourcepack `.zip` files to display official names, versions, descriptions, and icons.
* **Dependency, Reverse-Dependency & Duplicate Checks:** Warns you (`⚠ Missing or disabled` / `⚠ Duplicate`) if a core mod is missing or installed twice, and alerts you before disabling or deleting a library required by other active mods.
* **Safe Trash & Undo (`↩`):** Deleted files are moved to a hidden `.trash` folder instead of being permanently erased, with a one-click **Undo** button in the bottom bar.
* **2-Stage Version & Profile Switcher (`+ New`):** Manage both Minecraft versions (`mods_<version>`) and multiple mod profiles per version (`mods_<version>_<no>`, e.g. `mods_1.21.11_2`) with automatic slot swapping, rollback protection, and a running-Minecraft check (`javaw.exe`).
* **Search, Filter, Shortcuts & Clipboard Export:** Filter by status (`All`, `On`, `Off`, `Newest`), press `Ctrl+F` to jump straight to search, or click **📋 List** to copy your active modlist to the clipboard.
* **Dark & Light Mode + 7 Accent Themes:** Switch live without restarting between **Dark** and **Light** mode, 7 accent colors (`purple`, `green`, `red`, `pink`, `white`, `blue`, `dark-blue`), and **German / English**.
* **Collapsible Advanced Settings & Custom Splash Screen:** Keep the settings clean with an expandable **Advanced Settings** section, and choose between a random splash screen or a fixed image from `assets/`.

---

## 🚀 Installation & Launch

1. **Install Python 3.10+** (on Windows, make sure to check *Add Python to PATH* during installation).
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Launch the application:
   * **Windows (Standalone):** Download and run `MC Mod & Pack Manager.exe` from the Releases tab.
   * **Windows (from source):** Double-click `main.pyw`
   * **Terminal / macOS / Linux:**
     ```bash
     python main.pyw
     ```

---

## 📁 Project Structure

```text
MC-Mod-Pack-Manager/
├── assets/              # Splash screens (.png/.jpg/.webp) & app_icon.ico
├── config.py            # Loading & saving settings (~/.mc_mod_manager/config.json)
├── main.pyw             # Main application & user interface
├── requirements.txt     # Required Python packages
└── README.md            # Project documentation
```
