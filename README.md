
# Slots3 – pronto para rodar e fazer build (sem editar nada)

## Como executar
### Windows (PowerShell)
```powershell
(Invoke-WebRequest -Uri https://install.python-poetry.org -UseBasicParsing).Content | py -
cd slots3_ready
poetry install
poetry run slots3
```

### Linux/Mac
```bash
curl -sSL https://install.python-poetry.org | python3 -
export PATH="$HOME/.local/bin:$PATH"
cd slots3_ready
poetry install
poetry run slots3
```

## Build automatizado (gera wheel/sdist e executável quando Python < 3.14)
**Windows**
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
./scripts/build.ps1
```
**Linux/Mac**
```bash
chmod +x ./scripts/build.sh
./scripts/build.sh
```

Observações:
- As imagens estão empacotadas no módulo (`slots3/assets`), então funcionam mesmo após instalar o pacote.
- O `pyinstaller` só é instalado quando o Python < 3.14 (compatibilidade oficial). Em Python 3.14/3.15, o jogo roda normalmente; apenas o executável standalone é suprimido.
