#!/usr/bin/env python3
"""Verify the text-only edit against a user-supplied clean ROM or lab build."""
import sys
import unittest
from pathlib import Path
from struct import unpack_from
from localize_no_move import ENGLISH, RECORDS, STOCK, build

class CaptionTests(unittest.TestCase):
    def test_scoped_edit_preserves_names_terminators_and_pointers(self):
        patched = build(self.source)
        self.assertEqual(len(patched), len(self.source))
        intervals = sorted((addr + 2, addr + 20) for _, addr, _ in RECORDS)
        cursor = 0
        for start, end in intervals:
            self.assertEqual(patched[cursor:start], self.source[cursor:start])
            self.assertNotEqual(patched[start:end], self.source[start:end])
            cursor = end
        self.assertEqual(patched[cursor:], self.source[cursor:])
        for ref, addr, actor in RECORDS:
            self.assertEqual(unpack_from("<11H", self.source, addr), (actor, *STOCK, 0xffff))
            self.assertEqual(unpack_from("<11H", patched, addr), (actor, *ENGLISH, 0xffff))
            self.assertEqual(patched[ref:ref+4], self.source[ref:ref+4])

    def test_corrupt_header_pointer_placeholder_terminator_and_alias_are_refused(self):
        ref, addr, _ = RECORDS[0]
        for offset in (0xac, 0xbc, ref, addr, addr+2, addr+20):
            with self.subTest(offset=hex(offset)):
                damaged = bytearray(self.source)
                damaged[offset] ^= 0x80
                with self.assertRaises(ValueError):
                    build(damaged)
        damaged = bytearray(self.source)
        damaged[0x180:0x184] = self.source[ref:ref+4]
        with self.assertRaises(ValueError):
            build(damaged)

    def test_does_not_apply_twice(self):
        with self.assertRaises(ValueError):
            build(build(self.source))

if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("usage: python test_no_move.py ROM.gba")
    CaptionTests.source = Path(sys.argv.pop()).read_bytes()
    unittest.main()
