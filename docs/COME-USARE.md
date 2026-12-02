# Come usare AgenteLocale (sul Mac)

Serve: macOS 10.15+, Python 3.8+ (python.org), una chiave LLM, un token GitHub.

## 1. Chiavi LLM (il "cervello")

Provider supportati: **Anthropic** Messages API o qualsiasi endpoint
**OpenAI-compatibile** (`provider` + `base_url` in config).

```bash
export AGENTE_LLM_KEY="sk-ant-..."        # oppure chiave OpenAI-compatibile
```

Alternativa senza variabili (consigliata): portachiavi macOS, una volta sola:

```bash
security add-generic-password -a "api-key" -s "agente-llm" -w
security add-generic-password -a "token" -s "agente-github" -w
```

## 2. Token GitHub (le "mani")

Su GitHub → Settings → Developer settings → **Fine-grained tokens**:
scope minimo **Contents: Read and write**, accesso solo alle repo che userai,
scadenza corta (es. 7–30 giorni), revoca quando non serve più.

```bash
export AGENTE_GITHUB_TOKEN="github_pat_..."
```

## 3. Configura i permessi

```bash
cp config-esempio.json config.json
```

Metti le tue repo in `repo_consentite` (lista chiusa: le altre sono bloccate),
scegli `model`, `conferma_push: true` (consigliato). Dettagli in `PERMESSI.md`.

## 4. Lancia

```bash
python3 agente.py "leggi il README di xil686344-cpu/DICTATOR e dimmi cosa manca"
python3 agente.py "aggiungi lo screen docs/x.png sotto il titolo del README di owner/repo" --si
python3 agente.py "controlla che i sorgenti compilino" --solo-leggi
```

Ogni corsa salva il trascritto in `logs/agente-DATA.log`.
Il lavoro locale avviene in `lavoro/` (mai fuori: i percorsi sono confinati).

## Cervello locale (offline)

```bash
bash scripts/download-modello.sh 7b
bash scripts/avvia-cervello.sh 7b     # server su 127.0.0.1:8080
cp config-esempio-locale.json config.json
python3 agente.py "elenca i file del workspace" --si
```

Tutti i dettagli (modelli, limiti su Intel, ritorno al cloud) in
`docs/CERVELLO-LOCALE.md`. Le skills erano già locali; così lo è anche il cervello.
