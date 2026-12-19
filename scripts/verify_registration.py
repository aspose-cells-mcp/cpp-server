"""Validate the deployment and exercise the actual registered worker with a fixture."""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "engine/src"))
from adcs.plugins.catalog import PluginCatalog
from adcs.plugins.contracts import ExtractionResponse
from adcs.retrieval.profiles import load_profiles

path = ROOT / "config/product-platform-plugins.json"
catalog = PluginCatalog(path)
assert set(catalog.plugins) == {"aspose.cells.cpp"}
assert not catalog.compositions
manifest = catalog.extractor("aspose.cells.cpp")
profiles = load_profiles(str(path))
assert set(profiles) == {("aspose.cells", "cpp")}
assert all(source.prefix == "english/cpp" for source in manifest.sources.values())
source = manifest.sources["docs"]
relative = source.prefix + "/_index.md"
request = {
    "contract": manifest.contract, "plugin_id": manifest.plugin_id,
    "product_id": manifest.product_id, "language": manifest.language,
    "operation": "extract", "source_kind": "docs", "repo_id": source.repo_id,
    "product_family": "aspose", "source_path": source.path + "/" + relative,
    "relative_repo_path": relative, "source_prefix": source.prefix,
    "layout_detection": source.layout, "source_revision": "deployment-fixture",
    "canonical_base_url": source.canonical_base_url,
    "raw_markdown": (ROOT / "plugins/cells-cpp/tests/fixtures/docs.md").read_text(encoding="utf-8"),
}
plugin_python = ROOT / "plugins/cells-cpp/.venv" / ("Scripts/python.exe" if sys.platform == "win32" else "bin/python")
interpreter = str(plugin_python) if plugin_python.is_file() else sys.executable
result = subprocess.run(catalog.command(manifest.plugin_id, python=interpreter),
                        input=json.dumps(request), text=True, encoding="utf-8", capture_output=True, check=True)
payload = json.loads(result.stdout)
ExtractionResponse.model_validate(payload)
assert payload["plugin_id"] == manifest.plugin_id
assert payload["result"]["chunk_records"]
api = manifest.sources["apiref"]
relative = api.prefix + "/aspose.cells/workbook/save/_index.md"
request.update(source_kind="apiref", repo_id=api.repo_id,
               source_path=api.path + "/" + relative, relative_repo_path=relative,
               source_prefix=api.prefix, layout_detection=api.layout,
               canonical_base_url=api.canonical_base_url,
               raw_markdown=(ROOT / "plugins/cells-cpp/tests/fixtures/workbook-save.md").read_text(encoding="utf-8"))
result = subprocess.run(catalog.command(manifest.plugin_id, python=interpreter),
                        input=json.dumps(request), text=True, encoding="utf-8", capture_output=True, check=True)
payload = json.loads(result.stdout)
ExtractionResponse.model_validate(payload)
assert len(payload["result"]["symbols"]) >= 6
assert all(s["member_fqn"] == "Aspose.Cells.Workbook.Save" for s in payload["result"]["symbols"])
assert "Aspose.Cells.Workbook.Save" in profiles[("aspose.cells", "cpp")].targets("convert xlsx to pdf")
print("Cells/C++ registration, retrieval profile and worker extraction verified")
