\# ⛏ MC Mod \& Pack Manager (v6.0)



A modern, lightweight dark-mode manager for \*\*Minecraft Mods, Resourcepacks, and Shaderpacks\*\* on Windows, macOS, and Linux — built with Python \& CustomTkinter.



\---



\## ✨ Features



\* \*\*Drag \& Drop + File Dialog:\*\* Simply drag `.jar` or `.zip` files into the window (or click the dropzone) — `.jar` files automatically switch to the \*\*Mods\*\* tab.

\* \*\*Real Mod Metadata \& Icons:\*\* Automatically reads `fabric.mod.json` and `quilt.mod.json` to display the official mod name, version, description, and embedded mod icon.

\* \*\*Dependency Check (`depends`):\*\* Automatically warns you with a yellow border (`⚠ Missing or disabled`) if an active mod is missing a required core mod (e.g., `fabric-api`).

\* \*\*One-Click Toggle \& Master Switches:\*\* Toggle individual files via switch (`On`/`Off` using `.disabled`) or switch all files in a folder at once with \*\*All On / All Off\*\*.

\* \*\*Automatic Minecraft Version Switcher:\*\* Detects the active MC version from mod filenames as well as any `mods\_<version>` folders (e.g., `mods\_1.21.11`), safely swapping the active `mods` directory with one click.

\* \*\*Direct Modrinth Access:\*\* Opens Modrinth in your default browser directly in the matching category and pre-filtered to your detected Minecraft version.

\* \*\*Custom Splash Screen \& App Icon:\*\* Randomly picks an image from the `assets/` folder as a splash screen on every launch and automatically sets a custom window and taskbar icon.

\* \*\*Live Color Themes \& Bilingual (DE / EN):\*\* Switch instantly in the settings without restarting between 5 accent colors (`purple`, `green`, `red`, `blue`, `dark-blue`) as well as \*\*German\*\* and \*\*English\*\*.

\* \*\*Copy or Move:\*\* Choose in the settings whether files should be copied or moved directly out of your Downloads folder.



\---



\## 🚀 Installation \& Launch



1\. \*\*Install Python 3.10+\*\* (on Windows, make sure to check \*Add Python to PATH\* during installation).

2\. Install dependencies:

&#x20;  ```bash

&#x20;  pip install -r requirements.txt

&#x20;  ```

3\. Launch the application:

&#x20;  \* \*\*Windows (without console window):\*\* Double-click `main.pyw`

&#x20;  \* \*\*Terminal / macOS / Linux:\*\*

&#x20;    ```bash

&#x20;    python main.pyw

&#x20;    ```



\---



\## 📁 Project Structure



```text

MC-Mod-Pack-Manager/

├── assets/              # Splash screens (.png/.jpg/.webp) \& app\_icon.ico

├── config.py            # Loading \& saving settings (\~/.mc\_mod\_manager/config.json)

├── main.pyw             # Main application \& user interface

├── requirements.txt     # Required Python packages

└── README.md            # Project documentation

```



