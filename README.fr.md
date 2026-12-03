🇬🇧 [English](README.md) · 🇮🇹 [Italiano](README.it.md) · 🇪🇸 [Español](README.es.md) · 🇫🇷 **Français** · 🇩🇪 [Deutsch](README.de.md)

# AgenteLocale

![AgenteLocale au travail dans le terminal](docs/screenshot-cli-fr.png)

![demo](docs/demo.gif)

Agent IA local pour macOS : vous lui écrivez l'objectif en mots simples et il exécute —
lit et modifie des fichiers, lance des commandes de terminal et publie sur GitHub via API.
Vous décidez des permissions : quels repos il peut toucher, quelles commandes il peut lancer,
et s'il doit demander confirmation avant chaque push. Stdlib Python 3.8 uniquement,
fonctionne sur **Catalina (10.15)** et versions suivantes. BoduareLabs ©.

Le raisonnement tourne **d'abord en local** (llama.cpp, Ollama ou LM Studio
sur votre Mac, voir `docs/CERVELLO-LOCALE.md`) ou via une API externe
(Anthropic ou OpenAI-compatible, avec votre clé) ;
les opérations GitHub utilisent un token fine-grained avec vos
permissions. Pas de télémétrie : le travail reste sur votre disque.

## Démarrage rapide

```bash
bash setup.sh
export AGENTE_LLM_KEY="..." AGENTE_GITHUB_TOKEN="..."
cp config-esempio.json config.json   # activez vos repos dans repo_consentite
python3 agente.py "lis le README de owner/repo et dis-moi ce qui manque"
```

Détails dans `docs/COME-USARE.md` (actuellement en italien). Permissions dans `docs/PERMESSI.md`.

## Structure

```
agente.py            CLI : objectif → boucle → logs dans logs/
core/loop.py        cycle ReAct (réfléchit → outil json → résultat → …)
core/llm.py         Anthropic / OpenAI-compatible via urllib, sans dépendances
core/tools.py       fichiers confinés au workspace, shell avec allowlist, API GitHub
core/config.py      config.json + env + trousseau macOS (security)
config-esempio.json  modèle, repo_consentite, confirmations, limites
docs/               usage, permissions, architecture, capture
```

## Licence

**MIT © 2026 BoduareLabs** — texte complet dans [`LICENSE`](LICENSE).










<p align="center">BoduareLabs ©</p>
