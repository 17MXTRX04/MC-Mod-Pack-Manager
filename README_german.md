\# ⛏ MC Mod \& Pack Manager (v7.2)



Ein moderner, schlanker Manager für \*\*Minecraft Mods, Resourcepacks und Shaderpacks\*\* unter Windows, macOS und Linux — entwickelt mit Python \& CustomTkinter.



\---



\## ✨ Features



\* \*\*Drag \& Drop + Dateiauswahl:\*\* Ziehe `.jar`- oder `.zip`-Dateien einfach ins Fenster (oder klicke auf die Dropzone) — bei `.jar`-Dateien wechselt die App automatisch in den \*\*Mods\*\*-Tab.

\* \*\*Modrinth Ein-Klick-Updates (SHA-1):\*\* Prüft deine aktiven Mods per SHA-1-Hash direkt über die Modrinth-API auf neuere Versionen für deine erkannte Minecraft-Version und aktualisiert sie einzeln oder alle auf einmal.

\* \*\*Echte Metadaten \& Icons (Mods \& Resourcepacks):\*\* Liest `fabric.mod.json`, `quilt.mod.json` sowie `pack.png` aus Resourcepack-`.zip`-Dateien aus, um Namen, Versionen, Beschreibungen und Icons anzuzeigen.

\* \*\*Abhängigkeits-, Library- \& Duplikat-Check:\*\* Warnt dich (`⚠ Fehlt oder deaktiviert` / `⚠ Duplikat`), wenn eine benötigte Mod fehlt oder doppelt vorhanden ist, und fragt nach, bevor eine benötigte Library deaktiviert oder gelöscht wird.

\* \*\*Sicherer Papierkorb \& Rückgängig (`↩`):\*\* Gelöschte Dateien landen in einem versteckten `.trash`-Ordner statt endgültig gelöscht zu werden — inklusive \*\*Rückgängig\*\*-Button in der unteren Leiste.

\* \*\*2-Stufen Versions- \& Profil-Switcher (`+ Neu`):\*\* Verwalte sowohl Hauptversionen (`mods\_<version>`) als auch mehrere Mod-Profile pro Version (`mods\_<version>\_<nr>`, z. B. `mods\_1.21.11\_2`) inklusive automatischem Slot-Tausch, Rollback-Schutz und Prüfung, ob Minecraft (`javaw.exe`) noch läuft.

\* \*\*Suche, Filter, Shortcuts \& Modlist-Export:\*\* Filtere nach Status (`Alle`, `An`, `Aus`, `Neueste`), springe mit `Strg+F` direkt in die Suche oder kopiere mit \*\*📋 Liste\*\* deine aktive Modlist in die Zwischenablage.

\* \*\*Dark \& Light Mode + 7 Farbthemen:\*\* Wechsle live ohne Neustart zwischen \*\*Dark\*\* und \*\*Light\*\* Mode, 7 Akzentfarben (`purple`, `green`, `red`, `pink`, `white`, `blue`, `dark-blue`) sowie \*\*Deutsch\*\* und \*\*Englisch\*\*.

\* \*\*Ausklappbare Erweiterte Einstellungen \& Splash-Screen:\*\* Hält das Einstellungsmenü übersichtlich und lässt dich zwischen zufälligem oder festem Startbild aus `assets/` wählen.



\---



\## 🚀 Installation \& Start



1\. \*\*Python 3.10+ installieren\*\* (unter Windows bei der Installation unbedingt \*Add Python to PATH\* anhaken).

2\. Abhängigkeiten installieren:

&#x20;  ```bash

&#x20;  pip install -r requirements.txt

&#x20;  ```

3\. Programm starten:

&#x20;  \* \*\*Windows (ohne Installation):\*\* Einfach die fertige `MC Mod \& Pack Manager.exe` aus den GitHub-Releases starten.

&#x20;  \* \*\*Windows (Quellcode):\*\* Doppelklick auf `main.pyw`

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

├── main.pyw             # Hauptprogramm \& Benutzeroberfläche

├── requirements.txt     # Benötigte Python-Pakete

└── README.md            # Projektdokumentation

```



