param([string]$Python = 'py')
$ErrorActionPreference = 'Stop'
$root = Split-Path $PSScriptRoot -Parent
function Initialize-ServerEnvironment {
    param([string]$Directory, [switch]$WithoutPip)
    $exe = Join-Path $Directory 'Scripts/python.exe'
    if (Test-Path -LiteralPath $exe) {
        & $exe -c "import sys; sys.exit(0 if sys.prefix != sys.base_prefix and sys.version_info >= (3, 12) else 1)"
        if ($LASTEXITCODE -ne 0) { throw "Invalid environment at $Directory. Python 3.12+ is required." }
        Write-Host "Reusing $Directory"
        return
    }
    $options = @('-m', 'venv')
    if ($WithoutPip) { $options += '--without-pip' }
    & $Python @pythonArgs @options $Directory
    if ($LASTEXITCODE -ne 0) { throw "Could not create $Directory using $Python $pythonArgs. See Python error above." }
}

Push-Location $root
try {
    git submodule sync -- engine plugins/cells-cpp
    git submodule update --init engine plugins/cells-cpp
    if ($LASTEXITCODE -ne 0) { throw 'Submodule initialization failed.' }
    New-Item -ItemType Directory -Force engine/source-repo-docs,engine/source-repo-apiref | Out-Null
    $pythonArgs = @()
    if ($Python -eq 'py') { $pythonArgs = @('-3.12') }
    Initialize-ServerEnvironment -Directory '.venv'
    & ./.venv/Scripts/python.exe -m pip install -e ./engine
    if ($LASTEXITCODE -ne 0) { throw 'Engine installation failed.' }
    Initialize-ServerEnvironment -Directory 'plugins/cells-cpp/.venv' -WithoutPip
    & ./.venv/Scripts/python.exe scripts/verify_registration.py
    if ($LASTEXITCODE -ne 0) { throw 'Registration verification failed.' }
} finally { Pop-Location }
