# AgenteLocale

![AgenteLocale al lavoro nel terminale](docs/screenshot-cli.png)

Agente AI locale per macOS: gli scrivi l'obiettivo in italiano e lui esegue —
legge e modifica file, lancia comandi di terminale e pubblica su GitHub via API.
Tu decidi i permessi: quali repo può toccare, quali comandi può lanciare,
e se deve chiedere conferma prima di ogni push. Solo stdlib Python 3.8,
gira su **Catalina (10.15)** in poi. Firmato BoduareLabs.

Il ragionamento è affidato a un LLM via API (Anthropic o OpenAI-compatibile,
con la tua chiave) **oppure al cervello locale 100% offline**
(`docs/CERVELLO-LOCALE.md`: llama.cpp + Qwen2.5-Coder sul tuo Mac);
le operazioni GitHub a un token fine-grained con i tuoi
permessi. Niente telemetria: il lavoro resta sul tuo disco.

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
