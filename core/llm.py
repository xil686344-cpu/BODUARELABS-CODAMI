# AgenteLocale — © 2026 BoduareLabs — Licenza MIT (vedi LICENSE)
"""Chiamate LLM via stdlib (urllib).
Gestori locali prima di tutto (locale=Ollama/llama.cpp/LM Studio parlano
tutti OpenAI-compatibile), poi cloud: solo Anthropic ha API propria.
"""
import json
import urllib.request

MANAGERS = {
    # locali: 100% sul tuo Mac, niente chiave
    "locale":   {"base": "http://127.0.0.1:8080",     "timeout": 600},
    "ollama":   {"base": "http://127.0.0.1:11434/v1", "timeout": 600},
    "lmstudio": {"base": "http://127.0.0.1:1234/v1",  "timeout": 600},
    # esterni: servono chiave + rete (permessi a parte, vedi PERMESSI.md)
    "openai":   {"base": "https://api.openai.com/v1", "timeout": 180},
    "custom":   {"base": None, "timeout": 180},  # base_url libero in config
}


def _post(url, body, headers, timeout=180):
    req = urllib.request.Request(
        url, data=json.dumps(body).encode("utf-8"),
        headers={"Content-Type": "application/json", **headers},
        method="POST")
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.load(r)


def _openai_compat(base, key, model, system, messages, max_tokens, timeout):
    msgs = [{"role": "system", "content": system}] + messages
    j = _post(base.rstrip("/") + "/chat/completions",
              {"model": model, "messages": msgs,
               "max_tokens": max_tokens, "temperature": 0.2},
              {"Authorization": "Bearer " + key}, timeout=timeout)
    ch = (j.get("choices") or [{}])[0].get("message", {})
    return ch.get("content", "")


def chat(cfg, system, messages):
    """messages = [{"role": "user"|"assistant", "content": "..."}]. Ritorna testo."""
    provider = cfg.get("provider", "locale")
    if provider == "anthropic":
        key = cfg.get("_llm_key", "")
        if not key:
            raise RuntimeError("manca AGENTE_LLM_KEY per il provider anthropic")
        j = _post("https://api.anthropic.com/v1/messages",
                  {"model": cfg["model"], "max_tokens": cfg["max_tokens_risposta"],
                   "system": system, "messages": messages},
                  {"x-api-key": key, "anthropic-version": "2023-06-01"})
        return "".join(b.get("text", "") for b in j.get("content", [])
                       if b.get("type") == "text")
    if provider not in MANAGERS:
        raise ValueError("provider sconosciuto: %s (usa: %s)"
                         % (provider, ", ".join(["anthropic"] + list(MANAGERS))))
    m = MANAGERS[provider]
    base = m["base"] or cfg.get("base_url", "")
    if not base:
        raise RuntimeError("provider custom senza base_url in config")
    if provider in ("locale", "ollama", "lmstudio"):
        key = "locale"  # ignorata dai gestori locali
    else:
        key = cfg.get("_llm_key", "")
        if not key:
            raise RuntimeError("manca AGENTE_LLM_KEY per il provider %s" % provider)
    return _openai_compat(base, key, cfg["model"], system, messages,
                           cfg["max_tokens_risposta"], m["timeout"])
