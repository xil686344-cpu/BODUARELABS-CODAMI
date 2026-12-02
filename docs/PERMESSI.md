# Permessi: cosa può fare l'agente (e cosa no)

Tutto passa da `config.json`. Default prudenti: si allarga solo ciò che serve.

## 1. Chiavi (mai nel repo)

- `AGENTE_LLM_KEY`, `AGENTE_GITHUB_TOKEN` da ambiente **o** portachiavi
  (`security ... -s "agente-llm" / "agente-github"`).
- Mai scritte in file, log o commit. `.gitignore` esclude `config.json`.

## 2. Repo consentite (lista chiusa)

`repo_consentite: ["owner/repo", ...]` — ogni `github_*` verso altre repo
viene rifiutato. Lista vuota `[]` = **tutte bloccate** (solo locale).

## 3. Shell con allowlist

- `shell_consentita: false` = niente comandi.
- `comandi_consentiti`: prefissi ammessi (`"git "`, `"python3 "`, ...).
  Tutto il resto è rifiutato prima dell'esecuzione; timeout 120 s;
  esecuzione solo dentro il workspace.

## 4. Conferme umane

- `conferma_push: true` → prima di ogni scrittura/eliminazione su GitHub
  chiede `s/N` (bypass con `--si` solo se sai cosa fai).
- `conferma_shell: true` → chiede prima di ogni comando.
- `--solo_leggi` → modalità ispezione: niente scritture, niente shell, niente push.

## 5. Token GitHub: minimi e revoca

Fine-grained, **solo Contents: Read and write**, solo repo in uso,
scadenza breve. A fine lavoro: GitHub → Settings → Tokens → **Revoke**.
Il token non scade da solo? Metti sempre una scadenza (7–30 giorni).

## 6. Confinamento file

`leggi/scrivi/modifica/lista/esegui` operano **solo dentro `workspace/`**:
i percorsi `../` che escono vengono rifiutati.
