"""Synthetic, offline contract tests. No private repository or credential is used."""
import copy
import hashlib
import io
import json
import os
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest.mock import Mock, call, patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import personal_memory as api

EXAMPLE = (ROOT / "templates/personal-memory-integration.example.yaml").read_bytes()
ENABLED = EXAMPLE.replace(b"enabled: false", b"enabled: true")
REVISION = "b" * 40
ENTRY = "example/start-here.md"


class ManifestTests(unittest.TestCase):
    def setUp(self):
        self.data = api.parse_manifest(EXAMPLE)

    def test_public_template_and_enabled_shape(self):
        self.assertEqual(set(self.data), {"schema_version", "integration", "storage"})
        self.assertEqual(set(self.data["integration"]), {
            "id", "enabled", "public_workflow_repository", "recovery_entrypoint", "recovery_authority",
        })
        self.assertEqual(set(self.data["storage"]), {"canonical_source", "local_working_copy"})
        self.assertIs(self.data["integration"]["enabled"], False)
        self.assertEqual(self.data["integration"]["recovery_authority"], "this_private_repository")
        api.validate_manifest(self.data)
        enabled = api.parse_manifest(ENABLED)
        self.assertIs(enabled["integration"]["enabled"], True)
        api.validate_manifest(enabled)

    def test_schema_keywords_are_supported(self):
        def visit(rule):
            self.assertFalse(rule.keys() - {
                "$schema", "title", "description", "type", "properties", "required",
                "additionalProperties", "const", "pattern", "default",
            })
            if rule["type"] == "object":
                self.assertIs(rule["additionalProperties"], False)
                self.assertEqual(set(rule["properties"]), set(rule["required"]))
                for child in rule["properties"].values():
                    visit(child)
        visit(json.loads(api.SCHEMA.read_text(encoding="utf-8")))

    def test_missing_wrong_type_and_extra_at_every_level(self):
        for section in (None, "integration", "storage"):
            fields = self.data[section] if section else self.data
            for key in fields:
                for mutation in ("missing", "wrong_type"):
                    with self.subTest(section=section, key=key, mutation=mutation):
                        data = copy.deepcopy(self.data)
                        target = data[section] if section else data
                        if mutation == "missing":
                            del target[key]
                        else:
                            target[key] = {"enabled": "false", "schema_version": True}.get(key, 1)
                        with self.assertRaises(api.InvalidManifest):
                            api.validate_manifest(data)
            data = copy.deepcopy(self.data)
            (data[section] if section else data)["unexpected"] = False
            with self.assertRaisesRegex(api.InvalidManifest, "UNKNOWN_FIELD"):
                api.validate_manifest(data)

    def test_wrong_integration_storage_and_empty_values(self):
        for section, key, value in [
            ("integration", "id", "some-other-project"),
            ("integration", "public_workflow_repository", "  "),
            ("integration", "recovery_authority", "https://example.invalid"),
            ("storage", "canonical_source", "local"),
            ("storage", "local_working_copy", "required"),
        ]:
            with self.subTest(key=key):
                data = copy.deepcopy(self.data)
                data[section][key] = value
                with self.assertRaises(api.InvalidManifest):
                    api.validate_manifest(data)

    def test_entrypoint_is_a_literal_relative_git_path(self):
        for path in ("start.md", "文档/导读.md", "v1.2/notes/.intro", "a..b"):
            self.data["integration"]["recovery_entrypoint"] = path
            api.validate_manifest(self.data)
        for path in ("", ".", "..", "./intro", "x/../y", "x/.", "x/..", "/root", "//host/path",
                     "C:/a", r"C:\a", r"\\host\share", r"a\..\b", "~/a", "https://example.invalid",
                     "file:///a", "x//y", "x/", "a/%2E%2E/b", "a%252fb", "a?x", "a#x",
                     "a\n", "a\x00b", "a\tb", "a/ ./b", "a /../b", "\x07b"):
            with self.subTest(path=path):
                self.data["integration"]["recovery_entrypoint"] = path
                with self.assertRaisesRegex(api.InvalidManifest, "recovery_entrypoint"):
                    api.validate_manifest(self.data)

    def test_entrypoint_rejects_all_c1_controls(self):
        for code in range(0x80, 0xA0):
            with self.subTest(code=f"U+{code:04X}"):
                self.data["integration"]["recovery_entrypoint"] = f"文档/导{chr(code)}读.md"
                with self.assertRaisesRegex(api.InvalidManifest, "recovery_entrypoint"):
                    api.validate_manifest(self.data)

    def test_invalid_documents_do_not_fall_back(self):
        for raw in (b"", b"\xff", b"---\n" + ENABLED, ENABLED + b"\nschema_version: 1",
                    ENABLED.replace(b"enabled: true", b"enabled: true\n  enabled: false"),
                    ENABLED.replace(b"true", b"!!bool true"), ENABLED.replace(b"true", b'"true"'),
                    ENABLED.replace(b"true", b"yes"), ENABLED.replace(b"true", b"*alias"),
                    ENABLED.replace(b"true", b"1"), ENABLED + b" " * 65537):
            with self.assertRaises(api.InvalidManifest):
                api.validate_manifest(api.parse_manifest(raw))


