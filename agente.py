# AgenteLocale — © 2026 BoduareLabs — Licenza MIT (vedi LICENSE)
#!/usr/bin/env python3
"""Agente locale stile "quello della chat": scrivi l'obiettivo in italiano,
lui legge/scrive file, lancia comandi e pusha su GitHub (con permessi).

Uso:
  export AGENTE_LLM_KEY="..."            # o portachiavi: vedi docs/COME-USARE.md
  export AGENTE_GITHUB_TOKEN="..."       # o portachiavi
  cp config-esempio.json config.json     # poi abilita le tue repo
  python3 agente.py "metti lo screen sotto il titolo nel README di owner/repo"
"""
import argparse
import datetime
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from core import config, loop


def main():
    ap = argparse.ArgumentParser(description="AgenteLocale — agente sul tuo Mac")
    ap.add_argument("obiettivo", help="cosa deve fare, in italiano")
    ap.add_argument("--config", default="config.json")
    ap.add_argument("--max-passi", type=int, default=None)
    ap.add_argument("--si", action="store_true",
                    help="non chiedere conferme (push/shell)")
    ap.add_argument("--solo-leggi", action="store_true",
                    help="modalità lettura: niente scritture né push")
    a = ap.parse_args()

    cfg = config.load(a.config if os.path.exists(a.config)
                      else "config-esempio.json")
    if a.max_passi:
        cfg["max_passi"] = a.max_passi
    if a.si:
        cfg["_skip_confirm"] = True
    if a.solo_leggi:
        cfg["solo_leggi"] = True
    cfg["_llm_key"] = config.llm_key(cfg)
    cfg["_github_token"] = config.github_token(cfg)
    if not cfg["_llm_key"]:
        sys.exit("ERRORE: manca la chiave LLM (AGENTE_LLM_KEY o portachiavi). "
                 "Vedi docs/COME-USARE.md")
    if not cfg["_github_token"]:
        print("Avviso: senza AGENTE_GITHUB_TOKEN i push su GitHub falliranno.")

    ts = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
    with open("logs/agente-%s.log" % ts, "w", encoding="utf-8") as logf:
        logf.write("obiettivo: %s\nconfig: %s\n" % (a.obiettivo, cfg))
        print(loop.run(cfg, a.obiettivo, logf))


if __name__ == "__main__":
    main()
