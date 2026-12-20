\# ⛏ MC Mod \& Pack Manager (v6.0)



Ein moderner, schlanker Dark-Mode-Manager für \*\*Minecraft Mods, Resourcepacks und Shaderpacks\*\* unter Windows, macOS und Linux – gebaut mit Python \& CustomTkinter.



\---



\## ✨ Features



\* \*\*Drag \& Drop + Datei-Dialog:\*\* Ziehe `.jar`- oder `.zip`-Dateien einfach ins Fenster (oder klicke auf die Dropzone) – `.jar`-Dateien wechseln automatisch in den \*\*Mods\*\*-Tab.

\* \*\*Echte Mod-Metadaten \& Icons:\*\* Liest automatisch `fabric.mod.json` und `quilt.mod.json` aus, um den offiziellen Mod-Namen, die Version, die Beschreibung und das eingebettete Mod-Icon anzuzeigen.

\* \*\*Abhängigkeits-Check (`depends`):\*\* Warnt dich automatisch mit einem gelben Rahmen (`⚠ Fehlt oder deaktiviert`), falls einer aktiven Mod eine benötigte Basis-Mod (z. B. `fabric-api`) fehlt.

\* \*\*Ein-Klick-Aktivieren / Deaktivieren \& Master-Schalter:\*\* Schalte einzelne Dateien per Switch (`An`/`Aus` über `.disabled`) oder alle Dateien eines Ordners gleichzeitig mit \*\*Alle An / Alle Aus\*\* um.

\* \*\*Automatischer Minecraft-Versions-Switcher:\*\* Erkennt die aktive MC-Version anhand der Mod-Dateinamen sowie alle `mods\_<version>`-Ordner (z. B. `mods\_1.21.11`) und tauscht das aktive `mods`-Verzeichnis sicher per Klick aus.

\* \*\*Direkter Modrinth-Zugang:\*\* Öffnet Modrinth im Standardbrowser direkt in der passenden Kategorie und vorgefiltert auf deine erkannte Minecraft-Version.

\* \*\*Custom Splash-Screen \& App-Icon:\*\* Wählt bei jedem Start zufällig ein Bild aus dem `assets/`-Ordner als Splash-Screen aus und setzt automatisch ein eigenes Fenster- und Taskleisten-Icon.

\* \*\*Live-Farbthemen \& Zweisprachig (DE / EN):\*\* Wechsle direkt in den Einstellungen ohne Neustart zwischen 5 Akzentfarben (`purple`, `green`, `red`, `blue`, `dark-blue`) sowie zwischen \*\*Deutsch\*\* und \*\*Englisch\*\*.

\* \*\*Kopieren oder Verschieben:\*\* Wähle in den Einstellungen, ob Dateien kopiert oder direkt aus dem Downloads-Ordner verschoben werden sollen.



\---



\## 🚀 Installation \& Start



1\. \*\*Python 3.10+\*\* installieren (bei Windows-Installation den Haken bei \*Add Python to PATH\* setzen).

2\. Abhängigkeiten installieren:

&#x20;  ```bash

&#x20;  pip install -r requirements.txt

&#x20;  ```

3\. Programm starten:

&#x20;  \* \*\*Windows (ohne Konsolenfenster):\*\* Doppelklick auf `main.pyw`

&#x20;  \* \*\*Terminal / macOS / Linux:\*\*

&#x20;    ```bash

&#x20;    python main.pyw

&#x20;    ```



\---



\## 📁 Projektstruktur



```text

MC-Mod-Pack-Manager/

├── assets/              # Splash-Screens (.png/.jpg/.webp) \& app\_icon.ico

├── config.py            # Laden \& Speichern der Einstellungen (\~/.mc\_mod\_manager/config.json)

├── main.pyw             # Hauptanwendung \& Benutzeroberfläche

├── requirements.txt     # Benötigte Python-Pakete

└── README.md            # Projektdokumentation

```



