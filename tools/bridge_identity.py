#!/usr/bin/env python3
# =============================================================================
# EH3D-HYDRA-BRIDGE - tools/bridge_identity.py
# Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
# GPL-3.0-or-later - see LICENSE
# =============================================================================
"""The reference checker of the identities of the bridge (docs/CONTRACT.md, "Identities"). It judges whether a credential may send a message; it does not
open a connection, check a certificate chain or store a secret: it is not an adapter.

    python -I tools/bridge_identity.py contract/identity-vectors.json

Exit code: 0 when every vector is judged as it says, 1 when one is not, 2 for a wrong use.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # `python -I` leaves the folder of the script out
import bridge_contract as contract

# the longest life of a credential, in seconds (90 days); a longer one is refused so that a forgotten credential ends by itself
MAX_LIFETIME_SECONDS = 90 * 24 * 3600

_FIELDS = {"identity", "side", "scopes", "notBefore", "expires", "revoked", "tlsFingerprint"}
_FINGERPRINT = re.compile(r"[0-9a-f]{64}\Z")


def check_credential(credential: object, now: int, fingerprint: str) -> str | None:
    """None when the credential is one that may speak now over the connection whose client certificate has `fingerprint`, else why not."""
    if not isinstance(credential, dict) or set(credential) != _FIELDS:
        return "a credential has exactly " + ", ".join(sorted(_FIELDS))
    side = credential["side"]
    if side not in ("eh3d", "hydra") or credential["identity"] != f"{side}-adapter":
        return "the identity is the name of the side followed by -adapter"
    if type(credential["revoked"]) is not bool:
        return "revoked is true or false"
    if credential["revoked"]:
        return "the credential is revoked"
    start, end = credential["notBefore"], credential["expires"]
    if type(start) is not int or type(end) is not int or type(now) is not int:
        return "the times are whole seconds"
    if not start < end or end - start > MAX_LIFETIME_SECONDS:
        return "the life of a credential is positive and at most 90 days"
    if now < start:
        return "the credential is not valid yet"
    if now >= end:
        return "the credential has expired"
    scopes = credential["scopes"]
    if not isinstance(scopes, list) or not scopes:
        return "the credential has no scope"
    if any(not isinstance(item, str) or item not in contract.TYPES for item in scopes) or len(set(scopes)) != len(scopes):
        return "a scope is not a type of the contract, or is repeated"
    cited = credential["tlsFingerprint"]
    if not isinstance(cited, str) or not _FINGERPRINT.match(cited) or not isinstance(fingerprint, str) or fingerprint != cited:
        return "the certificate of the connection is not the one of the credential"
    return None


def check_sending(raw: bytes, credential: object, now: int, fingerprint: str) -> str | None:
    """None when `raw` is a valid message that this credential may send now, else why it is refused."""
    problem = check_credential(credential, now, fingerprint)
    if problem:
        return problem
    problem = contract.check_message(raw)
    if problem:
        return problem
    message = json.loads(raw.decode("utf-8"))
    if message["sender"] != credential["side"]:
        return "the sender of the message is not the side of the credential"
    if message["type"] not in credential["scopes"]:
        return "the type of the message is outside the scope of the credential"
    return None


def judge(identity_vectors: dict, vectors: dict) -> list[str]:
    """The identity vectors that are not judged as they say (empty: the checker conforms)."""
    messages = {case["name"]: case["message"] for case in vectors["messages"] if case["valid"]}
    wrong: list[str] = []
    for case in identity_vectors["cases"]:
        raw = json.dumps(messages[case["message"]]).encode("utf-8")
        problem = check_sending(raw, case["credential"], case["now"], case["fingerprint"])
        if (problem is None) != case["valid"]:
            wrong.append(f"{case['name']}: expected {'valid' if case['valid'] else 'invalid'}, got {problem or 'valid'}")
    return wrong


def main(argv: list[str]) -> int:
    if "-h" in argv or "--help" in argv:
        print(__doc__)
        return 0
    if len(argv) != 1 or argv[0].startswith("-"):
        print("usage: bridge_identity.py IDENTITY_VECTORS.json", file=sys.stderr)
        return 2
    here = Path(__file__).resolve().parent.parent
    try:
        identity_vectors = json.loads(Path(argv[0]).read_text(encoding="utf-8"))
        vectors = json.loads((here / "contract" / "vectors.json").read_text(encoding="utf-8"))
        wrong = judge(identity_vectors, vectors)
    except (OSError, ValueError, KeyError, TypeError) as error:
        print(f"BRIDGE_IDENTITY=FAIL the vectors cannot be read: {error}", file=sys.stderr)
        return 1
    for line in wrong:
        print(line)
    print(f"BRIDGE_IDENTITY={'FAIL' if wrong else 'PASS'} cases={len(identity_vectors['cases'])}")
    return 1 if wrong else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
