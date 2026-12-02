#!/bin/bash
# Verifica Ollama + scarica un modello coder. Uso: bash scripts/prova-ollama.sh [qwen2.5-coder:7b]
# NOTA: l'app Ollama richiede macOS 11+. Su Catalina (10.15) usa invece
# scripts/avvia-cervello.sh con llama.cpp, poi provider "locale" in config.
set -e
MODEL="${1:-qwen2.5-coder:7b}"
command -v ollama >/dev/null || { echo "Ollama non installato: https://ollama.com (serve macOS 11+)"; exit 1; }
curl -s --max-time 3 http://127.0.0.1:11434/ >/dev/null 2>&1 || { ollama serve >/dev/null 2>&1 & sleep 3; }
ollama pull "$MODEL"
echo "OK. In config.json: provider=ollama, model=$MODEL (niente chiave LLM)."
