$ErrorActionPreference = 'Stop'
$root = Split-Path $PSScriptRoot -Parent
# Local Windows shortcuts. All other arguments go directly to Python.
if ($args.Count -eq 1 -and $args[0] -in @('up','status','stop')) {
    $compose = @('compose', '-p', 'aspose-cells-cpp',
        '--env-file', 'engine/.env.compose.local',
        '-f', 'engine/docker-compose.cpp-local.yml',
        '-f', '.env.cells-ports.yml')
    Push-Location $root
    try {
        foreach ($file in 'engine/.env.compose.local', '.env.cells-ports.yml') {
            if (!(Test-Path -LiteralPath $file)) { throw "Missing local Docker configuration: $file" }
        }
        switch ($args[0]) {
            'up'     { docker @compose up -d --wait --wait-timeout 180 postgres redis rabbitmq qdrant opensearch }
            'status' { docker @compose ps }
            'stop'   { docker @compose stop postgres redis rabbitmq qdrant opensearch }
        }
        $code = $LASTEXITCODE
    } finally { Pop-Location }
    exit $code
}

$pythonArgs = $args
if ($args.Count -eq 1 -and $args[0] -eq 'api') {
    $pythonArgs = @('-m', 'uvicorn', 'adcs.api.main:app', '--host', '127.0.0.1', '--port', '8080')
}

$env:PYTHONPATH = Join-Path $root 'engine/src'
$env:PYTHONUTF8 = '1'
$env:ADCS_PRODUCT_PLUGIN_CATALOG = Join-Path $root 'config/product-platform-plugins.json'
$env:ADCS_RETRIEVAL_PLUGIN_CATALOG = $env:ADCS_PRODUCT_PLUGIN_CATALOG
Push-Location (Join-Path $root 'engine')
try {
    & (Join-Path $root '.venv/Scripts/python.exe') @pythonArgs
    $code = $LASTEXITCODE
} finally { Pop-Location }
exit $code
