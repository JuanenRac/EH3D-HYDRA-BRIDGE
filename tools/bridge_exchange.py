#!/usr/bin/env python3
# =============================================================================
# EH3D-HYDRA-BRIDGE - tools/bridge_exchange.py
# Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
# GPL-3.0-or-later - see LICENSE
# =============================================================================
"""The reference exchange of files by hash of the bridge (docs/CONTRACT.md, "Artifacts, exchanged by hash"): a folder that holds each file under its
SHA-256. A person or a program copies the folder to the other side; nothing here opens a connection, so it is not an adapter.

    python -I tools/bridge_exchange.py put FOLDER FILE ROLE MEDIATYPE     store a file and print the artifact that cites it
    python -I tools/bridge_exchange.py check FOLDER MESSAGE.json          say whether the message is valid and every file it cites is there and right
    python -I tools/bridge_exchange.py get FOLDER MESSAGE.json ROLE OUT   write the file of that role of the message to OUT, which must not exist

Exit code: 0 done, 1 refused (with the reason), 2 for a wrong use.
"""
from __future__ import annotations

import hashlib
import json
import os
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # `python -I` leaves the folder of the script out
import bridge_contract as contract

_CHUNK = 1 << 20
ROLES = frozenset(role for _senders, _fields, roles in contract.TYPES.values() for role in roles)


class Refused(ValueError):
    """Why a file is not stored or not handed over."""


def _copy_hashing(source: Path, folder: Path, limit: int) -> tuple[Path, str, int]:
    """Copy at most `limit` bytes of a regular file into a new temporary file of `folder`; returns it with the SHA-256 and the size of what was copied."""
    if source.is_symlink() or not source.is_file():
        raise Refused("it is not a regular file")
    digest, size = hashlib.sha256(), 0
    handle, name = tempfile.mkstemp(dir=folder, prefix=".part-")
    part = Path(name)
    try:
        with os.fdopen(handle, "wb") as out, source.open("rb") as data:
            while chunk := data.read(_CHUNK):
                size += len(chunk)
                if size > limit:
                    raise Refused("the file is larger than allowed")
                digest.update(chunk)
                out.write(chunk)
    except BaseException:
        part.unlink(missing_ok=True)
        raise
    return part, digest.hexdigest(), size


def _usual_mode(path: Path) -> None:
    """A temporary file is only readable by who made it: give it the permissions of any new file, so that the other side can read the folder."""
    if os.name == "posix":
        mask = os.umask(0)
        os.umask(mask)
        path.chmod(0o666 & ~mask)


def put(folder: Path, source: Path, role: str, media_type: str) -> dict:
    """Store `source` under its SHA-256 and return the artifact that cites it. The same content is stored once; a damaged copy is written again."""
    if role not in ROLES:
        raise Refused("the role is not one of the contract: " + ", ".join(sorted(ROLES)))
    folder.mkdir(parents=True, exist_ok=True)
    part, sha256, size = _copy_hashing(source, folder, contract.MAX_ARTIFACT_BYTES)
    try:
        artifact = {"role": role, "sha256": sha256, "size": size, "mediaType": media_type}
        problem = contract._artifact_problem(artifact)
        if problem:
            raise Refused(problem)
        _usual_mode(part)
        os.replace(part, folder / sha256)
    finally:
        part.unlink(missing_ok=True)
    return artifact


def fetch(folder: Path, artifact: dict, destination: Path) -> None:
    """Write the file that `artifact` cites to `destination`, which must not exist. A file that does not agree with the citation is never written there."""
    problem = contract._artifact_problem(artifact)
    if problem:
        raise Refused(problem)
    if destination.exists() or destination.is_symlink():
        raise Refused("the destination exists")
    # the name is the hash, which the check above holds to 64 hexadecimal digits: it cannot name a file outside the folder
    part, sha256, size = _copy_hashing(folder / artifact["sha256"], destination.parent, artifact["size"])
    try:
        if size != artifact["size"]:
            raise Refused("the size is not the cited one")
        if sha256 != artifact["sha256"]:
            raise Refused("the sha256 is not the cited one")
        _usual_mode(part)
        os.replace(part, destination)
    finally:
        part.unlink(missing_ok=True)


def read_message(path: Path) -> dict:
    """The message of a file, only when it is valid under the contract."""
    with path.open("rb") as data:
        raw = data.read(contract.MAX_MESSAGE_BYTES + 1)
    problem = contract.check_message(raw)
    if problem:
        raise Refused(problem)
    return json.loads(raw.decode("utf-8"))


def check_files(folder: Path, message: dict) -> list[str]:
    """What is wrong with the files that a valid message cites (empty: every one is there and agrees, so the message counts as received)."""
    wrong: list[str] = []
    with tempfile.TemporaryDirectory() as work:
        for index, artifact in enumerate(message["artifacts"]):
            try:
                fetch(folder, artifact, Path(work) / str(index))
            except (Refused, OSError) as error:
                reason = str(error) if isinstance(error, Refused) else "it cannot be read"
                wrong.append(f"{artifact['role']} {artifact['sha256'][:12]}: {reason}")
    return wrong


def main(argv: list[str]) -> int:
    if "-h" in argv or "--help" in argv:
        print(__doc__)
        return 0
    wanted = {"put": 5, "check": 3, "get": 5}
    if not argv or wanted.get(argv[0]) != len(argv):
        print("usage: bridge_exchange.py put FOLDER FILE ROLE MEDIATYPE | check FOLDER MESSAGE | get FOLDER MESSAGE ROLE OUT", file=sys.stderr)
        return 2
    folder = Path(argv[1])
    try:
        if argv[0] == "put":
            print(json.dumps(put(folder, Path(argv[2]), argv[3], argv[4]), indent=1))
            return 0
        message = read_message(Path(argv[2]))
        if argv[0] == "check":
            wrong = check_files(folder, message)
            for line in wrong:
                print(line)
            print(f"BRIDGE_EXCHANGE={'FAIL' if wrong else 'PASS'} artifacts={len(message['artifacts'])}")
            return 1 if wrong else 0
        cited = [item for item in message["artifacts"] if item["role"] == argv[3]]
        if len(cited) != 1:
            raise Refused("the message does not cite exactly one file with that role")
        fetch(folder, cited[0], Path(argv[4]))
        print(f"BRIDGE_EXCHANGE=PASS {cited[0]['sha256']}")
        return 0
    except (Refused, OSError) as error:
        print(f"BRIDGE_EXCHANGE=FAIL {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
