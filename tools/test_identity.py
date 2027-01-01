# =============================================================================
# EH3D-HYDRA-BRIDGE - tools/test_identity.py
# Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
# GPL-3.0-or-later - see LICENSE
# =============================================================================
"""The identities of the bridge: its vectors, its reference checker and the page that says it. Only the checker of this repository has judged them;
no connection has been opened and no certificate has been checked."""
from __future__ import annotations

import copy
import json
import subprocess
import sys
import unittest
from pathlib import Path

import bridge_contract as bc
import bridge_identity as bi

ROOT = Path(__file__).resolve().parent.parent
VECTORS = json.loads((ROOT / "contract" / "vectors.json").read_text(encoding="utf-8"))
IDENTITY = json.loads((ROOT / "contract" / "identity-vectors.json").read_text(encoding="utf-8"))
PAGE = (ROOT / "docs" / "CONTRACT.md").read_text(encoding="utf-8")


def case(name_part: str) -> dict:
    return next(item for item in IDENTITY["cases"] if name_part in item["name"])


def message_of(item: dict) -> bytes:
    found = next(entry["message"] for entry in VECTORS["messages"] if entry["valid"] and entry["name"] == item["message"])
    return json.dumps(found).encode("utf-8")


def judged(item: dict) -> str | None:
    return bi.check_sending(message_of(item), item["credential"], item["now"], item["fingerprint"])


class IdentityTests(unittest.TestCase):
    def test_every_identity_vector_is_judged_as_it_says(self) -> None:
        self.assertEqual(bi.judge(IDENTITY, VECTORS), [])

    def test_revoked_expired_and_scopeless_credentials_are_refused(self) -> None:
        self.assertIn("revoked", judged(case("revoked")))
        self.assertIn("expired", judged(case("very second it expires")))
        self.assertIn("not valid yet", judged(case("not valid yet")))
        self.assertIn("no scope", judged(case("no scope")))

    def test_a_credential_is_valid_for_a_message_only_inside_its_life_and_scope(self) -> None:
        good = case("in its life")
        self.assertIsNone(judged(good))
        start, end = good["credential"]["notBefore"], good["credential"]["expires"]
        for now, ok in ((start - 1, False), (start, True), (end - 1, True), (end, False)):
            self.assertEqual(bi.check_credential(good["credential"], now, good["fingerprint"]) is None, ok, now)
        self.assertIn("outside the scope", judged(case("outside the scope")))

    def test_the_certificate_of_the_connection_must_be_the_cited_one(self) -> None:
        self.assertIn("certificate", judged(case("another certificate")))
        good = case("in its life")
        for wrong in ("", "AB" * 32, "ab" * 31, None):
            self.assertIn("certificate", bi.check_credential(good["credential"], good["now"], wrong))

    def test_a_side_only_sends_its_own_types_whatever_its_scope(self) -> None:
        self.assertIn("not the side", judged(case("cannot send what EH3D sends")))
        self.assertIn("not the side", judged(case("cannot say the state of the cell")))

    def test_the_life_of_a_credential_is_bounded(self) -> None:
        self.assertIn("90 days", judged(case("longer than 90 days")))
        good = copy.deepcopy(case("in its life"))
        good["credential"]["expires"] = good["credential"]["notBefore"] + bi.MAX_LIFETIME_SECONDS
        self.assertIsNone(bi.check_credential(good["credential"], good["now"], good["fingerprint"]))
        good["credential"]["expires"] = good["credential"]["notBefore"]
        self.assertIn("90 days", bi.check_credential(good["credential"], good["now"], good["fingerprint"]))

    def test_a_credential_with_a_missing_extra_or_wrongly_typed_field_is_refused(self) -> None:
        good = case("in its life")
        for change in ({"extra": 1}, {"revoked": 0}, {"scopes": "assembly.request"}, {"scopes": ["assembly.request", "assembly.request"]},
                       {"scopes": ["move.axis"]}, {"notBefore": 1.5}, {"side": "arm"}):
            item = copy.deepcopy(good["credential"])
            item.update(change)
            self.assertIsNotNone(bi.check_credential(item, good["now"], good["fingerprint"]), change)
        item = copy.deepcopy(good["credential"])
        del item["scopes"]
        self.assertIsNotNone(bi.check_credential(item, good["now"], good["fingerprint"]))
        self.assertIsNotNone(bi.check_credential("a text", good["now"], good["fingerprint"]))

    def test_the_documented_commands_start_in_isolated_mode(self) -> None:
        # `-I` leaves the folder of the script out of the module path, which `main()` called from a test never shows.
        for arguments, code in ((["tools/bridge_identity.py", "contract/identity-vectors.json"], 0), (["tools/bridge_exchange.py"], 2)):
            done = subprocess.run([sys.executable, "-I", "-B", *arguments], cwd=ROOT, capture_output=True, text=True, timeout=60)
            self.assertEqual(done.returncode, code, done.stdout + done.stderr)
            self.assertNotIn("ModuleNotFoundError", done.stderr)

    def test_an_invalid_message_is_refused_even_with_a_good_credential(self) -> None:
        good = case("in its life")
        self.assertIsNotNone(bi.check_sending(b"not JSON", good["credential"], good["now"], good["fingerprint"]))

    def test_the_page_says_the_identities_and_the_scopes_are_types_of_the_contract(self) -> None:
        self.assertIn("## Identities", PAGE)
        self.assertEqual(IDENTITY["version"], bc.VERSION)
        for item in IDENTITY["cases"]:
            for scope in item["credential"]["scopes"]:
                self.assertIn(scope, bc.TYPES)


if __name__ == "__main__":
    unittest.main()
