# Aspose.Cells for C++ MCP Server

Connect an MCP client to Aspose.Cells for C++ documentation, code examples, and API signatures. The server retrieves guidance for spreadsheet operations. It does not execute C++ programs or modify workbooks.

This repository pins the shared engine and the Cells C++ plugin, registers the plugin, and provides setup, launch, and ingestion scripts. To serve your own index, configure the stores and publish both source collections.

[Setup](docs/setup.md) · [Source preparation](docs/ingestion.md) · [Connect a client](docs/clients.md)

## Project family

These repositories work together to provide documentation-backed MCP services for Aspose.Cells for C++. The **aspose-core-mcp** organization maintains the shared engine, and **aspose-cells-mcp** maintains the Cells/C++ components.

| Repository | Responsibility |
| --- | --- |
| [context-engine](https://github.com/aspose-core-mcp/context-engine) | Shared documentation ingestion, indexing, retrieval, and MCP infrastructure |
| [cpp-plugin](https://github.com/aspose-cells-mcp/cpp-plugin) | Aspose.Cells for C++ documentation and API extraction and retrieval configuration |
| [cpp-server](https://github.com/aspose-cells-mcp/cpp-server) **(this repository)** | Deployment helpers that combine pinned engine and plugin versions |

## Get the server

```sh
git clone https://github.com/aspose-cells-mcp/cpp-server.git
cd cpp-server
```

The engine and plugin are pinned to specific commits. Setup initializes only these immediate components. Do not clone recursively: the engine retains historical documentation submodules that this deployment does not need.

## Setup and verification

Requires Git and Python 3.12 or newer. From the repository root:

```powershell
.\scripts\setup.ps1
```

Linux:

```sh
sh scripts/setup.sh
```

Setup installs the engine into `.venv`, creates a separate plugin interpreter, and verifies registration, retrieval-profile loading, and fixture extraction. It does not download corpora or publish content. Preserve uncommitted submodule edits before running setup. See [registration details](REGISTRATION.md) for component revisions and additional tests.

## Run the server

Configure stores, credentials and embeddings using the [setup guide](docs/setup.md). Start the native API from the server root.

**Windows PowerShell**

```powershell
.\scripts\run-engine.ps1 api
```

**Linux**

```sh
sh scripts/run-engine.sh -m uvicorn adcs.api.main:app --host 127.0.0.1 --port 8080
```

Both launchers select the Cells C++ catalog and run from `engine/`. See [worker setup](docs/setup.md#queued-ingestion) for queued jobs.

## Populate content and connect

Follow [source preparation and ingestion](docs/ingestion.md), validate extraction, and explicitly publish indexed content. Then configure a client with your deployment's endpoint:

```text
http://127.0.0.1:8080/cells/cpp/mcp/v1/streamable-http
```

See [client setup](docs/clients.md) for remote connections, authentication and GitHub Copilot configuration.

## Scope

Only `aspose.cells.cpp` is registered; the catalog has no compositions. The Cells C++ route fixes the product and language. The shared engine also defines generic and other product routes. Their presence does not register additional plugins. Registration does not populate indexes or grant access to source repositories.

## Files

| Path | Purpose |
| --- | --- |
| `engine/` | Pinned context-engine submodule |
| `plugins/cells-cpp/` | Pinned Cells C++ plugin submodule |
| `config/product-platform-plugins.json` | Deployment registration catalog |
| `scripts/setup.*` | Initialize components and verify registration |
| `scripts/run-engine.*` | Launch engine commands with deployment catalogs |
| `scripts/ingest.*` | Cells ingestion with explicit workspace and interpreter |
| `scripts/verify_registration.py` | Fixture-based integration check |
| `docs/` | Setup, ingestion and client guides |
| `tests/` | Native endpoint, scope and application startup tests |
| `REGISTRATION.md` | Component revisions, checks and publication order |

Submodules pin exact commits. Updating an upstream branch does not update this deployment automatically. Publish component commits first, then update the parent references and rerun verification.

## Validation and licenses

GitHub Actions checks the scripts and catalog, runs setup, and executes the plugin and server tests. See [registration and verification](REGISTRATION.md) for the selected revisions, test commands, and limits of the recorded results.

Engine and plugin license texts and notices are supplied by their respective pinned repositories. Preserve them when distributing those components. This repository is licensed under [MIT](LICENSE), copyright (c) 2001–2026 Aspose Pty Ltd.