class ConnectionTests(unittest.TestCase):
    def setUp(self):
        self.remote = Mock(spec=api.Remote)
        self.remote.resolve_commit.return_value = REVISION
        self.handler = Mock(return_value=True)

    def connect(self, *blobs, **options):
        self.remote.read_blob.side_effect = blobs
        return api.connect(self.remote, authorized=True, recover=self.handler, **options)

    def test_portable_is_inert_even_with_local_cache(self):
        with tempfile.TemporaryDirectory() as directory:
            cache = Path(directory) / ".workflow-memory"
            cache.mkdir()
            (cache / "projects.json").write_text("[]", encoding="utf-8")
            (cache / "README.md").write_text("synthetic", encoding="utf-8")
            with patch.dict(os.environ, {"AI_VIDEO_WORKFLOW_MEMORY_DIR": str(cache)}), \
                    patch.object(Path, "open", side_effect=AssertionError("local read")), \
                    patch.object(Path, "glob", side_effect=AssertionError("scan")):
                for status in (api.connect(), api.connect(self.remote),
                               api.connect(self.remote, authorized="true")):
                    self.assertEqual(status, api.Status("PORTABLE", "NO_OPT_IN"))
                    self.assertTrue(status.can_proceed(requires_personal=False))
                    self.assertFalse(status.can_proceed(requires_personal=True))
            self.assertEqual(sorted(p.name for p in cache.iterdir()), ["README.md", "projects.json"])
        self.assertEqual(self.remote.mock_calls, [])

    def test_explicit_denial_never_calls_remote(self):
        status = api.connect(self.remote, authorized=False, recover=self.handler)
        self.assertEqual(status, api.Status("PORTABLE", "NO_OPT_IN"))
        self.assertEqual(self.remote.mock_calls, [])
        self.handler.assert_not_called()

    def test_authorized_missing_remote_blocks_only_personal_work(self):
        with patch.object(Path, "open", side_effect=AssertionError("local read")), \
                patch.object(Path, "glob", side_effect=AssertionError("scan")), \
                patch.object(os, "scandir", side_effect=AssertionError("directory lookup")):
            status = api.connect(remote=None, authorized=True, recover=self.handler)
        self.assertEqual(status, api.Status("BLOCKED", "REMOTE_UNAVAILABLE"))
        self.assertTrue(status.can_proceed(requires_personal=False))
        self.assertFalse(status.can_proceed(requires_personal=True))
        self.handler.assert_not_called()

    def test_missing_or_disabled_reads_only_manifest(self):
        for blob, reason in [(None, "NO_MANIFEST"), (EXAMPLE, "DISABLED")]:
            self.remote.reset_mock()
            self.assertEqual(self.connect(blob), api.Status("PORTABLE", reason))
            self.remote.read_blob.assert_called_once_with(REVISION, "integrations/ai-video-workflow.yaml")
            self.handler.assert_not_called()

    def test_follow_changed_entry_at_pinned_revision(self):
        for path in (ENTRY, "different/entry.md"):
            self.remote.reset_mock()
            self.handler.reset_mock()
            status = self.connect(ENABLED.replace(ENTRY.encode(), path.encode()), b"synthetic instructions")
            self.assertEqual(status.context, "PERSONAL")
            self.assertTrue(status.can_proceed(requires_personal=True))
            self.assertEqual(self.remote.mock_calls, [
                call.resolve_commit(), call.read_blob(REVISION, api.MANIFEST), call.read_blob(REVISION, path),
            ])
            self.handler.assert_called_once_with(REVISION, b"synthetic instructions")

    def test_unavailable_blocks_only_dependent_tasks(self):
        for blobs in [(TimeoutError(),), (PermissionError(),), (ENABLED, OSError()),
                      (ENABLED, None), (ENABLED, b" ")]:
            self.remote.reset_mock()
            status = self.connect(*blobs)
            self.assertEqual(status.context, "BLOCKED")
            self.assertFalse(status.can_proceed(requires_personal=True))
            self.assertTrue(status.can_proceed(requires_personal=False))
            self.assertEqual(self.remote.read_blob.call_count, len(blobs))
            self.handler.assert_not_called()

    def test_unverified_revision_and_unavailable_connection(self):
        for bad in ("main", "0" * 40, "a" * 7, None):
            self.remote.resolve_commit.return_value = bad
            self.assertEqual(self.connect().reason, "UNVERIFIED_REVISION")
        self.remote.resolve_commit.side_effect = OSError()
        self.assertEqual(self.connect().reason, "REMOTE_UNAVAILABLE")
        self.remote.read_blob.assert_not_called()

    def test_reject_before_entry_read(self):
        for blob, reason in [(ENABLED.replace(b"version: 1", b"version: 2"), "UNSUPPORTED_VERSION"),
                             (ENABLED.replace(ENTRY.encode(), b"../file"), "INVALID_VALUE:recovery_entrypoint"),
                             (b"not a mapping", "INVALID_YAML_PROFILE")]:
            self.remote.reset_mock()
            self.assertEqual(self.connect(blob), api.Status("BLOCKED", reason))
            self.remote.read_blob.assert_called_once_with(REVISION, api.MANIFEST)
            self.handler.assert_not_called()

    def test_new_authority_requires_host_support(self):
        blob = ENABLED.replace(b"this_private_repository", b"future_contract")
        api.validate_manifest(api.parse_manifest(blob))
        self.assertEqual(self.connect(blob).reason, "UNSUPPORTED_AUTHORITY")
        self.handler.assert_not_called()
        self.assertEqual(self.connect(blob, b"example", authority="future_contract").context, "PERSONAL")

    def test_readability_alone_is_not_recovery(self):
        self.remote.read_blob.return_value = ENABLED
        self.assertEqual(api.connect(self.remote, authorized=True).reason, "NO_RECOVERY_HANDLER")
        for result in (None, False, "success", 1):
            self.handler.return_value = result
            self.assertEqual(self.connect(ENABLED, b"text").reason, "RECOVERY_UNCONFIRMED")

    def test_no_private_content_in_output_or_files(self):
        marker = "synthetic-sensitive-value"
        output = io.StringIO()
        self.handler.side_effect = RuntimeError(marker)
        with redirect_stdout(output), redirect_stderr(output), \
                patch.object(Path, "write_bytes", side_effect=AssertionError("write")), \
                patch.object(Path, "write_text", side_effect=AssertionError("write")):
            for status in (self.connect(ENABLED, marker.encode()), self.connect(OSError(marker)),
                           self.connect(ENABLED + b"\nunknown: " + marker.encode())):
                self.assertEqual(status.context, "BLOCKED")
                self.assertNotIn(marker, repr(status))
        self.assertEqual(output.getvalue(), "")


