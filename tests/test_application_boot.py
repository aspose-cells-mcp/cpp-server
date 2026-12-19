"""Boot the documented application with explicit in-memory test backends."""
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_documented_application_boots_with_cells_route():
    env = dict(os.environ)
    env.update(
        PYTHONPATH=str(ROOT / "engine/src"),
        ADCS_ENV="dev", ADCS_PERSISTENCE_BACKEND="memory",
        ADCS_RETRIEVAL_BACKEND="memory", ADCS_EMBEDDING_BACKEND="deterministic",
        APIREF_STRUCTURED_STORE_ENABLED="false", ADCS_API_KEY="test-key",
        ADCS_ADMIN_KEYS_SOURCE="env",
        ADCS_PRODUCT_PLUGIN_CATALOG=str(ROOT / "config/product-platform-plugins.json"),
        ADCS_RETRIEVAL_PLUGIN_CATALOG=str(ROOT / "config/product-platform-plugins.json"),
    )
    code = '''
from fastapi.testclient import TestClient
from adcs.api.main import app
with TestClient(app) as client:
    response = client.post('/cells/cpp/mcp/v1/streamable-http', json={
        'jsonrpc': '2.0', 'id': 1, 'method': 'initialize', 'params': {}})
    assert response.status_code == 200, response.text
    assert response.json()['result']['serverInfo']['name'] == 'aspose-cells-cpp-mcp', response.text
    schema = app.openapi()['paths']['/cells/cpp/mcp/v1/streamable-http']
    assert 'get' in schema and 'post' in schema
print('Cells application boot verified')
'''
    result = subprocess.run([sys.executable, "-c", code], cwd=ROOT / "engine",
                            env=env, text=True, capture_output=True, timeout=60)
    assert result.returncode == 0, result.stdout + result.stderr
