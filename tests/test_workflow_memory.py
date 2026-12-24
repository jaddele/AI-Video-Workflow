import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import workflow_memory as memory


class WorkflowMemoryTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.memory_dir = Path(self.temp.name) / "private-memory"

    def tearDown(self):
        self.temp.cleanup()

    def test_initialize_creates_two_empty_stores_and_is_idempotent(self):
        created = memory.initialize(self.memory_dir)
        self.assertEqual({path.name for path in created}, {"projects.json", "failures.json"})
        self.assertEqual(memory.initialize(self.memory_dir), [])
        self.assertEqual(memory.load_store(self.memory_dir / "projects.json", "project")["records"], [])
        self.assertEqual(memory.load_store(self.memory_dir / "failures.json", "failure")["records"], [])

    def test_record_project_and_search_compact(self):
        record_id = memory.add_project_memory(
            self.memory_dir,
            project="EP001 Context Mode",
            title="Production workflow baseline",
            summary="Use real episode production to improve the reusable video workflow instead of creating a one-off pipeline.",
            tags=["context mode", "video workflow", "iteration"],
            source="User-approved project review, 2026-12-17",
            confidence="confirmed",
            decisions=["Continue iterating the shared repository from actual production."],
            capabilities=["2D/2.5D parallax -> spatial motion graphics -> verified visual direction"],
            known_good=["Keep production steps reusable and documented."],
        )
        result = memory.search_memories(self.memory_dir, "context mode", limit=2)
        self.assertEqual(result["memory_error"], None)
        self.assertEqual(result["project_memory"][0]["id"], record_id)
        self.assertEqual(result["project_memory"][0]["confidence"], "confirmed")
        self.assertIn("reusable video workflow", result["project_memory"][0]["summary"])
        self.assertIn("2D/2.5D parallax", result["project_memory"][0]["capabilities"][0])

    def test_record_failure_and_search_chinese_terms(self):
        record_id = memory.add_failure_memory(
            self.memory_dir,
            project="ROS 2 setup",
            title="rosdep initialization blocks dependency installation",
            symptom="rosdep 初始化未完成，依赖安装被阻塞 (dependency installation was blocked).",
            cause="The rosdep source initialization step had not completed.",
            resolution="Complete the initialization step successfully before running the dependency installer.",
            prevention="Verify initialization status before moving to the install stage.",
            tags=["ROS 2", "rosdep", "dependency install"],
            source="Confirmed setup troubleshooting notes",
            confidence="confirmed",
            status="resolved",
        )
        result = memory.search_memories(self.memory_dir, "rosdep 依赖安装", limit=2)
        self.assertEqual(result["failure_memory"][0]["id"], record_id)

    def test_unconfirmed_failure_cannot_be_marked_resolved(self):
        with self.assertRaisesRegex(memory.MemoryError, "confidence=confirmed"):
            memory.add_failure_memory(
                self.memory_dir,
                project="Render",
                title="Unverified fix",
                symptom="Preview freezes.",
                cause="The cause is not known.",
                resolution="A restart appeared to help once.",
                tags=["preview", "freeze"],
                source="Unverified troubleshooting note",
                confidence="observed",
                status="resolved",
            )

    def test_hypothesis_is_not_promoted_to_confirmed(self):
        memory.add_failure_memory(
            self.memory_dir,
            project="Render",
            title="Preview stalls",
            symptom="Preview rendering stalls on a complex scene.",
            cause="The scene may be exhausting available memory.",
            resolution="Not yet confirmed; collect a short profiling sample.",
            tags=["render", "memory", "preview"],
            source="Initial troubleshooting observation",
            confidence="hypothesis",
            status="open",
        )
        result = memory.search_memories(self.memory_dir, "preview rendering")
        item = result["failure_memory"][0]
        self.assertEqual(item["confidence"], "hypothesis")
        self.assertEqual(item["status"], "open")

    def test_archived_and_obsolete_records_are_hidden(self):
        project_id = memory.add_project_memory(
            self.memory_dir,
            project="Old project",
            title="Old decision",
            summary="An archived decision.",
            tags=["archive", "old"],
            source="Test",
        )
        failure_id = memory.add_failure_memory(
            self.memory_dir,
            project="Old project",
            title="Old failure",
            symptom="A failure that no longer applies.",
            cause="An obsolete environment.",
            resolution="The environment has been replaced.",
            tags=["archive", "failure"],
            source="Test",
        )
        self.assertTrue(memory.archive_memory(self.memory_dir, project_id))
        self.assertTrue(memory.archive_memory(self.memory_dir, failure_id))
        result = memory.search_memories(self.memory_dir, "archive")
        self.assertEqual(result["project_memory"], [])
        self.assertEqual(result["failure_memory"], [])

    def test_all_query_terms_must_match(self):
        memory.add_project_memory(
            self.memory_dir,
            project="Video",
            title="Motion graphics",
            summary="Reusable animation patterns.",
            tags=["animation"],
            source="Test",
        )
        result = memory.search_memories(self.memory_dir, "motion robotics")
        self.assertEqual(result["project_memory"], [])

    def test_duplicate_ids_are_rejected(self):
        memory.initialize(self.memory_dir)
        path = self.memory_dir / "projects.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        record = {
            "id": "duplicate",
            "record_type": "project",
            "project": "P",
            "title": "T",
            "summary": "S",
            "tags": ["tag"],
            "confidence": "observed",
            "status": "active",
            "created_at": "2026-12-17",
            "updated_at": "2026-12-17",
            "source": "Test",
        }
        data["records"] = [record, record]
        path.write_text(json.dumps(data), encoding="utf-8")
        with self.assertRaisesRegex(memory.MemoryError, "duplicate id"):
            memory.load_store(path, "project")

    def test_corrupt_project_store_does_not_hide_failure_matches(self):
        memory.add_failure_memory(
            self.memory_dir,
            project="Audio",
            title="Subtitle offset",
            symptom="Subtitle timestamps drift from the audio.",
            cause="The source and output time bases differ.",
            resolution="Normalize timestamps against the locked audio timeline.",
            tags=["subtitle", "audio", "timeline"],
            source="Test",
        )
        (self.memory_dir / "projects.json").write_text("{broken", encoding="utf-8")
        result = memory.search_memories(self.memory_dir, "subtitle audio")
        self.assertIn("project:", result["memory_error"])
        self.assertEqual(len(result["failure_memory"]), 1)

    def test_missing_memory_directory_is_empty_and_not_an_error(self):
        result = memory.search_memories(self.memory_dir, "anything")
        self.assertEqual(result["project_memory"], [])
        self.assertEqual(result["failure_memory"], [])
        self.assertIsNone(result["memory_error"])

    def test_zero_limit_does_not_read_memory_files(self):
        self.memory_dir.mkdir(parents=True)
        (self.memory_dir / "projects.json").write_text("{broken", encoding="utf-8")
        result = memory.search_memories(self.memory_dir, "anything", limit=0)
        self.assertEqual(result["project_memory"], [])
        self.assertIsNone(result["memory_error"])

    def test_compact_results_clip_long_text(self):
        memory.add_project_memory(
            self.memory_dir,
            project="Video",
            title="Long note",
            summary="x" * 600,
            tags=["long"],
            source="Test",
        )
        result = memory.search_memories(self.memory_dir, "long")
        self.assertLessEqual(len(result["project_memory"][0]["summary"]), 220)

    def test_update_failure_can_promote_hypothesis_after_verification(self):
        record_id = memory.add_failure_memory(
            self.memory_dir,
            project="Render",
            title="Preview stalls",
            symptom="Preview stalls on a complex scene.",
            cause="The cause is not known yet.",
            resolution="Not yet resolved.",
            tags=["preview", "render"],
            source="Initial reproduction",
            confidence="hypothesis",
            status="open",
        )
        self.assertTrue(memory.update_memory(
            self.memory_dir,
            record_id,
            updates={
                "cause": "The preview renderer was processing hidden layers.",
                "resolution": "Disable hidden layers during preview generation.",
                "confidence": "confirmed",
                "status": "resolved",
                "last_confirmed": memory.today(),
            },
            append_values={"tags": ["hidden layers"]},
        ))
        result = memory.search_memories(self.memory_dir, "preview hidden layers")
        item = result["failure_memory"][0]
        self.assertEqual(item["confidence"], "confirmed")
        self.assertEqual(item["status"], "resolved")
        self.assertIn("hidden layers", item["tags"])

    def test_update_project_appends_capability_without_duplicates(self):
        record_id = memory.add_project_memory(
            self.memory_dir,
            project="Video",
            title="Reusable capability",
            summary="Keep a concise project baseline.",
            tags=["video"],
            capabilities=["timeline -> Timeline Engine -> verified"],
            source="Approved project note",
        )
        memory.update_memory(
            self.memory_dir,
            record_id,
            updates={"summary": "Updated stable project baseline."},
            append_values={
                "capabilities": [
                    "timeline -> Timeline Engine -> verified",
                    "2D parallax -> Motion Canvas -> candidate",
                ],
                "decisions": ["Keep the preview lightweight."],
            },
        )
        record = memory.find_memory(self.memory_dir, record_id)
        self.assertEqual(len(record["capabilities"]), 2)
        self.assertEqual(record["summary"], "Updated stable project baseline.")

    def test_memory_schemas_are_valid_json(self):
        project = json.loads((ROOT / "resources" / "project-memory.schema.json").read_text(encoding="utf-8"))
        failure = json.loads((ROOT / "resources" / "failure-memory.schema.json").read_text(encoding="utf-8"))
        self.assertIn("capabilities", project["properties"]["records"]["items"]["properties"])
        self.assertIn("symptom", failure["properties"]["records"]["items"]["properties"])

    def test_archive_unknown_id_returns_false(self):
        self.assertFalse(memory.archive_memory(self.memory_dir, "missing"))

    def test_cli_init_record_search_and_show(self):
        def run(*args):
            return subprocess.run(
                [sys.executable, str(ROOT / "tools" / "workflow_memory.py"), "--memory-dir", str(self.memory_dir), *args],
                capture_output=True,
                text=True,
                check=True,
            )
        run("init")
        result = run(
            "record-project",
            "--project", "EP001",
            "--title", "Spatial motion baseline",
            "--summary", "Prefer illustrated 2D and 2.5D layers with parallax for this project.",
            "--tag", "spatial motion",
            "--tag", "illustration",
            "--capability", "2D/2.5D parallax -> spatial motion graphics -> verified",
            "--source", "Approved project brief",
        )
        self.assertIn("Recorded project memory", result.stdout)
        search = run("search", "spatial motion", "--json")
        payload = json.loads(search.stdout)
        self.assertEqual(len(payload["project_memory"]), 1)
        record_id = payload["project_memory"][0]["id"]
        shown = run("show", record_id)
        self.assertIn('"record_type": "project"', shown.stdout)


if __name__ == "__main__":
    unittest.main()
