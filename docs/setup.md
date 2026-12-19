# Setup and runtime configuration

## Install components

Requires Git and Python 3.12 or newer. From the repository root:

```powershell
.\scripts\setup.ps1
```

Linux:

```sh
sh scripts/setup.sh
```

Setup installs the engine into `.venv`, creates a separate plugin interpreter, and verifies registration, retrieval-profile loading, and fixture extraction. It does not download corpora or publish content. Preserve uncommitted submodule edits before running setup. See [registration details](../REGISTRATION.md) for component revisions and additional tests.

## Configure the runtime

The launch scripts run from `engine/` and load the deployment catalog. Configure the Windows or Linux host in `engine/.env.local` using [the engine configuration example](https://github.com/aspose-core-mcp/context-engine/blob/3345c541c50d9cd17139639c57e12afa9383e11d/.env.example) and [deployment guide](https://github.com/aspose-core-mcp/context-engine/blob/3345c541c50d9cd17139639c57e12afa9383e11d/DEPLOYMENT.md). Use the same settings for publication and serving.

For persistent local retrieval, set `ADCS_PERSISTENCE_BACKEND=postgres`, `ADCS_RETRIEVAL_BACKEND=qdrant_opensearch`, and `APIREF_STRUCTURED_STORE_ENABLED=true`. Set `POSTGRES_DSN`, `QDRANT_URL`, and `OPENSEARCH_URL` to the addresses reachable from the host. Configure credentials and the embedding provider before indexing. The structured store is required for API reference publication.

### Optional Windows Docker services

The PowerShell shortcuts `up`, `status`, and `stop` require Docker Compose and two local files that setup does not generate. Create `engine/.env.compose.local` from [the Compose example](https://github.com/aspose-core-mcp/context-engine/blob/3345c541c50d9cd17139639c57e12afa9383e11d/.env.compose.example), replace placeholder credentials, and set `ADCS_COMPOSE_ENV_FILE=.env.compose.local` in that file. Create `.env.cells-ports.yml` at the server root with any required port overrides. Match the published ports and database credentials in `engine/.env.local`. Keep these local files out of Git.

Example `.env.cells-ports.yml` for a local Docker Compose installation that supports `!override`:

```yaml
services:
  postgres:
    ports: !override ["127.0.0.1:15434:5432"]
  redis:
    ports: !override ["127.0.0.1:6381:6379"]
  rabbitmq:
    ports: !override ["127.0.0.1:5674:5672", "127.0.0.1:15674:15672"]
  qdrant:
    ports: !override ["127.0.0.1:6335:6333"]
  opensearch:
    ports: !override ["127.0.0.1:9202:9200"]
```

For this example, use the following host settings in `engine/.env.local`. Replace the placeholders and match the database credentials in the Compose file.

```dotenv
ADCS_ENV=dev
ADCS_ADMIN_KEYS_SOURCE=env
ADCS_API_KEY=<local-api-key>
ADCS_PERSISTENCE_BACKEND=postgres
ADCS_RETRIEVAL_BACKEND=qdrant_opensearch
ADCS_EMBEDDING_BACKEND=deterministic
APIREF_STRUCTURED_STORE_ENABLED=true
DOCS_ENGLISH_ONLY_EMBED=true
POSTGRES_DSN=postgresql+psycopg://adcs:<database-password>@127.0.0.1:15434/adcs
REDIS_URL=redis://127.0.0.1:6381/0
QDRANT_URL=http://127.0.0.1:6335
OPENSEARCH_URL=http://127.0.0.1:9202
```

Use deterministic embeddings for functional checks only. For queued jobs, configure a RabbitMQ account and set `RABBITMQ_URL` to use that account on host port 5674.

```powershell
.\scripts\run-engine.ps1 up
.\scripts\run-engine.ps1 status
```

The shortcuts manage PostgreSQL, Redis, RabbitMQ, Qdrant and OpenSearch. Run the API separately on the host. Stop the services with `.\scripts\run-engine.ps1 stop`.

The launchers set `ADCS_PRODUCT_PLUGIN_CATALOG` and `ADCS_RETRIEVAL_PLUGIN_CATALOG` to [the server catalog](../config/product-platform-plugins.json).

## Queued ingestion

The default ingestion commands run synchronously. For queued jobs, configure the broker and start a worker from the repository root in a separate terminal.

```sh
sh scripts/run-engine.sh -m celery -A adcs.worker.celery_app:celery_app worker --loglevel=info
```

On Windows, use `.\scripts\run-engine.ps1` with the same arguments and a worker configuration suitable for your platform.

## Container deployment

The helpers run host Python environments; this repository does not include a complete product-specific container composition. Provision or mount the deployment catalog, plugin manifest/profile, plugin interpreter, source repositories, and Gist cache at paths visible inside the relevant containers. Preserve the catalog's relative `../plugins/cells-cpp/plugin.json` relationship or use a deployment-specific catalog with correct container paths.

## Verify serving

[Start the API](../README.md#run-the-server) through the wrapper, check `/healthz`, then verify authenticated MCP initialization and real retrieval results after [ingestion](ingestion.md). A healthy process or successful fixture check does not prove that a product corpus has been published.

For external clients, configure TLS, authentication, and ingress. Preserve the MCP route path and headers; SSE requires streaming without proxy buffering. The example launch command binds to loopback intentionally.
