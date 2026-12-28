import datetime as dt
import json
import os
import sys
import tempfile
import unittest
import urllib.error
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import capability_discovery as discovery
import workflow_memory as memory


def repo_item(name="demo/tool", description="A demo animation tool"):
    return {
        "full_name": name,
        "private": False,
        "visibility": "public",
        "name": name.split("/")[-1],
        "html_url": f"https://github.com/{name}",
        "description": description,
        "stargazers_count": 123,
        "forks_count": 12,
        "language": "TypeScript",
        "license": {"spdx_id": "MIT", "name": "MIT License"},
        "updated_at": "2026-12-17T00:00:00Z",
        "pushed_at": "2026-12-16T00:00:00Z",
        "archived": False,
        "topics": ["animation", "video"],
        "default_branch": "main",
    }


class FakeResponse:
    def __init__(self, payload):
        self.payload = json.dumps(payload).encode("utf-8")
        self.headers = {"X-RateLimit-Remaining": "8"}

    def __enter__(self):
        return self

    def __exit__(self, *args):
        return False

    def read(self):
        return self.payload


class CapabilityDiscoveryTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.cache_dir = Path(self.temp.name) / "cache"
        self.memory_dir = Path(self.temp.name) / "memory"
        self.records = []

    def tearDown(self):
        self.temp.cleanup()

    def response(self, *items):
        return FakeResponse({"items": list(items), "incomplete_results": False})

    def call_discover(self, **kwargs):
        return discovery.discover(
            "spatial motion graphics",
            self.records,
            cache_dir=self.cache_dir,
            memory_dir=self.memory_dir,
            **kwargs,
        )

    def test_local_match_short_circuits_network(self):
        self.records = [{
            "id": "spatial-motion",
            "name": "Spatial Motion",
            "repository": "example/spatial-motion",
            "resource_type": "library",
            "domains": ["motion-graphics"],
            "capabilities": ["spatial motion graphics"],
            "search_terms": ["spatial motion graphics"],
            "selection_hints": {},
            "review": {"status": "reviewed"},
            "license": {"status": "verified", "recorded_value": "MIT"},
        }]
        with mock.patch.object(discovery.urllib.request, "urlopen", side_effect=AssertionError("network call")):
            result = self.call_discover()
        self.assertEqual(result["source"], "catalog")
        self.assertEqual(result["local_results"][0]["id"], "spatial-motion")
        self.assertFalse(result["network_requested"])

    def test_no_local_match_makes_one_github_request_and_caches(self):
        with mock.patch.object(discovery.urllib.request, "urlopen", return_value=self.response(repo_item())) as request:
            result = self.call_discover()
        self.assertEqual(request.call_count, 1)
        self.assertEqual(result["source"], "github_live")
        self.assertEqual(result["github_results"][0]["full_name"], "demo/tool")
        self.assertEqual(result["github_results"][0]["review_status"], "candidate")
        self.assertTrue(list(self.cache_dir.glob("*.json")))

    def test_github_search_omits_non_public_repositories(self):
        private = dict(repo_item("example/private"), private=True)
        internal = dict(repo_item("example/internal"), visibility="internal")
        unknown = repo_item("example/unknown")
        del unknown["visibility"]
        response = self.response(repo_item(), private, internal, unknown)
        with mock.patch.object(discovery.urllib.request, "urlopen", return_value=response):
            result = self.call_discover()
        self.assertIn("is:public", result["github_search_query"])
        self.assertEqual([item["full_name"] for item in result["github_results"]], ["demo/tool"])

    def test_portable_default_does_not_read_configured_memory(self):
        with mock.patch.dict(os.environ, {"AI_VIDEO_WORKFLOW_MEMORY_DIR": str(self.memory_dir)}):
            with mock.patch.object(memory, "search_memories") as search:
                result = discovery.discover("spatial motion graphics", [], cache_dir=self.cache_dir, offline=True)
                search.assert_not_called()
                discovery.discover("motion", [], cache_dir=self.cache_dir, offline=True,
                                   memory_dir=self.memory_dir, memory_limit=0)
                search.assert_not_called()
        self.assertEqual(result["project_memory"], [])
        self.assertEqual(result["failure_memory"], [])
        self.assertIsNone(result["memory_error"])

    def test_positive_memory_limit_requires_explicit_directory(self):
        with self.assertRaisesRegex(ValueError, "explicitly authorized memory directory"):
            discovery.discover("spatial motion graphics", [], cache_dir=self.cache_dir, memory_limit=2)

    def test_fresh_cache_prevents_second_network_request(self):
        with mock.patch.object(discovery.urllib.request, "urlopen", return_value=self.response(repo_item())) as request:
            first = self.call_discover()
            second = self.call_discover()
        self.assertEqual(request.call_count, 1)
        self.assertEqual(first["source"], "github_live")
        self.assertEqual(second["source"], "github_cache")
        self.assertTrue(second["cache"]["hit"])
        self.assertFalse(second["cache"]["stale"])

    def test_offline_uses_stale_cache_without_network(self):
        with mock.patch.object(discovery.urllib.request, "urlopen", return_value=self.response(repo_item())):
            self.call_discover()
        cache_file = next(self.cache_dir.glob("*.json"))
        cached = json.loads(cache_file.read_text(encoding="utf-8"))
        cached["expires_at"] = "2000-01-01T00:00:00Z"
        cache_file.write_text(json.dumps(cached), encoding="utf-8")
        with mock.patch.object(discovery.urllib.request, "urlopen", side_effect=AssertionError("network call")) as request:
            result = self.call_discover(offline=True)
        self.assertEqual(request.call_count, 0)
        self.assertTrue(result["cache"]["stale"])
        self.assertEqual(result["source"], "github_cache")

    def test_network_failure_falls_back_to_stale_cache(self):
        with mock.patch.object(discovery.urllib.request, "urlopen", return_value=self.response(repo_item())):
            self.call_discover()
        cache_file = next(self.cache_dir.glob("*.json"))
        cached = json.loads(cache_file.read_text(encoding="utf-8"))
        cached["expires_at"] = "2000-01-01T00:00:00Z"
        cache_file.write_text(json.dumps(cached), encoding="utf-8")
        with mock.patch.object(
            discovery.urllib.request,
            "urlopen",
            side_effect=urllib.error.URLError("offline"),
        ):
            result = self.call_discover(refresh=True)
        self.assertEqual(result["source"], "github_cache")
        self.assertTrue(result["cache"]["stale"])
        self.assertIn("request failed", result["error"])

    def test_cache_does_not_store_token(self):
        with mock.patch.dict(os.environ, {"GITHUB_TOKEN": "secret-test-token"}):
            with mock.patch.object(discovery.urllib.request, "urlopen", return_value=self.response(repo_item())) as request:
                self.call_discover()
        request_object = request.call_args.args[0]
        self.assertEqual(request_object.get_header("Authorization"), "Bearer secret-test-token")
        cache_text = next(self.cache_dir.glob("*.json")).read_text(encoding="utf-8")
        self.assertNotIn("secret-test-token", cache_text)

    def test_query_and_language_validation(self):
        with self.assertRaisesRegex(ValueError, "at most"):
            discovery.build_search_query("one two three four five six seven eight nine")
        with self.assertRaisesRegex(ValueError, "Invalid --language"):
            discovery.build_search_query("animation", language="Python stars:>999")
        with self.assertRaisesRegex(ValueError, "negative"):
            discovery.build_search_query("animation", min_stars=-1)

    def test_result_is_compact_and_keeps_license_uncertainty(self):
        item = repo_item()
        item["license"] = None
        compact = discovery.compact_repository(item)
        self.assertEqual(compact["license_status"], "unverified")
        self.assertNotIn("owner", compact)
        self.assertNotIn("open_issues_count", compact)
        self.assertEqual(compact["review_status"], "candidate")

    def test_corrupt_cache_is_ignored_and_refetched(self):
        query = discovery.build_search_query("spatial motion graphics")
        path = discovery.cache_path(self.cache_dir, query, sort="best-match", order="desc", limit=5)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("{broken", encoding="utf-8")
        with mock.patch.object(discovery.urllib.request, "urlopen", return_value=self.response(repo_item())) as request:
            result = self.call_discover()
        self.assertEqual(request.call_count, 1)
        self.assertEqual(result["source"], "github_live")

    def test_limit_is_bounded(self):
        with self.assertRaisesRegex(ValueError, "between 1 and"):
            self.call_discover(limit=100)

    def test_refresh_also_queries_even_with_local_match(self):
        self.records = [{
            "id": "spatial-motion",
            "name": "Spatial Motion",
            "repository": "example/spatial-motion",
            "resource_type": "library",
            "domains": ["motion-graphics"],
            "capabilities": ["spatial motion graphics"],
            "search_terms": ["spatial motion graphics"],
            "selection_hints": {},
            "review": {"status": "reviewed"},
            "license": {"status": "verified", "recorded_value": "MIT"},
        }]
        with mock.patch.object(discovery.urllib.request, "urlopen", return_value=self.response(repo_item())) as request:
            result = self.call_discover(refresh=True)
        self.assertEqual(request.call_count, 1)
        self.assertEqual(result["source"], "catalog+github_live")

    def test_discovery_includes_private_memory_and_keeps_local_short_circuit(self):
        self.records = [{
            "id": "spatial-motion",
            "name": "Spatial Motion",
            "repository": "example/spatial-motion",
            "resource_type": "library",
            "domains": ["motion-graphics"],
            "capabilities": ["spatial motion graphics"],
            "search_terms": ["spatial motion graphics"],
            "selection_hints": {},
            "review": {"status": "reviewed"},
            "license": {"status": "verified", "recorded_value": "MIT"},
        }]
        memory.add_project_memory(
            self.memory_dir,
            project="EP001",
            title="Spatial motion direction",
            summary="Use illustrated 2D and 2.5D layers with camera parallax.",
            tags=["spatial motion graphics", "illustration"],
            source="Approved visual brief",
            confidence="confirmed",
        )
        memory.add_failure_memory(
            self.memory_dir,
            project="EP001",
            title="Spatial motion preview overload",
            symptom="Spatial motion graphics preview becomes slow with too many layers.",
            cause="The preview contains more active layers than needed for review.",
            resolution="Disable nonessential layers for preview and restore them for final output.",
            tags=["spatial motion graphics", "preview", "render"],
            source="Confirmed production note",
            confidence="confirmed",
        )
        with mock.patch.object(discovery.urllib.request, "urlopen", side_effect=AssertionError("network call")) as request:
            result = self.call_discover()
        self.assertEqual(request.call_count, 0)
        self.assertEqual(result["source"], "catalog")
        self.assertEqual(result["project_memory"][0]["project"], "EP001")
        self.assertEqual(result["failure_memory"][0]["project"], "EP001")
        self.assertIsNone(result["memory_error"])

    def test_corrupt_memory_does_not_block_catalog_search(self):
        self.records = [{
            "id": "spatial-motion",
            "name": "Spatial Motion",
            "repository": "example/spatial-motion",
            "resource_type": "library",
            "domains": ["motion-graphics"],
            "capabilities": ["spatial motion graphics"],
            "search_terms": ["spatial motion graphics"],
            "selection_hints": {},
            "review": {"status": "reviewed"},
            "license": {"status": "verified", "recorded_value": "MIT"},
        }]
        self.memory_dir.mkdir(parents=True)
        (self.memory_dir / "projects.json").write_text("{broken", encoding="utf-8")
        with mock.patch.object(discovery.urllib.request, "urlopen", side_effect=AssertionError("network call")):
            result = self.call_discover()
        self.assertEqual(result["local_results"][0]["id"], "spatial-motion")
        self.assertIn("project:", result["memory_error"])

    def test_memory_limit_is_bounded(self):
        with self.assertRaisesRegex(ValueError, "Memory limit"):
            self.call_discover(memory_limit=6)

    def test_always_discover_queries_even_with_local_match(self):
        self.records = [{
            "id": "spatial-motion",
            "name": "Spatial Motion",
            "repository": "example/spatial-motion",
            "resource_type": "library",
            "domains": ["motion-graphics"],
            "capabilities": ["spatial motion graphics"],
            "search_terms": ["spatial motion graphics"],
            "selection_hints": {},
            "review": {"status": "reviewed"},
            "license": {"status": "verified", "recorded_value": "MIT"},
        }]
        with mock.patch.object(discovery.urllib.request, "urlopen", return_value=self.response(repo_item())) as request:
            result = self.call_discover(always_discover=True)
        self.assertEqual(request.call_count, 1)
        self.assertEqual(result["source"], "catalog+github_live")
        self.assertEqual(len(result["local_results"]), 1)
        self.assertEqual(len(result["github_results"]), 1)


if __name__ == "__main__":
    unittest.main()
