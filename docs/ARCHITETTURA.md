# Architettura

```
obiettivo → loop ReAct (max_passi) → LLM → ```json {tool, args} → esegui → risultato → …
```

- `agente.py`: CLI (argparse), carica config, chiavi, avvia il loop, log in `logs/`.
- `core/config.py`: default + `config.json` + env + portachiavi (`security`).
- `core/llm.py`: solo `urllib`. Anthropic Messages API o OpenAI-compatibile
  (`provider`, `base_url`, `model`, `max_tokens_risposta`).
- `core/tools.py`: 8 attrezzi. File confinati nel workspace (`commonpath`);
  shell con allowlist di prefissi; GitHub Contents API (GET/PUT/DELETE,
  base64, sha per gli update) con allowlist di repo.
- `core/loop.py`: prompt di sistema con descrizione attrezzi; estrae l'ultimo
  blocco ```json; gate di conferma per push/shell; stop su RISPOSTA FINALE.

Niente dipendenze: solo stdlib Python 3.8 (json, urllib, subprocess, base64,
argparse). Niente rete tranne LLM + api.github.com. Niente telemetria.
