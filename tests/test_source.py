"""Synthetic failure cases. No design files are loaded."""
from pathlib import Path
import sys
import hashlib
import json
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import check_source as source


class SourceChecks(unittest.TestCase):
    def test_placement_subset(self):
        data = (source.ROOT / 'contracts/placements.json').read_bytes()
        self.assertEqual(hashlib.sha256(data).hexdigest(),
                         '216b4a830816e6daa664be34f714293cf0f873bc9b6ee864d188b1574d64a35d')
        rows = json.loads(data)
        self.assertEqual(set(rows), set('R21 R22 R23 R29 R30 D9 C38'.split()))
        self.assertEqual(len({r['uuid'] for r in rows.values()}), 7)

    def test_wrong_revision(self):
        for board in (b'legacy 15 V r2', b'20 V', b''):
            with self.assertRaisesRegex(ValueError, 'revision mismatch'):
                source.verify(board, b'')

    def test_signed_pad_offset(self):
        self.assertEqual(source.values(source.parse(source.tokenize(
            '(pad "1" (at -6.35 0) (net "VBUS_OUT"))')), 'at'), ['-6.35', '0'])

    def test_duplicate_position_records(self):
        node = source.parse(source.tokenize('(pad (at 0 0) (at 1 0))'))
        with self.assertRaises(ValueError):
            source.values(node, 'at')

    def test_missing_reference(self):
        node = source.parse(source.tokenize('(symbol (property "Value" "X"))'))
        with self.assertRaises(ValueError):
            source.reference(node)
