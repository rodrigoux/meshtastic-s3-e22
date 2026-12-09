# Compila o firmware Meshtastic para ESP32-S3 N16R8 + E22-900M22S
# Os binarios sao copiados para a pasta "binarios".
. "$PSScriptRoot\comum.ps1"
& $pio run -e s3-devkitc-e22
if ($LASTEXITCODE -eq 0) {
    New-Item -ItemType Directory -Force "$PSScriptRoot\binarios" | Out-Null
    Copy-Item ".pio\build\s3-devkitc-e22\*.bin" "$PSScriptRoot\binarios\" -Force
    Write-Host "Binarios copiados para $PSScriptRoot\binarios"
}
Pop-Location
