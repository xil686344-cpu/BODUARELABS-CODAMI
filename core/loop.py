# AgenteLocale — © 2026 BoduareLabs — Licenza MIT (vedi LICENSE)
"""Ciclo ReAct: il modello ragiona, chiama un attrezzo in ```json, legge il
risultato e continua fino a RISPOSTA FINALE o max_passi."""
import json

from . import llm, tools

SYSTEM = """Sei AgenteLocale, un agente che lavora per l'utente sul suo Mac.
Hai questi attrezzi (uno per turno, in blocco ```json):
{"tool": "nome", "args": {...}}

Attrezzi:
%s

Regole:
- Ragiona brevemente, poi chiama UN attrezzo per volta.
- Prima leggi i file (locali o GitHub) e poi modificali; stringhe old esatte.
- Verifica ogni scrittura rileggendo il file.
- Niente segreti nei file o nei messaggi di commit.
- Quando hai finito, o se sei bloccato, rispondi con RISPOSTA FINALE: <resoconto>
  senza altri blocchi json.
- I percorsi locali sono dentro il workspace; le repo solo quelle consentite.
"""


def _estrai_json(testo):
    ini = testo.rfind("```json")
    if ini < 0:
        return None
    ini += len("```json")
    fine = testo.find("```", ini)
    try:
        return json.loads(testo[ini:fine])
    except Exception:
        return None


def _conferma(cfg, domanda):
    if cfg.get("_skip_confirm"):
        return True
    try:
        r = input("%s [s/N] " % domanda).strip().lower()
    except EOFError:
        return False
    return r in ("s", "si", "sì", "y", "yes")


def run(cfg, obiettivo, logf=None):
    desc = "\n".join("- %s: %s" % (n, d) for n, (_, d) in tools.TOOLS.items())
    system = SYSTEM % desc
    messages = [{"role": "user", "content": "Obiettivo: %s" % obiettivo}]
    passi, usati = 0, 0
    while passi < cfg["max_passi"]:
        passi += 1
        risposta = llm.chat(cfg, system, messages)
        usati += len(risposta) // 4
        print("--- passo %d ---\n%s" % (passi, risposta[:600]))
        if logf:
            logf.write("=== passo %d ===\n%s\n" % (passi, risposta))
        messages.append({"role": "assistant", "content": risposta})
        call = _estrai_json(risposta)
        if not call or "tool" not in call:
            if "RISPOSTA FINALE" in risposta:
                return "RISPOSTA FINALE:\n%s\n(passi=%d, ~token risposta=%d)" % (
                    risposta.strip(), passi, usati)
            # un solo tentativo di riformattazione (utile coi modelli locali piccoli)
            messages.append({"role": "user", "content":
                             "Formato non valido. Rispondi con UN solo blocco "
                             "```json {\"tool\": \"nome\", \"args\": {...}} "
                             "oppure con RISPOSTA FINALE: <resoconto>."})
            risposta2 = llm.chat(cfg, system, messages)
            usati += len(risposta2) // 4
            messages.append({"role": "assistant", "content": risposta2})
            call = _estrai_json(risposta2)
            if not call or "tool" not in call:
                return "RISPOSTA FINALE:\n%s\n(passi=%d, ~token risposta=%d)" % (
                    risposta2.strip(), passi, usati)
        nome, args = call["tool"], call.get("args", {})
        if nome not in tools.TOOLS:
            esito = "ERRORE: attrezzo sconosciuto: %s" % nome
        elif nome in ("github_scrivi", "github_elimina") and cfg["conferma_push"]:
            if _conferma(cfg, "Push su GitHub %s %s — confermi?"
                         % (args.get("repo"), args.get("path"))):
                esito = _chiama(cfg, nome, args)
            else:
                esito = "ANNULLATO dall'utente."
        elif nome == "esegui_shell" and cfg["conferma_shell"]:
            if _conferma(cfg, "Eseguo `%s` — confermi?" % args.get("cmd")):
                esito = _chiama(cfg, nome, args)
            else:
                esito = "ANNULLATO dall'utente."
        else:
            esito = _chiama(cfg, nome, args)
        print("-> %s" % esito[:400])
        if logf:
            logf.write("-> %s\n" % esito)
        messages.append({"role": "user", "content": "Risultato di %s:\n%s"
                        % (nome, esito)})
    return "STOP: max_passi=%d raggiunti. Ultimo stato sopra." % cfg["max_passi"]


def _chiama(cfg, nome, args):
    try:
        fn, _ = tools.TOOLS[nome]
        return str(fn(cfg, **args))
    except TypeError as e:
        return "ERRORE argomenti per %s: %s" % (nome, e)
    except Exception as e:
        return "ERRORE: %s" % e
