#!/bin/bash
set -euo pipefail

# Solo in ambienti remoti (Claude Code on the web)
if [ "${CLAUDE_CODE_REMOTE:-}" != "true" ]; then
  exit 0
fi

echo "Installazione dipendenze Python..."
pip install -r "$CLAUDE_PROJECT_DIR/requirements.txt" --quiet

echo "Dipendenze installate con successo."
