# AgenteLocale — © 2026 BoduareLabs — Licenza MIT (vedi LICENSE)
"""Configurazione: file JSON + variabili d'ambiente + portachiavi macOS."""
import json
import os
import subprocess

DEFAULTS = {
    "provider": "locale",  # locale | ollama | lmstudio | openai | anthropic | custom
    "base_url": "https://api.openai.com/v1",
    "model": "claude-sonnet-4-20250514",  # aggiorna al modello corrente
    "max_tokens_risposta": 2000,
    "max_passi": 30,
    "workspace": "./lavoro",
    "repo_consentite": [],
    "shell_consentita": True,
    "comandi_consentiti": ["git ", "ls ", "cat ", "python3 ", "bash ", "swift ",
                           "curl ", "gh ", "mkdir ", "cp ", "mv ", "echo "],
    "conferma_push": True,            # chiede sì/no prima di scrivere su GitHub
    "conferma_shell": False,
    "solo_leggi": False,              # True = niente scritture né shell né push
}


def load(path):
    cfg = dict(DEFAULTS)
    if path and os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            cfg.update(json.load(f))
    ws = os.path.abspath(cfg["workspace"])
    os.makedirs(ws, exist_ok=True)
    os.makedirs("logs", exist_ok=True)
    cfg["workspace"] = ws
    return cfg


def _keychain(service, account):
    try:
        out = subprocess.run(
            ["security", "find-generic-password", "-s", service,
             "-a", account, "-w"],
            capture_output=True, text=True, timeout=10)
        if out.returncode == 0:
            return out.stdout.strip()
    except Exception:
        pass
    return None


def llm_key(cfg):
    return (os.environ.get("AGENTE_LLM_KEY")
            or _keychain("agente-llm", "api-key"))


def github_token(cfg):
    return (os.environ.get("AGENTE_GITHUB_TOKEN")
            or _keychain("agente-github", "token"))
