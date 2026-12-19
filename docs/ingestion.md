# Prepare sources and publish content

Run from the deployment repository root after [setup](setup.md). Source URLs, branches, and prefixes are defined by `plugins/cells-cpp/plugin.json`; keep this manifest authoritative when updating component pins.

Clone each source only if its destination is absent. Both sources use `english/cpp`.

**Windows PowerShell**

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
```

**Linux**

```sh
export GIT_LFS_SKIP_SMUDGE=1
mkdir -p engine/sources
git clone --depth 1 --filter=blob:none --sparse --branch master https://github.com/aspose-cells-mcp/docs.git engine/sources/documentation-current
git -C engine/sources/documentation-current sparse-checkout set english/cpp
git clone --depth 1 --filter=blob:none --sparse --branch main https://github.com/aspose-cells-mcp/reference.git engine/sources/api-reference
git -C engine/sources/api-reference sparse-checkout set english/cpp
```

Record both source commits and ensure the source working trees are clean before ingestion.

## Prepare external examples

**Windows PowerShell**

```powershell
$env:PYTHONPATH = Join-Path $PWD 'plugins/cells-cpp/src'
& .\plugins\cells-cpp\.venv\Scripts\python.exe -m adcs_cells_cpp.gist_examples --source-root engine/sources/documentation-current/english/cpp --cache plugins/cells-cpp/sources/gist-examples.json --resolve-history
if ($LASTEXITCODE -ne 0) { throw 'Gist preparation failed.' }
```

**Linux**

```sh
PYTHONPATH=plugins/cells-cpp/src plugins/cells-cpp/.venv/bin/python \
  -m adcs_cells_cpp.gist_examples \
  --source-root engine/sources/documentation-current/english/cpp \
  --cache plugins/cells-cpp/sources/gist-examples.json --resolve-history
```

This network step prepares pinned Gist examples. The cache belongs beside the plugin, while source repositories belong under the `engine/` ingestion workspace. Retain cache provenance with publication records. Extraction uses the cache offline; do not run concurrent cache preparation against the same file.

## Validate

```powershell
.\scripts\ingest.ps1 --source-kind both --timeout 300
```

```sh
sh scripts/ingest.sh --source-kind both --timeout 300
```

Review validation results before publishing. Validation may write operation metadata. Use `--stage` to write review staging without publishing.

## Publish explicitly

Configure the [runtime stores](setup.md#configure-the-runtime) first. API publication requires `APIREF_STRUCTURED_STORE_ENABLED=true` and PostgreSQL. Run one publication at a time and confirm each succeeds before continuing. Keep the source revisions and cache unchanged throughout publication.

```powershell
.\scripts\ingest.ps1 --source-kind docs --publish --timeout 300
if ($LASTEXITCODE -ne 0) { throw 'Documentation publication failed.' }
.\scripts\ingest.ps1 --source-kind apiref --publish --timeout 300
```

```sh
sh scripts/ingest.sh --source-kind docs --publish --timeout 300 &&
sh scripts/ingest.sh --source-kind apiref --publish --timeout 300
```

Use `--enqueue` with an [active worker](setup.md#queued-ingestion) for durable queued jobs. Read an operation using:

```sh
sh scripts/run-engine.sh -m adcs.plugins.cli --workspace "$PWD/engine" --job-status YOUR_OPERATION_ID
```

Source content, caches, credentials, and generated runtime data must not be committed. Verify actual documentation citations and API symbols using the [retrieval checks](../REGISTRATION.md#check-indexed-content) after publication.
