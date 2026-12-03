"""Meaningful regressions: stale master, bad links, tampering, unsafe recovery."""
import json
from pathlib import Path
import sys
import tempfile
import unittest
import zipfile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import hub


class HubTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.base = Path(self.temp.name)
        self.root = self.base / 'repo'
        (self.root / 'docs').mkdir(parents=True)
        (self.root / 'chapters').mkdir()
        (self.root / 'docs/master-order.json').write_text(json.dumps({
            'version': '1.0.0', 'chapters': [{'id': 'cap-one', 'title': 'One', 'path': 'chapters/one.md'}]
        }), encoding='utf-8')
        (self.root / 'chapters/one.md').write_text('# One\n\nID: CH-ONE\n\n[Two](two.md#two)\n', encoding='utf-8')
        (self.root / 'chapters/two.md').write_text('# Two\n\n**ID:** CH-TWO\n\nEvidence.\n', encoding='utf-8')
        (self.root / 'docs/navigation.md').write_text('# Navigation\n\nID: TEST-NAV\n', encoding='utf-8')
        (self.root / 'RETOMADA.md').write_text('# Resume\n\nID: TEST-RESUME\n', encoding='utf-8')
        (self.root / 'fontes').mkdir()
        turns = [19, 3, 2, 5, 3, 4, 1, 2, 3, 3, 1, 3]
        self.corpus = {'sources': []}
        for number, turn_count in enumerate(turns, start=1):
            identifier = f'F{number:02d}'
            relative = f'fontes/{identifier}.md'
            (self.root / relative).write_text(f'# Source\n\nID: {identifier}\n', encoding='utf-8')
            self.corpus['sources'].append({
                'id': identifier, 'thread_id': f'thread-{number}', 'path': relative,
                'turns': turn_count, 'pages': 3 if number == 1 else 1,
            })
        self.write_corpus()

    def write_corpus(self):
        (self.root / 'fontes/corpus.json').write_text(json.dumps(self.corpus), encoding='utf-8')

    def write_master(self):
        (self.root / 'PLANO-MESTRE.md').write_bytes(hub.render_master(self.root).encode('utf-8'))

    def test_check_accepts_complete_fixture_with_generated_duplicate_ids(self):
        self.write_master()
        self.assertTrue(hub.check(self.root)['ok'])

    def test_check_rejects_stale_master(self):
        self.write_master()
        (self.root / 'chapters/one.md').write_text('# Changed\n\nID: CH-ONE\n', encoding='utf-8')
        report = hub.check(self.root)
        self.assertFalse(report['ok'])
        self.assertIn('PLANO-MESTRE.md is out of date; run build', report['errors'])

    def test_check_rejects_duplicate_document_id(self):
        self.write_master()
        (self.root / 'duplicate.md').write_text('# Duplicate\n\n**ID:** CH-ONE\n', encoding='utf-8')
        report = hub.check(self.root)
        self.assertFalse(report['ok'])
        self.assertTrue(any('Duplicate document ID CH-ONE' in error for error in report['errors']))

    def test_check_rejects_missing_document_id(self):
        self.write_master()
        (self.root / 'missing-id.md').write_text('# Missing identity\n', encoding='utf-8')
        self.assertIn('Missing document ID: missing-id.md', hub.check(self.root)['errors'])

    def test_check_rejects_duplicate_source_id_and_mismatched_card(self):
        self.write_master()
        self.corpus['sources'][1]['id'] = 'F01'
        self.write_corpus()
        errors = hub.check(self.root)['errors']
        self.assertIn('Expected unique source IDs F01 through F12', errors)
        self.assertIn('Source card ID mismatch: fontes/F02.md', errors)

    def test_check_rejects_duplicate_source_paths(self):
        self.write_master()
        self.corpus['sources'][1]['path'] = 'fontes/F01.md'
        self.write_corpus()
        self.assertIn('Source cards must have distinct paths', hub.check(self.root)['errors'])

    def test_check_ignores_fenced_ids_and_template_placeholders(self):
        self.write_master()
        (self.root / 'template.md').write_text(
            '# Template\n\nID: TPL-TEST · Purpose\n\nID: [PRJ-...]\n\n```md\nID: CH-ONE\n```\n',
            encoding='utf-8')
        self.assertTrue(hub.check(self.root)['ok'])

    def test_master_is_deterministic_and_rebases_links(self):
        master = hub.render_master(self.root)
        self.assertEqual(master, hub.render_master(self.root))
        self.assertIn('chapters/two.md#two', master)
        (self.root / 'chapters/one.md').write_text('# Changed\n', encoding='utf-8')
        self.assertNotEqual(master, hub.render_master(self.root))

    def test_document_id_in_metadata_table(self):
        self.assertEqual(hub.document_id('# Domain\n| ID | D01 |\n'), 'D01')
        self.assertIsNone(hub.document_id('```md\n| ID | D01 |\n```\n'))

    def test_missing_link_and_anchor_are_reported(self):
        path = self.root / 'chapters/one.md'
        path.write_text('# One\n[bad](missing.md)\n[anchor](two.md#absent)\n', encoding='utf-8')
        errors, count = hub.validate_links(self.root)
        self.assertEqual(count, 2)
        self.assertEqual(len(errors), 2)

    def test_links_in_code_are_not_document_links(self):
        (self.root / 'chapters/one.md').write_text('# One\n```md\n[x](absent.md)\n```\n', encoding='utf-8')
        self.assertEqual(hub.validate_links(self.root), ([], 0))

    def test_roundtrip_and_nonempty_destination(self):
        package = self.base / 'snapshot.zip'
        hub.pack(self.root, package, 'a' * 40)
        target = self.base / 'restored'
        result = hub.restore(package, target)
        self.assertTrue(result['ok'])
        for path in hub.inventory(self.root):
            self.assertEqual(path.read_bytes(), (target / path.relative_to(self.root)).read_bytes())
        with self.assertRaises(ValueError):
            hub.restore(package, target)

    def test_milestone_is_not_overwritten(self):
        package = self.base / 'snapshot.zip'
        hub.pack(self.root, package, 'a' * 40)
        before = package.read_bytes()
        with self.assertRaises(ValueError):
            hub.pack(self.root, package, 'b' * 40)
        self.assertEqual(before, package.read_bytes())

    def test_packages_are_deterministic_for_identical_inputs(self):
        first, second = self.base / 'first.zip', self.base / 'second.zip'
        hub.pack(self.root, first, 'a' * 40)
        hub.pack(self.root, second, 'a' * 40)
        self.assertEqual(first.read_bytes(), second.read_bytes())

    def test_pack_rejects_symlink_without_creating_package(self):
        outside = self.base / 'outside.txt'
        outside.write_text('Outside the repository', encoding='utf-8')
        try:
            (self.root / 'linked.txt').symlink_to(outside)
        except (OSError, NotImplementedError) as error:
            self.skipTest('Symlink creation unavailable: ' + str(error))
        package = self.base / 'must-not-exist.zip'
        with self.assertRaisesRegex(ValueError, 'Symbolic link or reparse point'):
            hub.pack(self.root, package, 'a' * 40)
        self.assertFalse(package.exists())

    def test_inventory_rejects_linked_directory(self):
        outside = self.base / 'outside-directory'
        outside.mkdir()
        (outside / 'outside.txt').write_text('Outside the repository', encoding='utf-8')
        try:
            (self.root / 'linked-directory').symlink_to(outside, target_is_directory=True)
        except (OSError, NotImplementedError) as error:
            self.skipTest('Symlink creation unavailable: ' + str(error))
        with self.assertRaisesRegex(ValueError, 'Symbolic link or reparse point'):
            hub.inventory(self.root)

    def test_tampered_archive_writes_nothing(self):
        original = self.base / 'original.zip'
        hub.pack(self.root, original, 'a' * 40)
        bad = self.base / 'tampered.zip'
        with zipfile.ZipFile(original) as source, zipfile.ZipFile(bad, 'w') as target:
            for name in source.namelist():
                target.writestr(name, b'changed' if name == 'chapters/one.md' else source.read(name))
        destination = self.base / 'should-not-exist'
        with self.assertRaises(ValueError):
            hub.restore(bad, destination)
        self.assertFalse(destination.exists())

    def test_traversal_and_windows_aliases_rejected(self):
        for name in ['../escape', '/absolute', 'C:/test', 'a\\b', 'a/../b', 'CON.txt', 'file.', 'a//b',
                     'bad?.md', 'bad|name', 'bad\x01name']:
            with self.subTest(name=name), self.assertRaises(ValueError):
                hub.safe_relative(name)

    def test_duplicate_zip_entries_rejected(self):
        package = self.base / 'collision.zip'
        with zipfile.ZipFile(package, 'w') as archive:
            archive.writestr('File.md', 'one')
            archive.writestr('file.md', 'two')
        with self.assertRaises(ValueError):
            hub.restore(package, self.base / 'restore-collision')

    def test_file_directory_collisions_write_nothing(self):
        for index, parent_name in enumerate(['parent', 'PARENT']):
            with self.subTest(parent_name=parent_name):
                payload = {parent_name: b'file', 'parent/child.md': b'child'}
                manifest = {
                    'schema': 1, 'repository': 'Gabrincando/ai-context-hub', 'revision': 'a' * 40,
                    'files': [{'path': name, 'bytes': len(data), 'sha256': hub.sha256(data)}
                              for name, data in payload.items()],
                }
                package = self.base / f'file-directory-{index}.zip'
                with zipfile.ZipFile(package, 'w') as archive:
                    for name, data in payload.items():
                        archive.writestr(name, data)
                    archive.writestr(hub.MANIFEST, json.dumps(manifest))
                destination = self.base / f'no-partial-restore-{index}'
                with self.assertRaisesRegex(ValueError, 'File/directory collision'):
                    hub.restore(package, destination)
                self.assertFalse(destination.exists())


if __name__ == '__main__':
    unittest.main()
