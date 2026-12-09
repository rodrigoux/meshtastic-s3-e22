# Abre o log serial (115200 baud). Ctrl+C para sair.
. "$PSScriptRoot\comum.ps1"
& $pio device monitor -b 115200 -e s3-devkitc-e22
Pop-Location
