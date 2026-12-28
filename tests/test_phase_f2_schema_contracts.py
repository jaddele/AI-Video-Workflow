"""Static contract checks. The Timeline Engine suite checks actual CLI behavior."""
from pathlib import Path
import json
import unittest
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]


class SchemaContractTests(unittest.TestCase):
    def schema(self, name):
        return json.loads((ROOT / 'resources' / name).read_bytes())

    def test_schema_ids_name_unique_existing_repository_files(self):
        ids = set()
        for path in sorted((ROOT / 'resources').glob('*.schema.json')):
            with self.subTest(path=path.name):
                data = self.schema(path.name)
                self.assertEqual(data['$schema'], 'https://json-schema.org/draft/2020-12/schema')
                identifier = data.get('$id')
                if identifier:
                    parsed = urlsplit(identifier)
                    self.assertEqual(parsed.scheme, 'https')
                    self.assertIn(parsed.netloc, {'github.com', 'raw.githubusercontent.com'})
                    self.assertFalse(parsed.query or parsed.fragment)
                    self.assertTrue(parsed.path.startswith('/jaddele/AI-Video-Workflow/'))
                    self.assertTrue(parsed.path.endswith('/main/' + path.relative_to(ROOT).as_posix()))
                    self.assertNotIn(identifier, ids)
                    ids.add(identifier)

    def test_shots_versions_declare_binding_and_legacy_rule(self):
        data = self.schema('shots.schema.json')
        self.assertEqual(data['properties']['schemaVersion']['enum'], [1, 2])
        self.assertEqual(data['properties']['cue_id_namespace']['const'], 'sourceCueId')
        rule = data['allOf'][0]
        fields = ['cue_id_namespace', 'candidate_manifest_sha256', 'approval_sha256']
        self.assertEqual(rule['then']['required'], fields)
        self.assertEqual([x['required'][0] for x in rule['else']['not']['anyOf']], fields)
