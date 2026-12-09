# Preparacao comum aos scripts build/upload/monitor.
# Carregado com:  . "$PSScriptRoot\comum.ps1"

$ErrorActionPreference = "Stop"
$raiz = $PSScriptRoot

# Caminho curto para o PlatformIO: evita o limite de 260 caracteres do Windows
$env:PLATFORMIO_CORE_DIR = "C:\pio"

# 1. PlatformIO local (.venv). Instala na primeira vez.
$pio = "$raiz\.venv\Scripts\pio.exe"
if (-not (Test-Path $pio)) {
    Write-Host "Instalando PlatformIO em .venv (somente na primeira vez)..."
    python -m venv "$raiz\.venv"
    & "$raiz\.venv\Scripts\python.exe" -m pip install -q platformio
}

# 2. Firmware Meshtastic (submodulo git). Baixa na primeira vez.
if (-not (Test-Path "$raiz\firmware\platformio.ini")) {
    Write-Host "Baixando o firmware Meshtastic (submodulo)..."
    git -C $raiz submodule update --init --recursive
}

# 3. Copia a variante da placa para dentro do firmware
#    (so quando o conteudo mudou, para nao forcar recompilacao completa)
$destino = "$raiz\firmware\variants\esp32s3\diy\s3_devkitc_e22"
New-Item -ItemType Directory -Force $destino | Out-Null
foreach ($arq in Get-ChildItem "$raiz\variante\s3_devkitc_e22" -File) {
    $alvo = Join-Path $destino $arq.Name
    if (-not (Test-Path $alvo) -or
        (Get-FileHash $arq.FullName).Hash -ne (Get-FileHash $alvo).Hash) {
        Copy-Item $arq.FullName $alvo -Force
        Write-Host "Variante atualizada: $($arq.Name)"
    }
}

$ErrorActionPreference = "Continue"
Push-Location "$raiz\firmware"   # cada script faz Pop-Location no fim
