# Maintaining the public deployment

The Aspose.Cells for C++ MCP server pins the context engine and extraction plugin to specific commits in public Git repositories. The [submodule configuration](../.gitmodules) lists their repository URLs.

## Update components

1. Run [setup](setup.md) from a clean checkout to initialize the two top-level submodules. Avoid recursive initialization because the engine includes historical source repositories.
2. Fetch the desired revisions in `engine/` and `plugins/cells-cpp/`. Check out the commits you intend to publish and confirm that both are publicly accessible.
3. Stage the selected revisions with `git add engine plugins/cells-cpp` **before rerunning setup**. Setup uses the staged submodule revisions. Run `sh scripts/setup.sh` on Linux or `.\scripts\setup.ps1` in PowerShell to install dependencies and verify registration.
4. Update the commit IDs in [Registration](../REGISTRATION.md) and run the [plugin and server tests](../REGISTRATION.md#registration-and-endpoint). Review the staged changes and commit the updated submodule references together with the corresponding documentation.

The [GitHub Actions workflow](../.github/workflows/tests.yml) checks shell syntax, catalog JSON and unresolved `TODO_` placeholders in component URLs. It also runs setup, registration and both regression suites. Deployment and [content publication](ingestion.md) are separate steps.

## Published companions

- [Aspose context engine](https://github.com/aspose-core-mcp/context-engine)
- [Aspose.Cells for C++ extraction plugin](https://github.com/aspose-cells-mcp/cpp-plugin)

For container deployments, see [which components you need to provision](setup.md#container-deployment). The repository does not include a complete container stack for Aspose.Cells for C++.

The server is distributed under the [MIT license](../LICENSE). Retain the licenses and third-party notices supplied with the engine and plugin when redistributing them.
