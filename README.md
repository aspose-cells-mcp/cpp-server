# Aspose.Cells for C++ MCP Server

Documentation and API retrieval deployment, following the Words C++ server Git-submodule layout. This service does not execute spreadsheet operations.

## Components

- `engine/`: https://github.com/aspose-core-mcp/context-engine.git pinned at `3345c541c50d9cd17139639c57e12afa9383e11d`.
- `plugins/cells-cpp/`: https://github.com/aspose-cells-mcp/cpp-plugin.git pinned by the parent repository gitlink.
- `config/product-platform-plugins.json`: registers only the Cells C++ plugin.
- The shared engine provides the native Cells C++ route.

Clone the server normally, then run setup to initialize only these two submodules. Do not use recursive submodule initialization: the engine contains historical corpus submodules. Commit both gitlinks and `.gitmodules` with the server files when publishing.

## Setup

Requires Git, Python 3.12+, network access for the engine/dependencies, and access to both component repositories. Run from cpp-server:

```powershell
./scripts/setup.ps1
# If the Python launcher is unavailable:
./scripts/setup.ps1 -Python 'C:\Users\tahir\AppData\Local\Programs\Python\Python312\python.exe'
```

Linux:

```sh
PYTHON=python3.12 sh scripts/setup.sh
```

Setup initializes the two submodules at their recorded commits, creates `.venv` and `plugins/cells-cpp/.venv`, installs the engine, and validates registration and worker extraction. It does not ingest content or deploy services.

## Start the server

Configure persistence, retrieval, credentials and embeddings using `engine/README.md`. Always use the wrapper and the native engine entry point:

```powershell
./scripts/run-engine.ps1 -m uvicorn adcs.api.main:app --host 127.0.0.1 --port 8080
```

```sh
sh scripts/run-engine.sh -m uvicorn adcs.api.main:app --host 127.0.0.1 --port 8080
```

MCP URL: `http://127.0.0.1:8080/cells/cpp/mcp/v1/streamable-http`.
Initialization returns `aspose-cells-cpp-mcp`; the route enforces `aspose.cells` and `cpp`. Remote clients require a reachable deployment URL.

For queued ingestion, use the same wrapper with `-m celery -A adcs.worker.celery_app:celery_app worker --loglevel=info` and the platform-specific Celery configuration described by the engine.

## Prepare sources

Both repositories are restricted to `english/cpp`. Run from cpp-server, only when the destination folders do not already exist:

```powershell
$env:GIT_LFS_SKIP_SMUDGE = '1'
New-Item -ItemType Directory -Force engine/sources | Out-Null
git clone --depth 1 --filter=blob:none --sparse --branch master https://github.com/aspose-cells-mcp/docs.git engine/sources/documentation-current
if ($LASTEXITCODE -ne 0) { throw 'Documentation clone failed.' }
git -C engine/sources/documentation-current sparse-checkout set english/cpp
if ($LASTEXITCODE -ne 0) { throw 'Documentation checkout failed.' }
git clone --depth 1 --filter=blob:none --sparse --branch main https://github.com/aspose-cells-mcp/reference.git engine/sources/api-reference
if ($LASTEXITCODE -ne 0) { throw 'API clone failed.' }
git -C engine/sources/api-reference sparse-checkout set english/cpp
if ($LASTEXITCODE -ne 0) { throw 'API checkout failed.' }
$env:PYTHONPATH = (Resolve-Path plugins/cells-cpp/src).Path
./plugins/cells-cpp/.venv/Scripts/python.exe -m adcs_cells_cpp.gist_examples --source-root engine/sources/documentation-current/english/cpp --cache plugins/cells-cpp/sources/gist-examples.json --resolve-history
if ($LASTEXITCODE -ne 0) { throw 'Gist preparation failed.' }
```

On Linux use the same Git commands, `export GIT_LFS_SKIP_SMUDGE=1`, and:

```sh
PYTHONPATH=plugins/cells-cpp/src plugins/cells-cpp/.venv/bin/python -m adcs_cells_cpp.gist_examples --source-root engine/sources/documentation-current/english/cpp --cache plugins/cells-cpp/sources/gist-examples.json --resolve-history
```

The Gist cache belongs to the plugin submodule. Source checkouts belong to the engine workspace. Python/.NET reference sources are not used.

## Validate and publish

```powershell
./scripts/ingest.ps1 --source-kind both --timeout 300
# After successful validation and store configuration:
./scripts/ingest.ps1 --source-kind docs --publish --timeout 300
./scripts/ingest.ps1 --source-kind apiref --publish --timeout 300
```

On Linux substitute `sh scripts/ingest.sh` and the same arguments. Do not change sources or overlap ingestion during publication. Validation without `--publish` does not populate retrieval stores.

## Tests and CI

```powershell
./.venv/Scripts/python.exe scripts/verify_registration.py
./plugins/cells-cpp/.venv/Scripts/python.exe -m unittest discover -s plugins/cells-cpp/tests -v
./.venv/Scripts/python.exe -m pip install pytest
./.venv/Scripts/python.exe -m pytest -q tests
```

Linux uses each environment's `bin/python`. CI initializes both component submodules and runs registration, plugin and server tests. Hosted CI has not been run locally.

The shared engine retains its generic and other-product routes. Only Cells is registered in this deployment's catalog. Engine/plugin licenses and attribution remain with their components; no new license is asserted for the deployment helpers.
