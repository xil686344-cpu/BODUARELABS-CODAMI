# AgenteLocale — © 2026 BoduareLabs — Licenza MIT (vedi LICENSE)
"""Chiamate LLM via stdlib (urllib): Anthropic Messages API o OpenAI-compatibile."""
import json
import urllib.request


def _post(url, body, headers, timeout=180):
    req = urllib.request.Request(
        url, data=json.dumps(body).encode("utf-8"),
        headers={"Content-Type": "application/json", **headers},
        method="POST")
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.load(r)


def chat(cfg, system, messages):
    """messages = [{"role": "user"|"assistant", "content": "..."}]. Ritorna testo."""
    provider = cfg["provider"]
    key = cfg.get("_llm_key", "")
    if provider == "anthropic":
        j = _post("https://api.anthropic.com/v1/messages",
                  {"model": cfg["model"], "max_tokens": cfg["max_tokens_risposta"],
                   "system": system, "messages": messages},
                  {"x-api-key": key, "anthropic-version": "2023-06-01"})
        return "".join(b.get("text", "") for b in j.get("content", [])
                       if b.get("type") == "text")
    # openai o compatibile (es. server locali OpenAI-style, altri provider)
    msgs = [{"role": "system", "content": system}] + messages
    j = _post(cfg["base_url"].rstrip("/") + "/chat/completions",
              {"model": cfg["model"], "messages": msgs,
               "max_tokens": cfg["max_tokens_risposta"], "temperature": 0.2},
              {"Authorization": "Bearer " + key})
    ch = (j.get("choices") or [{}])[0].get("message", {})
    return ch.get("content", "")
