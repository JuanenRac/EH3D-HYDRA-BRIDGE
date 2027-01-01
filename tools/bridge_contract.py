#!/usr/bin/env python3
# =============================================================================
# EH3D-HYDRA-BRIDGE - tools/bridge_contract.py
# Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
# GPL-3.0-or-later - see LICENSE
# =============================================================================
"""The reference checker of the contract of the bridge (docs/CONTRACT.md). It judges messages and the files they cite; it is not an adapter.

    python -I tools/bridge_contract.py contract/vectors.json

Exit code: 0 when every vector is judged as it says, 1 when one is not, 2 for a wrong use.
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

CONTRACT = "eh3d-hydra-bridge"
VERSION = "0.1"
MAX_MESSAGE_BYTES = 262_144
MAX_ARTIFACTS = 32
MAX_ARTIFACT_BYTES = 268_435_456

_ID = re.compile(r"[A-Za-z0-9_-]{8,64}\Z")
_SHA256 = re.compile(r"[0-9a-f]{64}\Z")
_MEDIA = re.compile(r"[a-z0-9][a-z0-9.+-]{0,63}/[a-z0-9][a-z0-9.+-]{0,63}\Z")
# control characters (C0, delete, C1), lone surrogates (no UTF-8 writes them) and the characters that change the direction of a text
_UNWRITABLE = re.compile("[\x00-\x1f\x7f-\x9f\u061c\u200e\u200f\u202a-\u202e\u2066-\u2069\ud800-\udfff]")


def _text(value: object, longest: int = 128, shortest: int = 1) -> bool:
    # the length is counted in Unicode code points
    return isinstance(value, str) and shortest <= len(value) <= longest and not _UNWRITABLE.search(value)


def _count(value: object, lowest: int = 0, highest: int = 1_000_000_000) -> bool:
    return type(value) is int and lowest <= value <= highest


def _one_of(*words: str):
    return lambda value: isinstance(value, str) and value in words


def _reason(value: object) -> bool:
    return _text(value, 512, 0)


def _boards(value: object) -> bool:
    return _count(value, 1, 10_000)


def _flag(value: object) -> bool:
    return type(value) is bool


# type -> (senders, payload fields, artifact roles: role -> (fewest, most))
TYPES: dict[str, tuple[tuple[str, ...], dict, dict[str, tuple[int, int]]]] = {
    "assembly.request": (("eh3d",), {"requestId": _text, "project": _text, "boards": _boards}, {"bom": (1, 1), "placement": (1, 1)}),
    "assembly.status": (("hydra",), {"requestId": _text, "state": _one_of("received", "refused", "waiting", "running", "finished", "stopped"), "reason": _reason}, {}),
    "assembly.result": (("hydra",), {"requestId": _text, "placed": _count, "failed": _count}, {"report": (0, 1)}),
    "vision.template": (("eh3d", "hydra"), {"templateId": _text, "name": _text}, {"template": (1, 1)}),
    "vision.result": (("hydra",), {"requestId": _text, "templateId": _text, "verdict": _one_of("ok", "not-ok", "cannot-judge")}, {"image": (0, 1), "report": (0, 1)}),
    "state.telemetry": (("eh3d",), {"machine": _text, "state": _text, "sequence": _count}, {}),
    "state.cell": (("hydra",), {"cell": _text, "state": _text, "emergencyStop": _flag, "sequence": _count}, {}),
    "twin.model": (("eh3d",), {"project": _text, "kind": _one_of("board", "enclosure")}, {"model": (1, 1)}),
}


def _no_repeats(pairs: list[tuple[str, object]]) -> dict:
    keys = [key for key, _value in pairs]
    if len(keys) != len(set(keys)):
        raise ValueError("a field is given twice")
    return dict(pairs)


def _artifact_problem(item: object) -> str | None:
    if not isinstance(item, dict) or set(item) != {"role", "sha256", "size", "mediaType"}:
        return "an artifact has exactly role, sha256, size and mediaType"
    if not isinstance(item["sha256"], str) or not _SHA256.match(item["sha256"]):
        return "the sha256 of an artifact is 64 lower-case hexadecimal characters"
    if not _count(item["size"], 1, MAX_ARTIFACT_BYTES):
        return "the size of an artifact is out of range"
    if not isinstance(item["mediaType"], str) or not _MEDIA.match(item["mediaType"]):
        return "the media type of an artifact is not one"
    if not isinstance(item["role"], str):
        return "the role of an artifact is a text"
    return None


def check_message(raw: bytes) -> str | None:
    """None when the message is valid, else why it is not."""
    if len(raw) > MAX_MESSAGE_BYTES:
        return "the message is too long"
    try:
        message = json.loads(raw.decode("utf-8"), object_pairs_hook=_no_repeats)
    except (UnicodeDecodeError, ValueError, RecursionError) as error:
        return f"not one JSON object in UTF-8: {error}"
    if not isinstance(message, dict) or set(message) != {"contract", "version", "messageId", "sender", "type", "payload", "artifacts"}:
        return "a message has exactly contract, version, messageId, sender, type, payload and artifacts"
    if message["contract"] != CONTRACT or message["version"] != VERSION:
        return "another contract or another version"
    if not isinstance(message["messageId"], str) or not _ID.match(message["messageId"]):
        return "the messageId is 8 to 64 letters, digits, - or _"
    kind = message["type"]
    if not isinstance(kind, str) or kind not in TYPES:
        return "the type is not one of the contract"
    senders, fields, roles = TYPES[kind]
    if message["sender"] not in senders:
        return f"{kind} is not sent by that side"
    payload = message["payload"]
    if not isinstance(payload, dict) or set(payload) != set(fields):
        return f"the payload of {kind} has exactly: {', '.join(sorted(fields))}"
    for name, accepts in fields.items():
        if not accepts(payload[name]):
            return f"the field {name} is not valid"
    artifacts = message["artifacts"]
    if not isinstance(artifacts, list) or len(artifacts) > MAX_ARTIFACTS:
        return "artifacts is a list of at most 32"
    for item in artifacts:
        problem = _artifact_problem(item)
        if problem:
            return problem
        if item["role"] not in roles:
            return f"{kind} carries no artifact with the role {item['role']}"
    for role, (fewest, most) in roles.items():
        found = sum(1 for item in artifacts if item["role"] == role)
        if not fewest <= found <= most:
            return f"{kind} needs from {fewest} to {most} artifacts with the role {role}"
    return None


def check_artifact(item: dict, content: bytes) -> str | None:
    """None when `content` is the file the artifact cites, else why it is thrown away."""
    problem = _artifact_problem(item)
    if problem:
        return problem
    if len(content) != item["size"]:
        return "the size is not the cited one"
    if hashlib.sha256(content).hexdigest() != item["sha256"]:
        return "the sha256 is not the cited one"
    return None


def judge(vectors: dict) -> list[str]:
    """The vectors that are not judged as they say (empty: the checker conforms)."""
    wrong: list[str] = []
    for case in vectors["messages"]:
        raw = case["raw"].encode("utf-8") if "raw" in case else json.dumps(case["message"]).encode("utf-8")
        problem = check_message(raw)
        if (problem is None) != case["valid"]:
            wrong.append(f"{case['name']}: expected {'valid' if case['valid'] else 'invalid'}, got {problem or 'valid'}")
    for case in vectors["artifacts"]:
        problem = check_artifact(case["artifact"], case["content"].encode("utf-8"))
        if (problem is None) != case["valid"]:
            wrong.append(f"{case['name']}: expected {'valid' if case['valid'] else 'invalid'}, got {problem or 'valid'}")
    return wrong


def main(argv: list[str]) -> int:
    if "-h" in argv or "--help" in argv:
        print(__doc__)
        return 0
    if len(argv) != 1 or argv[0].startswith("-"):
        print("usage: bridge_contract.py VECTORS.json", file=sys.stderr)
        return 2
    try:
        vectors = json.loads(Path(argv[0]).read_text(encoding="utf-8"))
        wrong = judge(vectors)
    except (OSError, ValueError, KeyError, TypeError) as error:
        print(f"BRIDGE_CONTRACT=FAIL the vectors cannot be read: {error}", file=sys.stderr)
        return 1
    for line in wrong:
        print(line)
    print(f"BRIDGE_CONTRACT={'FAIL' if wrong else 'PASS'} messages={len(vectors['messages'])} artifacts={len(vectors['artifacts'])}")
    return 1 if wrong else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
