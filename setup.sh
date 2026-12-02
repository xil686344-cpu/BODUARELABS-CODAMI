#!/bin/bash
# Controllo ambiente per AgenteLocale (macOS 10.15+, Python 3.8+).
set -e
python3 --version
python3 -c "import sys; assert sys.version_info >= (3, 8), 'serve Python 3.8+'"
mkdir -p lavoro logs
[ -f config.json ] || cp config-esempio.json config.json
echo "OK: Python ok, cartelle lavoro/ logs/ pronte, config.json presente."
echo "Poi: export AGENTE_LLM_KEY / AGENTE_GITHUB_TOKEN (vedi docs/COME-USARE.md)"
