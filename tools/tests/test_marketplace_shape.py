import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


class MarketplaceShapeTests(unittest.TestCase):
    def test_codex_marketplace_entries_are_local_sources(self):
        # Live proof, 18 December 2026: without "source": "local" in
        # each entry, Codex adds the marketplace but lists no plugins.
        path = ROOT / ".agents" / "plugins" / "marketplace.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        self.assertTrue(data["plugins"], "marketplace lists no plugins")
        for entry in data["plugins"]:
            with self.subTest(plugin=entry.get("name")):
                source = entry["source"]
                self.assertEqual(source.get("source"), "local")
                self.assertTrue(source["path"].startswith("./"))
                plugin_dir = ROOT / source["path"][2:]
                manifest = plugin_dir / ".codex-plugin" / "plugin.json"
                self.assertTrue(manifest.is_file(), str(manifest))
                name = json.loads(
                    manifest.read_text(encoding="utf-8"))["name"]
                self.assertEqual(name, entry["name"])


if __name__ == "__main__":
    unittest.main()
