# AgenteLocale

![AgenteLocale al lavoro nel terminale](docs/screenshot-cli.png)

Agente locale per macOS che fa quello che faccio io in chat: gli scrivi
l'obiettivo in italiano, lui legge/scrive file, lancia comandi e **carica
su GitHub via API** — con permessi configurabili. Solo stdlib Python 3.8,
gira su **Catalina (10.15)** in poi. Firmato BoduareLabs.

Il "cervello" è un LLM via API (Anthropic o OpenAI-compatibile, tua chiave);
le "mani" sono un token GitHub fine-grained (tuoi permessi). Niente telemetria.

## Avvio rapido

```bash
bash setup.sh
export AGENTE_LLM_KEY="..." AGENTE_GITHUB_TOKEN="..."
cp config-esempio.json config.json   # abilita le tue repo in repo_consentite
python3 agente.py "leggi il README di owner/repo e dimmi cosa manca"
```

Dettagli in `docs/COME-USARE.md`. Permessi in `docs/PERMESSI.md`.

## Struttura

```
agente.py            CLI: obiettivo → loop → log in logs/
core/loop.py        ciclo ReAct (pensa → attrezzo json → risultato → …)
core/llm.py         Anthropic / OpenAI-compatibile via urllib, niente dipendenze
core/tools.py       file confinati nel workspace, shell con allowlist, GitHub API
core/config.py      config.json + env + portachiavi macOS (security)
config-esempio.json  modello, repo_consentite, conferme, limiti
docs/               uso, permessi, architettura, screenshot
```

## Licenza

**MIT © 2026 BoduareLabs** — testo completo in [`LICENSE`](LICENSE).
