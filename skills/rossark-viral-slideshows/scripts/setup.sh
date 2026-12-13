#!/usr/bin/env bash
# One-time setup in the project folder: a Python venv with pinscrape, Pillow, Jinja2 and Playwright.
# Usage: bash <skill>/scripts/setup.sh [project_dir]     (default: current folder)
set -euo pipefail
cd "${1:-.}"
PY_DEPS="requests beautifulsoup4 pydotmap opencv-python numpy pydantic setuptools pillow jinja2 playwright"

if [ ! -x .venv/bin/python ]; then
  if command -v uv >/dev/null; then uv venv --python 3.12 .venv; else python3 -m venv .venv; fi
fi
if command -v uv >/dev/null; then PIP="uv pip install --python .venv/bin/python"; else PIP=".venv/bin/python -m pip install -q"; fi

$PIP $PY_DEPS
# pinscrape's setup.py imports the package itself, so its dependencies go in first
# and it is installed without build isolation.
if ! .venv/bin/python -c "import pinscrape" 2>/dev/null; then
  $PIP --no-build-isolation --no-deps "pinscrape==5.2.0" || $PIP --no-build-isolation --no-deps pinscrape
fi

# Rendering uses the installed Google Chrome when there is one; otherwise Playwright's own Chromium.
if [ -d "/Applications/Google Chrome.app" ] || command -v google-chrome >/dev/null || command -v google-chrome-stable >/dev/null; then
  echo "Using the installed Google Chrome for rendering."
else
  .venv/bin/playwright install chromium
fi
mkdir -p app images posts formats slides work
.venv/bin/python -c "import pinscrape, PIL, jinja2, playwright; print('Ready: pinscrape, Pillow, Jinja2, Playwright')"
