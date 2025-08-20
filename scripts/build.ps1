$ErrorActionPreference = "Stop"

function Get-PoetryPath {
    $cmd = Get-Command poetry -ErrorAction SilentlyContinue
    if ($cmd) { return $cmd.Source }
    $candidates = @("$env:USERPROFILE\AppData\Roaming\Python\Scripts\poetry.exe",
                    "$env:APPDATA\pypoetry\venv\Scripts\poetry.exe")
    foreach ($p in $candidates) { if (Test-Path $p) { return $p } }
    return $null
}

$poetry = Get-PoetryPath
if (-not $poetry) {
    (Invoke-WebRequest -Uri https://install.python-poetry.org -UseBasicParsing).Content | py -
    $poetry = Get-PoetryPath
    if (-not $poetry) { throw "Poetry não encontrado após instalar. Reabra o PowerShell e tente de novo." }
}

& $poetry --version
& $poetry install
& $poetry build

# Tenta criar executável apenas se PyInstaller estiver disponível (Python < 3.14)
$hasPyInstaller = (& $poetry run python -c "import PyInstaller; print(1)" 2>$null) -eq "1"
if ($hasPyInstaller) {
    & $poetry run pyinstaller -F -n slots3 slots3/main.py
    Write-Host "`nExecutável gerado em .\dist"
} else {
    Write-Host "`nPyInstaller não instalado (provavelmente Python >= 3.14). Pacotes gerados em .\dist"
}
