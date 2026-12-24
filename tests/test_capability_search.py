import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import capability_search as search


def resource(
    resource_id,
    name,
    repository,
    *,
    resource_type="library",
    domains=None,
    capabilities=None,
    search_terms=None,
    status="candidate",
):
    return {
        "id": resource_id,
        "name": name,
        "repository": repository,
        "resource_type": resource_type,
        "domains": domains or [],
        "capabilities": capabilities or [],
        "search_terms": search_terms or [],
        "selection_hints": {"consider_when": [], "not_for": []},
        "review": {"status": status},
        "license": {"status": "unverified", "recorded_value": "unknown"},
    }


class CapabilitySearchTests(unittest.TestCase):
    def setUp(self):
        self.records = [
            resource(
                "roughjs", "Rough.js", "rough-stuff/rough",
                domains=["graphics-rendering", "motion-graphics"],
                capabilities=["hand-drawn-style-graphics", "svg-canvas-drawing"],
                search_terms=["hand drawn SVG", "sketch graphics"],
            ),
            resource(
                "whisperx", "WhisperX", "m-bain/whisperX",
                resource_type="cli-tool",
                domains=["audio", "speech-processing"],
                capabilities=["speech-to-text", "word-level-alignment"],
                search_terms=["audio transcription", "word timestamps"],
            ),
            resource(
                "old-renderer", "Old Renderer", "example/old-renderer",
                status="deprecated",
                capabilities=["video rendering"],
            ),
        ]

    def test_search_matches_capabilities_and_ranks_phrase(self):
        results = search.search_catalog(self.records, "hand drawn SVG")
        self.assertEqual(results[0]["id"], "roughjs")
        self.assertIn("capabilities", results[0]["matched_fields"])
        self.assertIn("search_terms", results[0]["matched_fields"])

    def test_domain_and_type_filters(self):
        results = search.search_catalog(
            self.records, "speech transcription", domain="audio", resource_type="cli-tool"
        )
        self.assertEqual([item["id"] for item in results], ["whisperx"])

    def test_status_filter(self):
        results = search.search_catalog(self.records, "video rendering", status="deprecated")
        self.assertEqual([item["id"] for item in results], ["old-renderer"])

    def test_inactive_resources_are_hidden_by_default(self):
        results = search.search_catalog(self.records, "video rendering")
        self.assertEqual(results, [])
        results = search.search_catalog(self.records, "video rendering", include_inactive=True)
        self.assertEqual([item["id"] for item in results], ["old-renderer"])

    def test_no_match_returns_empty_list(self):
        self.assertEqual(search.search_catalog(self.records, "unrelated quantum topic"), [])

    def test_chinese_substring_searches_nested_hints(self):
        item = resource("caption-helper", "Caption Helper", "example/caption-helper")
        item["selection_hints"]["consider_when"] = ["适合处理视频字幕和口播文本"]
        results = search.search_catalog([item], "视频字幕")
        self.assertEqual([result["id"] for result in results], ["caption-helper"])

    def test_blank_query_and_invalid_limit_are_rejected(self):
        with self.assertRaisesRegex(ValueError, "query"):
            search.search_catalog(self.records, "   ")
        with self.assertRaisesRegex(ValueError, "Limit"):
            search.search_catalog(self.records, "animation", limit=0)

    def test_catalog_rejects_duplicate_ids(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "catalog.json"
            path.write_text(
                json.dumps({"records": [self.records[0], self.records[0]]}),
                encoding="utf-8",
            )
            with self.assertRaisesRegex(ValueError, "Duplicate resource id"):
                search.load_catalog(path)

    def test_catalog_rejects_invalid_shape(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "catalog.json"
            path.write_text(json.dumps({"items": []}), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "records array"):
                search.load_catalog(path)

    def test_default_catalog_is_searchable(self):
        records = search.load_catalog(search.DEFAULT_CATALOG)
        results = search.search_catalog(records, "speech to text", domain="speech-processing")
        self.assertTrue(results)
        self.assertEqual(results[0]["id"], "whisperx")

    def test_reviewed_upstream_entry_is_searchable_and_not_marked_tested(self):
        records = search.load_catalog(search.DEFAULT_CATALOG)
        item = next(record for record in records if record["id"] == "hyperframes")
        self.assertEqual(item["review"]["status"], "reviewed")
        self.assertFalse(item["review"]["tested_in_workflow"])
        self.assertEqual(item["license"]["status"], "verified")
        self.assertEqual(item["upstream"]["latest_release_tag"], "v0.10.46")
        results = search.search_catalog(records, "HyperFrames")
        hyperframes = next((result for result in results if result["id"] == "hyperframes"), None)
        self.assertIsNotNone(hyperframes)
        self.assertEqual(hyperframes["reviewed_at"], "2026-12-17")
        self.assertEqual(hyperframes["latest_release_tag"], "v0.10.46")
        self.assertFalse(hyperframes["tested_in_workflow"])

    def test_reference_collection_type_filter(self):
        records = search.load_catalog(search.DEFAULT_CATALOG)
        results = search.search_catalog(
            records, "motion graphics examples", resource_type="reference-collection"
        )
        self.assertEqual([result["id"] for result in results], ["awesome-code-video"])
        self.assertEqual(
            search.search_catalog(records, "awesome-code-video", resource_type="framework"), []
        )

    def test_curated_motion_references_are_discoverable_and_not_tested(self):
        records = search.load_catalog(search.DEFAULT_CATALOG)
        queries = {
            "awesome-code-video": "motion graphics examples",
            "html-video-templates": "hyperframes templates",
            "motion-graphic-style-library": "motion style system",
            "paper-cut-hyperframes-skill": "paper collage motion",
        }
        for resource_id, query in queries.items():
            with self.subTest(resource_id=resource_id):
                results = search.search_catalog(records, query)
                result = next((item for item in results if item["id"] == resource_id), None)
                self.assertIsNotNone(result)
                self.assertEqual(result["review_status"], "reviewed")
                self.assertFalse(result["tested_in_workflow"])

    def test_catalog_resource_types_match_schema(self):
        records = search.load_catalog(search.DEFAULT_CATALOG)
        schema = json.loads(
            (ROOT / "resources" / "capability-catalog.schema.json").read_text(encoding="utf-8")
        )
        allowed_types = schema["$defs"]["resource"]["properties"]["resource_type"]["enum"]
        self.assertIn("reference-collection", allowed_types)
        for record in records:
            self.assertIn(record["resource_type"], allowed_types, record["id"])

    def test_cli_json_output(self):
        with tempfile.TemporaryDirectory() as directory:
            catalog_path = Path(directory) / "catalog.json"
            catalog_path.write_text(json.dumps({"records": self.records}), encoding="utf-8")
            command = [
                sys.executable,
                str(ROOT / "tools" / "capability_search.py"),
                "audio transcription",
                "--catalog",
                str(catalog_path),
                "--json",
            ]
            result = subprocess.run(command, capture_output=True, text=True, check=True)
            output = json.loads(result.stdout)
            self.assertEqual(output["result_count"], 1)
            self.assertEqual(output["results"][0]["id"], "whisperx")


if __name__ == "__main__":
    unittest.main()
