import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from prepare_save import BANK_SIZE, ERASED_BANK, ZERO_BANK, prepare


class PrepareSaveTest(unittest.TestCase):
    def setUp(self):
        self.lower = b"TAKA" + bytes(range(256)) * 255 + bytes(252)
        self.assertEqual(len(self.lower), BANK_SIZE)

    def test_exact_lower_bank(self):
        for old in (self.lower, self.lower + ZERO_BANK):
            new, _ = prepare(old)
            self.assertEqual(new, self.lower + ERASED_BANK)

    def test_refuse_nonzero_upper_bank(self):
        for upper in (ERASED_BANK, b"DQM\x02" + ERASED_BANK[4:], b"\x00" * (BANK_SIZE - 1) + b"\x01"):
            with self.assertRaises(ValueError):
                prepare(self.lower + upper)

    def test_refuse_wrong_file(self):
        for raw in (bytes(BANK_SIZE), self.lower[:-1], self.lower + ERASED_BANK + b'extra'):
            with self.assertRaises(ValueError):
                prepare(raw)

    def test_exclusive_create_and_input_preservation(self):
        exe = Path(__file__).with_name("prepare_save.py")
        with tempfile.TemporaryDirectory() as work:
            source, alias, destination = [Path(work, name) for name in ("in.sav", "alias.sav", "out.sav")]
            source.write_bytes(self.lower)
            os.link(source, alias)
            for out in (alias, destination, destination):
                fail = out.exists()
                command = subprocess.run([sys.executable, str(exe), str(source), str(out)], capture_output=True)
                self.assertEqual(bool(command.returncode), fail)
                self.assertEqual(source.read_bytes(), self.lower)
            self.assertEqual(destination.read_bytes(), self.lower + ERASED_BANK)


if __name__ == "__main__":
    unittest.main()
