# Setup and runtime configuration

## Install components

Use Git and Python 3.12 or newer with virtual environment support. The scripts default to `py -3.12` on Windows and `python3.12` on Linux. To select another compatible interpreter, pass `-Python` to the PowerShell script or set `PYTHON` for the shell script. Run setup from the repository root.

```powershell
.\scripts\setup.ps1
```

Linux:

```sh
sh scripts/setup.sh
```

Setup installs the engine into `.venv`, creates a separate plugin interpreter, and verifies registration, retrieval-profile loading, and fixture extraction. It does not download corpora or publish content. Preserve uncommitted submodule edits before running setup. See [registration details](../REGISTRATION.md) for component revisions and additional tests.

## Configure the runtime

The launch scripts load the [Cells C++ catalog](../config/product-platform-plugins.json) and run from `engine/`. Follow the pinned engine’s [deployment guide](https://github.com/aspose-core-mcp/context-engine/blob/3345c541c50d9cd17139639c57e12afa9383e11d/DEPLOYMENT.md) and [configuration reference](https://github.com/aspose-core-mcp/context-engine/blob/3345c541c50d9cd17139639c57e12afa9383e11d/.env.example) for the supported settings. Supply credentials through your deployment’s secret management system.

Before [ingestion](ingestion.md), verify the following requirements.

- Provision PostgreSQL and enable the structured API store for API publication.
- Provision the document retrieval services required by your backend. The Qdrant and OpenSearch backend requires both services.
- Use the same stores and embedding model for ingestion and serving. Confirm that both processes can reach the intended services.
- Configure authentication and grant publishing permissions only to the processes that need them.

The setup scripts install Python dependencies and verify the plugin. They do not provision databases, search services or a public endpoint.

## Queued ingestion

The default ingestion commands run synchronously. For queued jobs, configure the broker and start a worker from the repository root in a separate terminal.

```sh
sh scripts/run-engine.sh -m celery -A adcs.worker.celery_app:celery_app worker --loglevel=info
```

On Windows, use `.\scripts\run-engine.ps1` with the same arguments and a worker configuration suitable for your platform.

## Container deployment

The helpers run host Python environments; this repository does not include a complete product-specific container composition. Provision or mount the deployment catalog, plugin manifest/profile, plugin interpreter, source repositories, and Gist cache at paths visible inside the relevant containers. Preserve the catalog's relative `../plugins/cells-cpp/plugin.json` relationship or use a deployment-specific catalog with correct container paths.

## Verify serving

[Start the API](../README.md#run-the-server) through the wrapper, check `http://127.0.0.1:8080/healthz` for HTTP 200, then verify authenticated MCP initialization and real retrieval results after [ingestion](ingestion.md). A healthy process or successful fixture check does not prove that a product corpus has been published.

For external clients, configure TLS, authentication, and ingress. Preserve the MCP route path and headers; SSE requires streaming without proxy buffering.
