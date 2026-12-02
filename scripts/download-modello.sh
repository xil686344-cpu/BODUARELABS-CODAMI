#!/bin/bash
# Scarica un modello GGUF per il cervello locale. Uso: bash scripts/download-modello.sh [3b|7b]
# 3b ~2 GB veloce ma debole · 7b ~4.7 GB equilibrio consigliato (lento su Intel, ma ragiona)
set -e
TAG="${1:-7b}"
DST="$HOME/Library/Application Support/AgenteLocale/models"
mkdir -p "$DST"
if [ "$TAG" = "3b" ]; then
  F="Qwen2.5-Coder-3B-Instruct-Q4_K_M.gguf"
else
  F="Qwen2.5-Coder-7B-Instruct-Q4_K_M.gguf"
  TAG="7b"
fi
URL="https://huggingface.co/bartowski/Qwen2.5-Coder-${TAG^^}-Instruct-GGUF/resolve/main/$F"
echo "Scarico $F ..."
curl -L --progress-bar -o "$DST/$F" "$URL"
echo "OK: $DST/$F"
