"""Stdlib tests for the entry line and the output gate."""

import os
import tempfile
import unittest
from pathlib import Path

import main


class EntryTest(unittest.TestCase):
    def test_line_within_gate(self):
        self.assertTrue(1 <= len(main.ENTRY) <= 180)
        self.assertTrue(main.ENTRY.strip())
        self.assertNotIn("\n", main.ENTRY)
        main.ENTRY.encode("utf-8")  # must be UTF-8 encodable

    def test_writes_entry_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "entry.txt"
            os.environ["ENTRY_OUTPUT"] = str(target)
            try:
                main.main()
            finally:
                del os.environ["ENTRY_OUTPUT"]
            self.assertEqual(target.read_text(encoding="utf-8").strip(), main.ENTRY)


if __name__ == "__main__":
    unittest.main()
