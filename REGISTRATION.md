# Aspose.Cells C++ MCP registration

This deployment registers only `aspose.cells.cpp` through
`config/product-platform-plugins.json`; its compositions list is empty.

## GitHub components

| Component | Repository | Selected commit |
| --- | --- | --- |
| Engine | https://github.com/aspose-core-mcp/context-engine | `3345c541c50d9cd17139639c57e12afa9383e11d` |
| Cells C++ plugin | https://github.com/aspose-cells-mcp/cpp-plugin | `bc93465bc1ac7e46d70d8bccb32bbe615ac0e322` |

The engine supplies the native Cells C++ GET and POST handlers. The server uses `adcs.api.main:app` directly.

| Source | Branch | Prefix | Workspace |
| --- | --- | --- | --- |
| [Documentation](https://github.com/aspose-cells-mcp/docs) | `master` | `english/cpp` | `engine/sources/documentation-current` |
| [API reference](https://github.com/aspose-cells-mcp/reference) | `main` | `english/cpp` | `engine/sources/api-reference` |

Run `git ls-files --stage engine plugins/cells-cpp` to inspect the selected commits. Both entries should have mode `160000`. Compare them with `git submodule status` to check the working copies.

## Fresh checkout

From a clean clone, initialize only the top-level submodules:

```powershell
git submodule sync -- engine plugins/cells-cpp
git submodule update --init engine plugins/cells-cpp
git submodule status
.\scripts\setup.ps1
```

Linux setup: `sh scripts/setup.sh`. Do not add `--recursive`: historical engine
corpus submodules are not required. Preserve local component edits before
running setup or updating submodules.

## Registration and endpoint

The run helpers set `ADCS_PRODUCT_PLUGIN_CATALOG` and
`ADCS_RETRIEVAL_PLUGIN_CATALOG` to this deployment's catalog. The Cells endpoint
is `/cells/cpp/mcp/v1/streamable-http`; it enforces `aspose.cells` and `cpp`, and
initialization returns server name `aspose-cells-cpp-mcp`. The README launch commands expose `http://127.0.0.1:8080/cells/cpp/mcp/v1/streamable-http` on the same machine. See the [client guide](docs/clients.md).

The registration script loads the catalog and retrieval profile, runs the isolated worker on documentation and API fixtures, validates the response schemas, and checks `Aspose.Cells.Workbook.Save` overloads and PDF retrieval targets.

```powershell
.\.venv\Scripts\python.exe scripts/verify_registration.py
.\plugins\cells-cpp\.venv\Scripts\python.exe -m unittest discover -s plugins/cells-cpp/tests -v
.\.venv\Scripts\python.exe -m pip install pytest
.\.venv\Scripts\python.exe -m pytest -q tests
```

Run the Cells C++ engine regression suite from the engine directory.

```powershell
Push-Location engine
try {
    ..\.venv\Scripts\python.exe -m pytest -q tests/test_cells_cpp_mcp.py
} finally {
    Pop-Location
}
```

On Linux, use `.venv/bin/python` and `plugins/cells-cpp/.venv/bin/python` from the server root. From `engine/`, use `../.venv/bin/python`.

## Check indexed content

After [publishing both sources](README.md#populate-content-and-connect), connect an MCP client to the endpoint above.

| Tool | Request | Expected evidence |
| --- | --- | --- |
| `query_docs` | Create an Excel workbook in C++ | Relevant guidance and a link under `https://docs.aspose.com/cells/cpp/` |
| `get_symbol` | `Aspose.Cells.Workbook.Save` | Distinct C++ signatures and links under `https://reference.aspose.com/cells/cpp/` |
| `list_members` | `Aspose.Cells.Workbook` | Members scoped to the Cells C++ workbook class |

## Automated checks

The [GitHub Actions workflow](.github/workflows/tests.yml) checks shell syntax, catalog JSON and component URL placeholders, initializes the immediate submodules, then runs setup and the plugin and server suites. Run the endpoint suite separately to check the pinned engine. Verify retrieval against published content before making the endpoint available to clients.
