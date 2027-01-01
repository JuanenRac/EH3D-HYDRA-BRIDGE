# =============================================================================
# EH3D-HYDRA-BRIDGE - tools/test_contract.py
# Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
# GPL-3.0-or-later - see LICENSE
# =============================================================================
"""The contract of the bridge: its vectors, its reference checker and the page that says it. Only the checker of this repository has judged
the vectors; no program of HYDRA-UMC has."""
from __future__ import annotations

import hashlib
import json
import re
import unittest
from pathlib import Path

import bridge_contract as bc

ROOT = Path(__file__).resolve().parent.parent
VECTORS = json.loads((ROOT / "contract" / "vectors.json").read_text(encoding="utf-8"))
PAGE = (ROOT / "docs" / "CONTRACT.md").read_text(encoding="utf-8")


def valid(name_part: str) -> dict:
    return next(case["message"] for case in VECTORS["messages"] if case["valid"] and name_part in case["name"])


class ContractTests(unittest.TestCase):
    def test_every_vector_is_judged_as_it_says(self) -> None:
        self.assertEqual(bc.judge(VECTORS), [])

    def test_the_vectors_cover_every_type_with_a_valid_message(self) -> None:
        covered = {case["message"]["type"] for case in VECTORS["messages"] if case["valid"]}
        self.assertEqual(covered, set(bc.TYPES))

    def test_the_page_lists_exactly_the_types_of_the_checker(self) -> None:
        listed = set(re.findall(r"^\| `([a-z]+\.[a-z]+)` \|", PAGE, re.M))
        self.assertEqual(listed, set(bc.TYPES))
        self.assertIn("**accepted, version %s**" % bc.VERSION, PAGE)
        self.assertEqual(VECTORS["version"], bc.VERSION)
        self.assertEqual(VECTORS["status"], "accepted")

    def test_no_type_commands_a_machine(self) -> None:
        for kind, (_senders, fields, _roles) in bc.TYPES.items():
            self.assertNotRegex(kind, r"move|jog|start|stop|command|home|spindle|laser")
            self.assertNotRegex(" ".join(fields), r"(?i)gcode|speed|power|feed")
        # the state of the cell is only ever said by HYDRA-UMC
        self.assertEqual(bc.TYPES["state.cell"][0], ("hydra",))

    def test_an_artifact_is_cited_and_checked_by_its_hash(self) -> None:
        content = b"a file of the project"
        cited = {"role": "bom", "sha256": hashlib.sha256(content).hexdigest(), "size": len(content), "mediaType": "text/csv"}
        self.assertIsNone(bc.check_artifact(cited, content))
        self.assertIn("sha256", bc.check_artifact(cited, content[:-1] + b"!"))
        self.assertIn("size", bc.check_artifact(cited, content + b"!"))

    def test_a_message_that_is_too_long_or_not_utf8_is_refused(self) -> None:
        self.assertIn("too long", bc.check_message(b" " * (bc.MAX_MESSAGE_BYTES + 1)))
        self.assertIsNotNone(bc.check_message(b"\xff\xfe{}"))
        self.assertIsNotNone(bc.check_message(b"[" * 100_000))

    def test_a_message_with_more_artifacts_than_the_limit_is_refused(self) -> None:
        message = dict(valid("assembly request"))
        message["artifacts"] = message["artifacts"] * 17
        self.assertIn("at most 32", bc.check_message(json.dumps(message).encode()))

    def test_values_of_the_wrong_kind_never_stop_the_checker(self) -> None:
        base = valid("state of the cell")
        for field in base:
            for value in (None, True, 3, 1.5, "x", [], {}, [[]], {"a": 1}):
                message = {**base, field: value}
                problem = bc.check_message(json.dumps(message).encode())
                if value != base[field]:
                    self.assertTrue(problem is None or isinstance(problem, str))

    def test_a_text_that_cannot_be_written_or_counted_alike_everywhere_is_refused(self) -> None:
        base = valid("state of the cell")
        for cell in ("a\ud800", "a\x85", "a\u202e"):
            message = {**base, "payload": {**base["payload"], "cell": cell}}
            self.assertIn("cell", bc.check_message(json.dumps(message).encode()), ascii(cell))
        message = {**base, "payload": {**base["payload"], "cell": "\U0001f527" * 128}}
        self.assertIsNone(bc.check_message(json.dumps(message).encode()))

    def test_the_command_says_2_for_a_wrong_use_and_0_for_the_vectors(self) -> None:
        self.assertEqual(bc.main([]), 2)
        self.assertEqual(bc.main(["--bogus"]), 2)
        self.assertEqual(bc.main(["--help"]), 0)
        self.assertEqual(bc.main([str(ROOT / "contract" / "vectors.json")]), 0)
        self.assertEqual(bc.main([str(ROOT / "contract" / "nothing.json")]), 1)


if __name__ == "__main__":
    unittest.main()
