"""Offline checks for shared Board15 r1 metadata. No generator or CAD invocation."""
import ast
import hashlib
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
FILE = ROOT / "contracts/interface.json"
DIGEST = "9a747a6ac7184b0ca3b1f004b8701a2f4b3e63a62e4d67e867ca67057edcc90e"


def assignment(spec, name):
    return next(ast.literal_eval(node.value) for node in spec.body
                if isinstance(node, ast.Assign) and node.targets[0].id == name)


def verify(contract, spec):
    nets = assignment(spec, "NETS")
    pins = {}
    for net, refs in nets.items():
        for ref in refs:
            if ref in pins:
                raise ValueError("duplicate logical pin")
            pins[ref] = net
    if contract["variant"] != "P15 r1" or contract["designTarget"] != {"volts": 15, "amps": 3}:
        raise ValueError("wrong variant")
    if contract["JOUT1"]["pins"] != [pins[f"JOUT1.{n}"] for n in range(1, 7)]:
        raise ValueError("header mismatch")
    if contract["repeatedPads"] != {"J1.0": [pins["J1.0"]] * 4}:
        raise ValueError("physical pad mismatch")
    nc = assignment(spec, "NO_CONNECT")
    if contract["noConnect"] != nc or set(nc).intersection(pins):
        raise ValueError("NC mismatch")
    if len(assignment(spec, "COMPONENTS")) != contract["counts"]["symbols"]:
        raise ValueError("component mismatch")


class Interface(unittest.TestCase):
    def setUp(self):
        self.contract = json.loads(FILE.read_bytes())
        self.spec = ast.parse((ROOT / "scripts/schgen/board_p15_spec.py").read_bytes())

    def test_reviewed_snapshot(self):
        self.assertEqual(hashlib.sha256(FILE.read_bytes()).hexdigest(), DIGEST)
        verify(self.contract, self.spec)
        targets = [r for r in self.contract["files"] if "target" in r]
        self.assertEqual(len({r["target"] for r in targets}), 10)
        for row in targets:
            path = ROOT / row["target"]
            self.assertEqual(path.resolve(), path)
            self.assertTrue(path.is_relative_to(ROOT))
            self.assertTrue(path.is_file())
            self.assertEqual(bool(path.stat().st_mode & 0o100), row["mode"] == "100755")
            digest = hashlib.sha256(path.read_bytes()).hexdigest()
            self.assertEqual(digest, row["targetSha256"])
            if row["change"] == "unchanged":
                self.assertEqual(digest, row["sha256"])

    def test_other_inputs(self):
        for name in ("15 V r2", "P20"):
            with self.assertRaisesRegex(ValueError, "variant"):
                verify(dict(self.contract, variant=name), self.spec)

    def test_reversed_header(self):
        self.contract["JOUT1"]["pins"].reverse()
        with self.assertRaisesRegex(ValueError, "header"):
            verify(self.contract, self.spec)

    def test_conflicting_pad(self):
        self.contract["repeatedPads"]["J1.0"][2] = "VBUS_IN"
        with self.assertRaisesRegex(ValueError, "pad"):
            verify(self.contract, self.spec)

    def test_missing_pad(self):
        self.contract["repeatedPads"]["J1.0"].pop()
        with self.assertRaisesRegex(ValueError, "pad"):
            verify(self.contract, self.spec)

    def test_lost_nc(self):
        self.contract["noConnect"].remove("J2.4")
        with self.assertRaisesRegex(ValueError, "NC"):
            verify(self.contract, self.spec)
