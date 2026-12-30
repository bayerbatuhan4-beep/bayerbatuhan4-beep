#!/usr/bin/env bash
set -euo pipefail
ollama serve &
SERVER_PID=$!
trap 'kill "$SERVER_PID" 2>/dev/null || true' EXIT
python - <<'PY'
import time, urllib.request
for i in range(90):
    try:
        with urllib.request.urlopen("http://127.0.0.1:11434/api/tags", timeout=2):
            break
    except Exception:
        time.sleep(1)
else:
    raise RuntimeError("Ollama did not become ready")
PY
ollama pull "${OLLAMA_MODEL:-gemma3:1b}"
python app.py
