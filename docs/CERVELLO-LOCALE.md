# Cervello locale (100% offline, tranne i push GitHub che scegli tu)

Le "skills" (leggere/scrivere file, shell, GitHub) sono **già locali**.
col provider `locale` anche il ragionamento gira sul tuo Mac via llama.cpp.

## Setup (una volta)

```bash
bash scripts/download-modello.sh 7b   # ~4.7 GB in ~/Library/Application Support/AgenteLocale/models/
bash scripts/avvia-cervello.sh 7b     # server su 127.0.0.1:8080 (lascia aperto il terminale)
cp config-esempio-locale.json config.json
python3 agente.py "elenca i file del workspace e descrivili" --si
```

## Modelli

| Tag | File | Peso | Su Intel Catalina |
|---|---|---|---|
| `3b` | Qwen2.5-Coder-3B Q4_K_M | ~2 GB | veloce, ma debole: solo compiti piccoli |
| `7b` | Qwen2.5-Coder-7B Q4_K_M | ~4.7 GB | **consigliato**: lento (~5-10 tok/s) ma ragiona |

14B+ sconsigliati su Intel: troppo lenti per un ciclo ReAct.

## Regole d'oro col cervello locale

- Compiti **piccoli**, uno alla volta; `max_passi: 10-15`, risposte corte.
- Il loop chiede da solo la riformattazione se il modello non usa il json.
- Niente visione: non può "vedere" immagini, solo testo.
- Se un modello sbaglia formato spesso, passa al 7b o torna al cloud per i task grossi
  (`provider: anthropic`, config normale): i due modi convivono, cambi solo config.

## Torna al cloud quando vuoi

```bash
cp config-esempio.json config.json   # provider anthropic/openai
export AGENTE_LLM_KEY="..."
```
