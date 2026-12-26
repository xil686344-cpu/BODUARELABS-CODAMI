🇬🇧 **English** · 🇮🇹 [Italiano](README.it.md) · 🇪🇸 [Español](README.es.md) · 🇫🇷 [Français](README.fr.md) · 🇩🇪 [Deutsch](README.de.md)

# AgenteLocale

![AgenteLocale at work in the terminal](docs/screenshot-cli-en.png)

![demo](docs/demo.gif)

Local AI agent for macOS: you write it the goal in plain words and it executes —
reads and edits files, runs terminal commands and publishes to GitHub via API.
You decide the permissions: which repos it may touch, which commands it may run,
and whether it must ask for confirmation before every push. Python 3.8 stdlib only,
runs on **Catalina (10.15)** and later. BoduareLabs ©.

Reasoning runs **local-first** (llama.cpp, Ollama or LM Studio
on your Mac, see `docs/CERVELLO-LOCALE.md`) or via an external API
(Anthropic or OpenAI-compatible, with your key);
GitHub operations use a fine-grained token with your
permissions. No telemetry: the work stays on your disk.

## Quick start

```bash
bash setup.sh
export AGENTE_LLM_KEY="..." AGENTE_GITHUB_TOKEN="..."
cp config-esempio.json config.json   # enable your repos in repo_consentite
python3 agente.py "read the README of owner/repo and tell me what's missing"
```

Details in `docs/COME-USARE.md` (currently in Italian). Permissions in `docs/PERMESSI.md`.

## Structure

```
agente.py            CLI: goal → loop → logs in logs/
core/loop.py        ReAct cycle (think → json tool → result → …)
core/llm.py         Anthropic / OpenAI-compatible via urllib, no dependencies
core/tools.py       files confined to the workspace, allowlisted shell, GitHub API
core/config.py      config.json + env + macOS keychain (security)
config-esempio.json  model, repo_consentite, confirmations, limits
docs/               usage, permissions, architecture, screenshot
```

## Monterey on Mac Pro 2013 (Trashcan): TIPS and WORKAROUNDS

Written for this Mac: **Mac Pro 2013 (MacPro6,1, Trashcan) — 6-core Xeon, 64 GB RAM, dual AMD FirePro D500 — running macOS Monterey (12.x)**, the last official macOS for this machine. Catalina is still supported: below are extra notes for Monterey.

- **Right Python**: install 64-bit Intel Python 3.11/3.12 from python.org (NOT system Python, NOT ARM builds). Test: `python3 -c "import tkinter; print('ok')"`.
- **Launch**: `python3 agente.py "leggi il README di owner/repo e dimmi cosa manca"` from Terminal. If the window stays blank, relaunch from Terminal to read the error.
- **Local AI on CPU**: the D500s don't accelerate models — everything runs on the 6-core CPU. With 64 GB keep browser + model open: use 7B models (`ollama pull qwen2.5-coder:7b`); the first answer is slow, that's normal.
- **Permissions**: on first launch allow Microphone/Full Disk Access in System Settings → Privacy & Security if requested.
- **WORKAROUND for `.command` files**: files from GitHub lose the exec bit → `chmod +x *.command` before double-clicking.

## License

**MIT © 2026 BoduareLabs** — full text in [`LICENSE`](LICENSE).










<p align="center">BoduareLabs ©</p>

## Linea base di pensiero — metodo "Ruoli, non contenitori" (2026-12-26)
Vedi `METODO-LINEA-BASE.md` nella root di questa repo (testo completo, 8 fasi).
Attivala con: "applica la linea base" / "brainstorming vero" / "non e' il massimo".
Regola: classifica prima i vincoli (H hard / E engineering / C convenzionale / I ignoto), separa i ruoli dai contenitori, prototipo minimo con soglia scritta prima. Ogni "impossibile" va datato: "impossibile con [strumenti] al [data]".
