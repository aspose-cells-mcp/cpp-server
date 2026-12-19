# Connect an MCP client

The Aspose.Cells for C++ endpoint is `/cells/cpp/mcp/v1/streamable-http`. For the local launch command in the README, its URL is `http://127.0.0.1:8080/cells/cpp/mcp/v1/streamable-http`. Remote clients need the URL exposed by your deployment.

## GitHub Copilot in VS Code

A VS Code workspace `.vscode/mcp.json` server entry has this shape:

```json
{
  "servers": {
    "cells-cpp": {
      "type": "http",
      "url": "http://127.0.0.1:8080/cells/cpp/mcp/v1/streamable-http"
    }
  }
}
```

For a remote server, replace the loopback URL with the HTTPS endpoint provided by your deployment. Configure credentials according to your engine's authentication settings and your client's supported credential mechanism; this example supplies no credentials. Keep secrets out of committed files.

## Other clients

Clients using portable MCP configuration commonly use a top-level `mcpServers` object rather than VS Code's `servers`. Use your client's HTTP transport and authentication documentation. The engine's [MCP guide](https://github.com/aspose-core-mcp/context-engine/blob/3345c541c50d9cd17139639c57e12afa9383e11d/MCP-SERVER.md) describes its supported transports and tool contracts.

A reachable server with empty indexes cannot supply the intended product evidence. Complete publication before evaluating retrieval answers.

## Verify the connection

Initialization should return `aspose-cells-cpp-mcp`. After [publishing content](ingestion.md), try these prompts in your client.

- Find the C++ guide for creating a workbook and setting cell A1. Include the documentation link.
- List the C++ overloads of `Aspose.Cells.Workbook.Save` with their API reference links.

Check that citations point to `/cells/cpp/` and that signatures are C++. See [verification details](../REGISTRATION.md#check-indexed-content).
