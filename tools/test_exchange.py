# =============================================================================
# EH3D-HYDRA-BRIDGE - tools/test_exchange.py
# Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
# GPL-3.0-or-later - see LICENSE
# =============================================================================
"""The exchange of files by hash through a folder. It runs on files made by the test itself; nothing crosses a network."""
from __future__ import annotations

import contextlib
import copy
import io
import json
import os
import random
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import bridge_contract as bc
import bridge_exchange as be

ROOT = Path(__file__).resolve().parent.parent
VECTORS = json.loads((ROOT / "contract" / "vectors.json").read_text(encoding="utf-8"))


def quiet(argv: list[str]) -> int:
    with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
        return be.main(argv)


class ExchangeTests(unittest.TestCase):
    def setUp(self) -> None:
        work = tempfile.TemporaryDirectory()
        self.addCleanup(work.cleanup)
        self.work = Path(work.name)
        self.folder = self.work / "exchange"

    def source(self, name: str, content: bytes) -> Path:
        path = self.work / name
        path.write_bytes(content)
        return path

    def message(self, bom: dict, placement: dict) -> dict:
        found = copy.deepcopy(next(case["message"] for case in VECTORS["messages"] if case["valid"] and case["message"]["type"] == "assembly.request"))
        found["artifacts"] = [bom, placement]
        return found

    @unittest.skipUnless(os.name == "posix", "the permissions of a file are those of Linux")
    def test_a_stored_file_can_be_read_by_whoever_may_read_a_new_file(self) -> None:
        before = os.umask(0o022)
        self.addCleanup(os.umask, before)
        cited = be.put(self.folder, self.source("a.csv", b"one"), "bom", "text/csv")
        self.assertEqual((self.folder / cited["sha256"]).stat().st_mode & 0o777, 0o644)

    def test_a_file_goes_and_comes_back_by_its_hash(self) -> None:
        random_bytes = random.Random(8)
        for index, size in enumerate((1, 1000, (1 << 20) + 7)):
            content = random_bytes.randbytes(size)
            artifact = be.put(self.folder, self.source(f"in{index}", content), "bom", "text/csv")
            self.assertIsNone(bc.check_artifact(artifact, content))
            be.fetch(self.folder, artifact, self.work / f"out{index}")
            self.assertEqual((self.work / f"out{index}").read_bytes(), content)

    def test_the_same_content_is_stored_once_and_a_damaged_copy_is_written_again(self) -> None:
        source = self.source("a", b"the same content")
        first = be.put(self.folder, source, "bom", "text/csv")
        (self.folder / first["sha256"]).write_bytes(b"damaged")
        second = be.put(self.folder, source, "placement", "text/csv")
        self.assertEqual(second["sha256"], first["sha256"])
        self.assertEqual([path.name for path in self.folder.iterdir()], [first["sha256"]])
        self.assertEqual((self.folder / first["sha256"]).read_bytes(), b"the same content")

    def test_a_file_that_does_not_agree_is_never_written_to_the_destination(self) -> None:
        artifact = be.put(self.folder, self.source("a", b"0123456789"), "bom", "text/csv")
        stored = self.folder / artifact["sha256"]
        for wrong, reason in ((b"012345678", "size"), (b"0123456789x", "larger"), (b"012345678X", "sha256")):
            stored.write_bytes(wrong)
            with self.assertRaisesRegex(be.Refused, reason):
                be.fetch(self.folder, artifact, self.work / "out")
            self.assertFalse((self.work / "out").exists(), wrong)
        self.assertEqual([path.name for path in self.work.glob(".part-*")], [])

    def test_a_citation_cannot_name_a_file_outside_the_folder(self) -> None:
        self.source("secret", b"not to be handed over")
        self.folder.mkdir()
        for name in ("../secret", "..\\secret", "/etc/passwd", "A" * 64, ""):
            with self.assertRaisesRegex(be.Refused, "sha256"):
                be.fetch(self.folder, {"role": "bom", "sha256": name, "size": 21, "mediaType": "text/csv"}, self.work / "out")

    def test_an_existing_destination_is_not_overwritten(self) -> None:
        artifact = be.put(self.folder, self.source("a", b"new"), "bom", "text/csv")
        kept = self.source("kept", b"old")
        with self.assertRaisesRegex(be.Refused, "exists"):
            be.fetch(self.folder, artifact, kept)
        self.assertEqual(kept.read_bytes(), b"old")

    def test_what_cannot_be_cited_is_not_stored(self) -> None:
        for source, role, media, reason in (
            (self.source("empty", b""), "bom", "text/csv", "size"),
            (self.source("a", b"x"), "firmware", "text/csv", "role"),
            (self.source("b", b"x"), "bom", "not a media type", "media type"),
            (self.work, "bom", "text/csv", "regular file"),
            (self.work / "absent", "bom", "text/csv", "regular file"),
        ):
            with self.assertRaisesRegex(be.Refused, reason):
                be.put(self.folder, source, role, media)
        self.assertEqual(list(self.folder.iterdir()) if self.folder.exists() else [], [])

    def test_a_file_over_the_limit_of_the_contract_is_refused_on_both_sides_of_it(self) -> None:
        with mock.patch.object(bc, "MAX_ARTIFACT_BYTES", 4):
            be.put(self.folder, self.source("four", b"1234"), "bom", "text/csv")
            with self.assertRaisesRegex(be.Refused, "larger"):
                be.put(self.folder, self.source("five", b"12345"), "bom", "text/csv")

    def test_a_message_counts_as_received_only_with_every_file(self) -> None:
        bom = be.put(self.folder, self.source("bom", b"bom"), "bom", "text/csv")
        placement = be.put(self.folder, self.source("pos", b"placement"), "placement", "text/csv")
        message = self.message(bom, placement)
        self.assertEqual(be.check_files(self.folder, message), [])
        (self.folder / placement["sha256"]).unlink()
        wrong = be.check_files(self.folder, message)
        self.assertEqual(len(wrong), 1)
        self.assertTrue(wrong[0].startswith("placement "), wrong)

    def test_the_command_puts_checks_and_gets(self) -> None:
        bom = self.source("bom", b"bom")
        self.assertEqual(quiet(["put", str(self.folder), str(bom), "bom", "text/csv"]), 0)
        cited = be.put(self.folder, bom, "bom", "text/csv")
        placement = be.put(self.folder, self.source("pos", b"placement"), "placement", "text/csv")
        sent = self.source("m.json", json.dumps(self.message(cited, placement)).encode("utf-8"))
        self.assertEqual(quiet(["check", str(self.folder), str(sent)]), 0)
        self.assertEqual(quiet(["get", str(self.folder), str(sent), "bom", str(self.work / "got")]), 0)
        self.assertEqual((self.work / "got").read_bytes(), b"bom")
        self.assertEqual(quiet(["get", str(self.folder), str(sent), "image", str(self.work / "none")]), 1)
        self.assertEqual(quiet(["check", str(self.folder), str(self.source("bad.json", b"{}"))]), 1)
        self.assertEqual(quiet(["check", str(self.work / "nothing"), str(sent)]), 1)
        self.assertEqual(quiet([]), 2)
        self.assertEqual(quiet(["put", "--help"]), 0)
        self.assertEqual(quiet(["put", str(self.folder)]), 2)


if __name__ == "__main__":
    unittest.main()
