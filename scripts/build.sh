#!/usr/bin/env bash
set -euo pipefail

if ! command -v poetry >/dev/null 2>&1; then
  echo "Instalando Poetry..."
  curl -sSL https://install.python-poetry.org | python3 -
  export PATH="$HOME/.local/bin:$PATH"
fi
poetry --version

poetry install
poetry build

# tenta criar executável se pyinstaller estiver presente
if poetry run python -c "import pyinstaller_versionfile" 2>/dev/null; then :; fi
if poetry run python -c "import PyInstaller" 2>/dev/null; then
  poetry run pyinstaller -F -n slots3 slots3/main.py
  echo "Executável gerado em ./dist"
else
  echo "PyInstaller não instalado (Python >= 3.14). Pacotes gerados em ./dist."
fi
