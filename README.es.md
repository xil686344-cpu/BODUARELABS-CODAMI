🇬🇧 [English](README.md) · 🇮🇹 [Italiano](README.it.md) · 🇪🇸 **Español** · 🇫🇷 [Français](README.fr.md) · 🇩🇪 [Deutsch](README.de.md)

# AgenteLocale

![AgenteLocale trabajando en la terminal](docs/screenshot-cli-es.png)

![demo](docs/demo.gif)

Agente IA local para macOS: le escribes el objetivo en palabras normales y él ejecuta —
lee y edita archivos, lanza comandos de terminal y publica en GitHub vía API.
Tú decides los permisos: qué repos puede tocar, qué comandos puede lanzar
y si debe pedir confirmación antes de cada push. Solo stdlib de Python 3.8,
funciona en **Catalina (10.15)** y posteriores. BoduareLabs ©.

El razonamiento va **primero en local** (llama.cpp, Ollama o LM Studio
en tu Mac, ver `docs/CERVELLO-LOCALE.md`) o vía API externa
(Anthropic u OpenAI-compatible, con tu clave);
las operaciones de GitHub usan un token fine-grained con tus
permisos. Sin telemetría: el trabajo queda en tu disco.

## Inicio rápido

```bash
bash setup.sh
export AGENTE_LLM_KEY="..." AGENTE_GITHUB_TOKEN="..."
cp config-esempio.json config.json   # habilita tus repos en repo_consentite
python3 agente.py "lee el README de owner/repo y dime qué falta"
```

Detalles en `docs/COME-USARE.md` (actualmente en italiano). Permisos en `docs/PERMESSI.md`.

## Estructura

```
agente.py            CLI: objetivo → bucle → logs en logs/
core/loop.py        ciclo ReAct (piensa → herramienta json → resultado → …)
core/llm.py         Anthropic / OpenAI-compatible vía urllib, sin dependencias
core/tools.py       archivos confinados al workspace, shell con allowlist, API de GitHub
core/config.py      config.json + env + llavero de macOS (security)
config-esempio.json  modelo, repo_consentite, confirmaciones, límites
docs/               uso, permisos, arquitectura, captura
```

## Licencia

**MIT © 2026 BoduareLabs** — texto completo en [`LICENSE`](LICENSE).










<p align="center">BoduareLabs ©</p>
