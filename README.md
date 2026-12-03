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

## License

**MIT © 2026 BoduareLabs** — full text in [`LICENSE`](LICENSE).










<p align="center">BoduareLabs ©</p>
