# =============================================================================
# EH3D-HYDRA-BRIDGE - tools/test_state.py
# Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
# GPL-3.0-or-later - see LICENSE
# =============================================================================
"""The state link: telemetry goes out, the state of the cell comes in, and for EH3D the state of the cell is read only. This checks the rules of the
contract and of the identities; there is no adapter and no machine behind it."""
from __future__ import annotations

import json
import unittest
from pathlib import Path

import bridge_contract as bc
import bridge_identity as bi

ROOT = Path(__file__).resolve().parent.parent
VECTORS = json.loads((ROOT / "contract" / "vectors.json").read_text(encoding="utf-8"))


def valid(name_part: str) -> dict:
    return next(case["message"] for case in VECTORS["messages"] if case["valid"] and name_part in case["name"])


class StateLinkTests(unittest.TestCase):
    def test_no_write_path_exists_for_the_cell_state(self) -> None:
        # the state of the cell is said by HYDRA-UMC alone
        self.assertEqual(bc.TYPES["state.cell"][0], ("hydra",))
        # nothing that EH3D sends carries a field of the cell or of its emergency stop, so EH3D has no way to answer or change it
        for kind, (senders, fields, _roles) in bc.TYPES.items():
            if "eh3d" in senders:
                self.assertFalse({"cell", "emergencyStop"} & set(fields), kind)
        # a message of that type that EH3D sends is refused by the contract
        forged = dict(valid("the state of the cell"), sender="eh3d")
        self.assertIn("not sent by that side", bc.check_message(json.dumps(forged).encode("utf-8")))

    def test_the_emergency_stop_is_a_flag_and_never_a_text(self) -> None:
        for wrong in ("true", 1, None):
            message = json.loads(json.dumps(valid("the state of the cell")))
            message["payload"]["emergencyStop"] = wrong
            self.assertIsNotNone(bc.check_message(json.dumps(message).encode("utf-8")), wrong)

    def test_telemetry_goes_out_from_eh3d_only(self) -> None:
        self.assertEqual(bc.TYPES["state.telemetry"][0], ("eh3d",))
        forged = dict(valid("telemetry of a machine"), sender="hydra")
        self.assertIn("not sent by that side", bc.check_message(json.dumps(forged).encode("utf-8")))

    def test_a_credential_of_eh3d_cannot_carry_the_state_of_the_cell(self) -> None:
        credential = {"identity": "eh3d-adapter", "side": "eh3d", "scopes": ["state.cell"], "notBefore": 10, "expires": 20,
                      "revoked": False, "tlsFingerprint": "ab" * 32}
        raw = json.dumps(valid("the state of the cell")).encode("utf-8")
        self.assertIn("not the side", bi.check_sending(raw, credential, 15, "ab" * 32))


if __name__ == "__main__":
    unittest.main()
