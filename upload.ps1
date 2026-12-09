# Grava o firmware (cabo na porta USB-C "COM" do DevKit)
# Use -Erase na primeira gravacao para apagar a flash antes.
param([switch]$Erase)
. "$PSScriptRoot\comum.ps1"
if ($Erase) { & $pio run -e s3-devkitc-e22 -t erase }
& $pio run -e s3-devkitc-e22 -t upload
Pop-Location
