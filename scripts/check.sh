#!/usr/bin/env bash
set -e

VENV_PY="/opt/python-venv/sccm-4910/bin/python3"
if [ -x "$VENV_PY" ]; then
  PY="$VENV_PY"
else
  PY="python3"
fi

"$PY" -m pytest -v
