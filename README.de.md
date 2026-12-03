🇬🇧 [English](README.md) · 🇮🇹 [Italiano](README.it.md) · 🇪🇸 [Español](README.es.md) · 🇫🇷 [Français](README.fr.md) · 🇩🇪 **Deutsch**

# AgenteLocale

![AgenteLocale bei der Arbeit im Terminal](docs/screenshot-cli-de.png)

![demo](docs/demo.gif)

Lokaler KI-Agent für macOS: Du schreibst ihm das Ziel in einfachen Worten und er führt aus —
liest und bearbeitet Dateien, führt Terminalbefehle aus und veröffentlicht via API auf GitHub.
Du bestimmst die Berechtigungen: welche Repos er anfassen darf, welche Befehle er starten darf
und ob er vor jedem Push um Bestätigung fragen muss. Nur Python-3.8-Stdlib,
läuft ab **Catalina (10.15)**. BoduareLabs ©.

Das Schlussfolgern läuft **zuerst lokal** (llama.cpp, Ollama oder LM Studio
auf deinem Mac, siehe `docs/CERVELLO-LOCALE.md`) oder über eine externe API
(Anthropic oder OpenAI-kompatibel, mit deinem Schlüssel);
GitHub-Vorgänge nutzen ein fine-grained Token mit deinen
Berechtigungen. Keine Telemetrie: Die Arbeit bleibt auf deiner Festplatte.

## Schnellstart

```bash
bash setup.sh
export AGENTE_LLM_KEY="..." AGENTE_GITHUB_TOKEN="..."
cp config-esempio.json config.json   # aktiviere deine Repos in repo_consentite
python3 agente.py "lies das README von owner/repo und sag mir, was fehlt"
```

Details in `docs/COME-USARE.md` (derzeit auf Italienisch). Berechtigungen in `docs/PERMESSI.md`.

## Struktur

```
agente.py            CLI: Ziel → Schleife → Logs in logs/
core/loop.py        ReAct-Zyklus (denkt → json-Werkzeug → Ergebnis → …)
core/llm.py         Anthropic / OpenAI-kompatibel via urllib, ohne Abhängigkeiten
core/tools.py       Dateien auf Workspace beschränkt, Shell mit Allowlist, GitHub-API
core/config.py      config.json + env + macOS-Schlüsselbund (security)
config-esempio.json  Modell, repo_consentite, Bestätigungen, Limits
docs/               Nutzung, Berechtigungen, Architektur, Screenshot
```

## Monterey auf Mac Pro 2013 (Trashcan): TIPPS und WORKAROUNDS

Gedacht für diesen Mac: **Mac Pro 2013 (MacPro6,1, Trashcan) — 6-Kern-Xeon, 64 GB RAM, doppelte AMD FirePro D500 — mit macOS Monterey (12.x)**, dem letzten offiziellen macOS für dieses Gerät. Catalina wird weiterhin unterstützt: unten zusätzliche Hinweise für Monterey.

- **Richtiges Python**: 64-Bit-Intel-Python 3.11/3.12 von python.org installieren (WEDER System-Python NOCH ARM-Builds). Test: `python3 -c "import tkinter; print('ok')"`.
- **Start**: `python3 agente.py "leggi il README di owner/repo e dimmi cosa manca"` im Terminal. Bleibt das Fenster weiß, im Terminal neu starten, um den Fehler zu lesen.
- **Lokale KI auf CPU**: Die D500 beschleunigen keine Modelle — alles läuft auf der 6-Kern-CPU. Mit 64 GB bleiben Browser + Modell offen: 7B-Modelle (`ollama pull qwen2.5-coder:7b`); die erste Antwort ist langsam, das ist normal.
- **Rechte**: Beim ersten Start ggf. Mikrofon/Vollzugriff in Systemeinstellungen → Datenschutz & Sicherheit erlauben.
- **WORKAROUND für `.command`**: GitHub-Dateien verlieren das Ausführungsrecht → `chmod +x *.command` vor dem Doppelklick.

## Lizenz

**MIT © 2026 BoduareLabs** — vollständiger Text in [`LICENSE`](LICENSE).










<p align="center">BoduareLabs ©</p>