class RoleTests(unittest.TestCase):
    LEDGER_BASE = "6bcac3f7aa01bdc7572bc2396e58971c27dc0e7d"
    ID_PREFIX = "https://github.com/jaddele/AI-Video-Workflow/blob/main/"
    V1 = "resources/production-cost-ledger-v1.schema.json"
    V2 = "resources/production-cost-ledger.schema.json"

    def test_legacy_ledger_preserves_original_contract(self):
        schema = json.loads((ROOT / self.V1).read_bytes())
        original = None
        if (ROOT / ".git").exists():
            try:
                original = subprocess.check_output(
                    ["git", "show", f"{self.LEDGER_BASE}:{self.V2}"], cwd=ROOT,
                    env={**os.environ, "GIT_NO_LAZY_FETCH": "1"}, stderr=subprocess.PIPE,
                )
            except subprocess.CalledProcessError:
                if subprocess.check_output(["git", "rev-parse", "--is-shallow-repository"], cwd=ROOT).strip() != b"true":
                    raise
        if original is not None:
            expected = json.loads(original)
            self.assertEqual(expected["$id"], self.ID_PREFIX + self.V2)
            expected["$id"] = self.ID_PREFIX + self.V1
            self.assertEqual(schema, expected)
        else:
            # Exports and shallow CI checkouts: compare the baseline rules without fetching history.
            rules = {key: value for key, value in schema.items() if key != "$id"}
            canonical = json.dumps(rules, sort_keys=True, separators=(",", ":")).encode()
            self.assertEqual(hashlib.sha256(canonical).hexdigest(),
                             "66448e59a33d3fca4eb4b45abeb796800fa8d5a8eca85a7a8432298991201596")
        self.assertEqual(schema["properties"]["ledger_version"], {"const": "1.0.0"})
        legacy = ["DIRECTOR", "EXECUTOR"]
        self.assertEqual(schema["$defs"]["aiUsage"]["properties"]["role"]["enum"], legacy)
        self.assertEqual(schema["$defs"]["phaseTime"]["properties"]["role"]["enum"], legacy + ["CREATOR"])

    def test_ledger_schema_ids_are_unique(self):
        v1, v2 = (json.loads((ROOT / path).read_bytes()) for path in (self.V1, self.V2))
        self.assertNotEqual(v1["$id"], v2["$id"])

    def test_v1_ledger_id_matches_location(self):
        self.assertEqual(json.loads((ROOT / self.V1).read_bytes())["$id"], self.ID_PREFIX + self.V1)

    def test_v2_ledger_id_matches_location(self):
        self.assertEqual(json.loads((ROOT / self.V2).read_bytes())["$id"], self.ID_PREFIX + self.V2)

    def test_ledger_versions_are_mutually_exclusive(self):
        for suffix, expected in (("-v1", "1.0.0"), ("", "2.0.0")):
            schema = json.loads((ROOT / f"resources/production-cost-ledger{suffix}.schema.json").read_bytes())
            self.assertIn("ledger_version", schema["required"])
            for version in ("1.0.0", "2.0.0", "3.0.0"):
                with self.subTest(schema=expected, version=version):
                    self.assertEqual(schema["properties"]["ledger_version"]["const"] == version,
                                     version == expected)
            for field, record in (("ai_usage", "aiUsage"), ("phase_time", "phaseTime")):
                self.assertEqual(schema["properties"][field]["items"]["$ref"], f"#/$defs/{record}")
                self.assertIn("role", schema["$defs"][record]["required"])
                roles = schema["$defs"][record]["properties"]["role"]["enum"]
                self.assertEqual("PRODUCER" in roles, expected == "2.0.0")
                self.assertEqual("EXECUTOR" in roles, expected == "1.0.0")

    def test_blank_ledger_matches_v2_structure(self):
        schema = json.loads((ROOT / "resources/production-cost-ledger.schema.json").read_bytes())
        template = json.loads((ROOT / "templates/production-cost-ledger.template.json").read_bytes())
        self.assertEqual(template["ledger_version"], "2.0.0")
        for rule, obj in ((schema, template), (schema["properties"]["final_quality"], template["final_quality"])):
            self.assertIsInstance(obj, dict)
            self.assertEqual(set(obj), set(rule["required"]))
            self.assertFalse(rule["additionalProperties"])
            for field, value in obj.items():
                spec = rule["properties"][field]
                if "$ref" in spec:
                    spec = schema["$defs"][spec["$ref"].split("/")[-1]]
                with self.subTest(field=field):
                    if "const" in spec:
                        self.assertEqual(value, spec["const"])
                    elif "enum" in spec:
                        self.assertIn(value, spec["enum"])
                    elif "anyOf" in spec:
                        self.assertIn({"const": value}, spec["anyOf"])
                    elif spec["type"] == "array":
                        self.assertEqual(value, [])
                    elif spec["type"] == "object":
                        self.assertIsInstance(value, dict)
                    else:
                        self.assertEqual(spec["type"], "string")
                        self.assertIsInstance(value, str)
                        self.assertGreaterEqual(len(value), spec.get("minLength", 0))
                        if "pattern" in spec:
                            self.assertRegex(value, spec["pattern"])

    def test_ledger_and_template_share_role_contract(self):
        schema = json.loads((ROOT / "resources/production-cost-ledger.schema.json").read_text(encoding="utf-8"))
        template = json.loads((ROOT / "templates/production-cost-ledger.template.json").read_text(encoding="utf-8"))
        self.assertEqual(template["ledger_version"], schema["properties"]["ledger_version"]["const"])
        for record in ("aiUsage", "phaseTime"):
            self.assertEqual(set(schema["$defs"][record]["properties"]["role"]["enum"]),
                             {"CREATOR", "PRODUCER", "DIRECTOR", "REVIEWER"})
