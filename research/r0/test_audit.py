"""Regression tests read the archive only. They do not run the trial."""
import json
from pathlib import Path
import tempfile
import unittest

from audit import audit

ARCHIVE = Path(__file__).resolve().with_name("observations.jsonl")


class AuditTest(unittest.TestCase):
    def test_original(self):
        self.assertIn("INCONCLUSIVE", audit(ARCHIVE))

    def reject_change(self, mutate):
        lines = ARCHIVE.read_bytes().splitlines()
        mutate(lines)
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "copy.jsonl"
            path.write_bytes(b"\n".join(lines) + b"\n")
            with self.assertRaises(ValueError):
                audit(path)

    def test_loss(self):
        self.reject_change(lambda lines: lines.pop(1))

    def test_repeated_cell(self):
        self.reject_change(lambda lines: lines.__setitem__(1, lines[2]))

    def test_false_promotion(self):
        def change(lines):
            lines[-1] = lines[-1].replace(b'INCONCLUSIVE', b'PASS')
        self.reject_change(change)

    def test_counter_mismatch(self):
        def change(lines):
            tail = json.loads(lines[-1])
            tail["summary"]["metrics"]["required_inspection"]["route_flips"] = 0
            lines[-1] = json.dumps(tail).encode()
        self.reject_change(change)


if __name__ == "__main__":
    unittest.main()
