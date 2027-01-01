# =============================================================================
# EH3D-HYDRA-BRIDGE - tools/test_manifest.py
# Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
# GPL-3.0-or-later - see LICENSE
# =============================================================================
"""The proposed manifest of the adapter. The connector hub of HYDRA-UMC does not accept it yet: its schema only takes an owner of HYDRA-UMC or URTC.
The schema is read from the checkout of the hub when it is next to this one."""
from __future__ import annotations

import json
import re
import unittest
from pathlib import Path

import bridge_contract as bc

ROOT = Path(__file__).resolve().parent.parent
MANIFEST = json.loads((ROOT / "docs" / "adapter-manifest.proposed.json").read_text(encoding="utf-8"))
SCHEMA = ROOT.parent / "HYDRA-UMC-CONNECTOR-HUB" / "schemas" / "adapter-manifest.v1.schema.json"


class ManifestTests(unittest.TestCase):
    def test_the_proposed_manifest_only_reads(self) -> None:
        self.assertTrue(MANIFEST["capabilities"])
        self.assertEqual({capability["mode"] for capability in MANIFEST["capabilities"]}, {"read"})

    def test_every_capability_is_a_type_of_the_contract_named_once(self) -> None:
        names = [capability["name"] for capability in MANIFEST["capabilities"]]
        self.assertEqual(len(names), len(set(names)))
        # every type the contract carries is declared, or the hub would not know that it exists
        self.assertEqual(set(names), set(bc.TYPES))
        self.assertEqual(MANIFEST["protocol"], f"{bc.CONTRACT}/{bc.VERSION}")

    def test_it_holds_no_credential_only_where_one_would_be(self) -> None:
        self.assertRegex(MANIFEST["authenticationRef"], r"^env:[A-Z_][A-Z0-9_]*$")

    def test_it_is_not_where_the_hub_collects_manifests(self) -> None:
        self.assertFalse((ROOT / "docs" / "adapter-manifest.json").exists())
        self.assertFalse((ROOT / "docs" / "adapter-manifests").exists())

    @unittest.skipUnless(SCHEMA.is_file(), "HYDRA-UMC-CONNECTOR-HUB is not next to this repository")
    def test_the_proposed_manifest_lacks_only_an_owner_the_hub_accepts(self) -> None:
        schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
        self.assertEqual([name for name in schema["required"] if name not in MANIFEST], [])
        broken = []
        for name, rule in schema["properties"].items():
            if name not in MANIFEST:
                continue
            value = MANIFEST[name]
            if "pattern" in rule and not re.search(rule["pattern"], value):
                broken.append(name)
            if "enum" in rule and value not in rule["enum"]:
                broken.append(name)
        self.assertEqual(broken, ["ownerProject"])
        capability = schema["$defs"]["capability"]
        for item in MANIFEST["capabilities"]:
            self.assertEqual([name for name in capability["required"] if name not in item], [])
            self.assertIn(item["mode"], capability["properties"]["mode"]["enum"])


if __name__ == "__main__":
    unittest.main()
