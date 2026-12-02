#!/bin/bash
# Avvia il cervello locale: llama-server su 127.0.0.1:8080 col modello scaricato.
# Uso: bash scripts/download-modello.sh [3b|7b]  &&  bash scripts/avvia-cervello.sh [3b|7b]
# Poi: cp config-esempio-locale.json config.json && python3 agente.py "..."
set -e
TAG="${1:-7b}"
MODEL="$HOME/Library/Application Support/AgenteLocale/models/Qwen2.5-Coder-${TAG^^}-Instruct-Q4_K_M.gguf"
[ -f "$MODEL" ] || { echo "Manca il modello: lancia prima scripts/download-modello.sh $TAG"; exit 1; }
BIN=""
for c in vendor/llama.cpp/build/bin/llama-server vendor/llama.cpp/build/bin/server /usr/local/bin/llama-server /opt/homebrew/bin/llama-server; do
  [ -x "$c" ] && BIN="$c" && break
done
if [ -z "$BIN" ]; then
  echo "llama.cpp non trovato: compilo (serve Xcode/CLT, qualche minuto)..."
  [ -d vendor/llama.cpp ] || git clone https://github.com/ggerganov/llama.cpp vendor/llama.cpp
  (cd vendor/llama.cpp && make -j"$(sysctl -n hw.ncpu)" llama-server) || (cd vendor/llama.cpp && make -j"$(sysctl -n hw.ncpu)" server)
  for c in vendor/llama.cpp/build/bin/llama-server vendor/llama.cpp/build/bin/server; do
    [ -x "$c" ] && BIN="$c" && break
  done
fi
[ -n "$BIN" ] || { echo "Compilazione fallita: vedi docs/CERVELLO-LOCALE.md"; exit 1; }
echo "Avvio $BIN su 127.0.0.1:8080 ..."
exec "$BIN" -m "$MODEL" -c 8192 --port 8080 --host 127.0.0.1
