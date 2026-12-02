# AgenteLocale — © 2026 BoduareLabs — Licenza MIT (vedi LICENSE)
"""Attrezzi dell'agente: file locali (confinati nel workspace), shell con
allowlist, GitHub Contents API (leggi/crea/aggiorna/elimina)."""
import base64
import json
import os
import subprocess
import urllib.request

API = "https://api.github.com"


def _dentro(workspace, path):
    p = os.path.abspath(os.path.join(workspace, path))
    if os.path.commonpath([workspace, p]) != workspace:
        raise ValueError("fuori dal workspace: %s" % path)
    return p


def _gh(cfg, method, url, body=None):
    token = cfg.get("_github_token", "")
    if not token:
        raise RuntimeError("manca il token GitHub (AGENTE_GITHUB_TOKEN o portachiavi)")
    data = json.dumps(body).encode("utf-8") if body is not None else None
    req = urllib.request.Request(
        url, data=data, method=method,
        headers={"Accept": "application/vnd.github+json",
                 "Authorization": "Bearer " + token})
    with urllib.request.urlopen(req, timeout=60) as r:
        raw = r.read().decode("utf-8")
        return json.loads(raw) if raw else {}


def _repo_ok(cfg, repo):
    ok = cfg["repo_consentite"]
    if ok and repo not in ok:
        raise ValueError("repo non consentita: %s (vedi repo_consentite)" % repo)


def leggi_file(cfg, path):
    with open(_dentro(cfg["workspace"], path), encoding="utf-8") as f:
        return f.read()


def scrivi_file(cfg, path, content):
    if cfg["solo_leggi"]:
        raise RuntimeError("solo_leggi attivo: scrittura bloccata")
    p = _dentro(cfg["workspace"], path)
    os.makedirs(os.path.dirname(p) or cfg["workspace"], exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        f.write(content)
    return "scritto %s (%d caratteri)" % (path, len(content))


def modifica_file(cfg, path, old, new):
    if cfg["solo_leggi"]:
        raise RuntimeError("solo_leggi attivo: modifica bloccata")
    p = _dentro(cfg["workspace"], path)
    with open(p, encoding="utf-8") as f:
        t = f.read()
    if old not in t:
        raise ValueError("testo non trovato in %s" % path)
    with open(p, "w", encoding="utf-8") as f:
        f.write(t.replace(old, new, 1))
    return "modificato %s" % path


def lista_dir(cfg, path="."):
    p = _dentro(cfg["workspace"], path)
    return "\n".join(sorted(os.listdir(p)))


def esegui_shell(cfg, cmd, timeout=120):
    if cfg["solo_leggi"]:
        raise RuntimeError("solo_leggi attivo: shell bloccata")
    if not cfg["shell_consentita"]:
        raise RuntimeError("shell disabilitata in config")
    if not any(cmd.startswith(p) for p in cfg["comandi_consentiti"]):
        raise ValueError("comando non consentito: %s" % cmd.split()[0])
    r = subprocess.run(cmd, shell=True, capture_output=True, text=True,
                       timeout=timeout, cwd=cfg["workspace"])
    out = (r.stdout + r.stderr)[-4000:]
    return "exit=%d\n%s" % (r.returncode, out)


def github_leggi(cfg, repo, path, ref="main"):
    _repo_ok(cfg, repo)
    j = _gh(cfg, "GET", "%s/repos/%s/contents/%s?ref=%s" % (API, repo, path, ref))
    if j.get("type") == "file" and j.get("encoding") == "base64":
        raw = base64.b64decode(j["content"]).decode("utf-8", "replace")
        return "sha=%s\nsize=%s\n---\n%s" % (j["sha"], j.get("size"), raw[:8000])
    if isinstance(j, list):
        return "\n".join("%s %s" % (e.get("type"), e.get("path")) for e in j)
    return json.dumps(j, ensure_ascii=False)[:2000]


def github_scrivi(cfg, repo, path, content, message):
    _repo_ok(cfg, repo)
    if cfg["solo_leggi"]:
        raise RuntimeError("solo_leggi attivo: push bloccato")
    b64 = base64.b64encode(content.encode("utf-8")).decode()
    body = {"message": message, "content": b64, "branch": "main"}
    try:
        cur = _gh(cfg, "GET", "%s/repos/%s/contents/%s?ref=main" % (API, repo, path))
        if isinstance(cur, dict) and cur.get("sha"):
            body["sha"] = cur["sha"]
    except Exception:
        pass  # file nuovo
    j = _gh(cfg, "PUT", "%s/repos/%s/contents/%s" % (API, repo, path), body)
    c = (j.get("commit") or {}).get("sha", "?")[:7]
    return "push ok (%s) commit %s" % (path, c)


def github_elimina(cfg, repo, path, message):
    _repo_ok(cfg, repo)
    if cfg["solo_leggi"]:
        raise RuntimeError("solo_leggi attivo: eliminazione bloccata")
    cur = _gh(cfg, "GET", "%s/repos/%s/contents/%s?ref=main" % (API, repo, path))
    _gh(cfg, "DELETE", "%s/repos/%s/contents/%s" % (API, repo, path),
        {"message": message, "sha": cur["sha"], "branch": "main"})
    return "eliminato %s" % path


TOOLS = {
    "leggi_file":   (leggi_file,   "leggi un file del workspace {path}"),
    "scrivi_file":  (scrivi_file,  "scrivi/crea un file {path, content}"),
    "modifica_file": (modifica_file, "sostituisci prima occorrenza {path, old, new}"),
    "lista_dir":    (lista_dir,    "elenca cartella {path?}"),
    "esegui_shell": (esegui_shell, "comando allowlist {cmd, timeout?}"),
    "github_leggi": (github_leggi, "leggi file/cartella repo {repo, path, ref?}"),
    "github_scrivi": (github_scrivi, "crea/aggiorna file repo {repo, path, content, message}"),
    "github_elimina": (github_elimina, "elimina file repo {repo, path, message}"),
}
