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

## Lizenz

**MIT © 2026 BoduareLabs** — vollständiger Text in [`LICENSE`](LICENSE).










<p align="center">BoduareLabs ©</p>
