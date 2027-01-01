# EH3D-HYDRA-BRIDGE: the contract of the bridge

Status: **accepted, version 0.1**. The owner of the suite accepted it, and the adapter is owned by EH3D (this repository). No adapter sends or receives these messages yet and nothing here has crossed a network. A change of the messages is a new version of the contract with new vectors, never an edit of 0.1.

## What it is for

The messages that EH3D and HYDRA-UMC exchange through the bridge, for the four links of the scope: assembly, vision, state and twin. It says nothing about the transport; the identities and the credentials are in the section "Identities" below.

## The message

A message is one JSON object, UTF-8, of at most 262144 bytes, with exactly these fields:

| Field | Value |
|---|---|
| `contract` | the text `eh3d-hydra-bridge` |
| `version` | the text `0.1` |
| `messageId` | 8 to 64 characters of `A-Z a-z 0-9 - _`; the sender never uses one twice |
| `sender` | `eh3d` or `hydra` |
| `type` | one of the types below |
| `payload` | an object with exactly the fields of the type |
| `artifacts` | a list of at most 32 artifacts; empty when the type carries none |

A field that is not in this page makes the message invalid, in the message, in the payload and in an artifact. A receiver refuses an invalid message whole and does nothing with part of it. A field given twice makes it invalid.

## The types

The list is closed: **there is no type that commands a machine**, so a request that crosses the bridge cannot start motion, change a limit or release an emergency stop.

| Type | Sender | Payload fields | Artifacts it needs |
|---|---|---|---|
| `assembly.request` | eh3d | `requestId`, `project`, `boards` (1 to 10000) | one `bom`, one `placement` |
| `assembly.status` | hydra | `requestId`, `state` (`received`, `refused`, `waiting`, `running`, `finished`, `stopped`), `reason` | none |
| `assembly.result` | hydra | `requestId`, `placed`, `failed` | at most one `report` |
| `vision.template` | eh3d or hydra | `templateId`, `name` | one `template` |
| `vision.result` | hydra | `requestId`, `templateId`, `verdict` (`ok`, `not-ok`, `cannot-judge`) | at most one `image`, at most one `report` |
| `state.telemetry` | eh3d | `machine`, `state`, `sequence` | none |
| `state.cell` | hydra | `cell`, `state`, `emergencyStop` (true or false), `sequence` | none |
| `twin.model` | eh3d | `project`, `kind` (`board` or `enclosure`) | one `model` |

Identifiers and names are texts of 1 to 128 characters; `reason` may be empty and has at most 512. A character is a Unicode code point (not a UTF-16 unit or a byte). No text holds a control character (U+0000 to U+001F and U+007F to U+009F), a lone surrogate or a character that changes the direction of the text (U+061C, U+200E, U+200F, U+202A to U+202E and U+2066 to U+2069). Counts and sequences are whole numbers from 0 to 1000000000 (`boards` from 1 to 10000), written without a decimal point or an exponent: `7.0` is refused.

`state.cell` is **read only** for EH3D: it shows the state of the cell, emergency stop included, and no message of EH3D answers it or changes it. A receiver that has not heard the state for longer than its own time limit shows it as unknown, never as safe.

## Artifacts, exchanged by hash

A file never travels inside a message. The message cites it, and the receiver fetches it by its hash:

| Field | Value |
|---|---|
| `role` | `bom`, `placement`, `report`, `template`, `image` or `model` |
| `sha256` | 64 lower-case hexadecimal characters |
| `size` | the size in bytes, from 1 to 268435456 |
| `mediaType` | a media type, such as `text/csv` |

The receiver uses a file only when its size and its SHA-256 are the cited ones; a file that does not agree is thrown away and the message counts as not received. The same hash is the same file, so it is fetched once.

## Identities

Each side has one service identity, `eh3d-adapter` and `hydra-adapter`, with its own credential. A credential is a record with exactly these fields:

| Field | Value |
|---|---|
| `identity` | the name of the side followed by `-adapter` |
| `side` | `eh3d` or `hydra`: the `sender` it may put in a message |
| `scopes` | a list of types of the contract that it may send, without repeats; **an empty list is refused** |
| `notBefore`, `expires` | whole seconds; the life is positive and at most 90 days; a credential is valid from `notBefore` and not at `expires` |
| `revoked` | true or false; **a revoked credential is refused** |
| `tlsFingerprint` | the SHA-256 of the client certificate of the connection, 64 lower-case hexadecimal characters: the transport is mutual TLS and the certificate of the connection must be the cited one |

A receiver refuses a message when the credential is revoked, expired, not valid yet, has no scope, or does not belong to the certificate of the connection; when the `sender` is not the side of the credential; and when the type is outside its scopes. The scope never widens what the contract says: a credential of EH3D with the scope `state.cell` still cannot say the state of the cell. The token or the key of a credential never travels in a message or in this repository; the manifest only names where it lives.

The reference exchange is a folder that holds each file under its SHA-256. It is copied to the other side by whoever carries it: no connection is opened.

```bash
python -I tools/bridge_exchange.py put FOLDER FILE ROLE MEDIATYPE
python -I tools/bridge_exchange.py check FOLDER MESSAGE.json
python -I tools/bridge_exchange.py get FOLDER MESSAGE.json ROLE OUT
```

A file is stored whole or not at all, the same content is stored once, `check` passes only when the message is valid and every file it cites is there and agrees, and `get` never writes a file that does not agree with its citation or overwrites one that exists.

## Conformance

`contract/vectors.json` holds messages that are valid and messages that are not, each with the reason. A side conforms when it accepts every valid one and refuses every other one. `tools/bridge_contract.py` is a reference checker of the messages, for the vectors; it is not an adapter.

```bash
python -I tools/bridge_contract.py contract/vectors.json
```

`contract/identity-vectors.json` does the same for the identities, and `tools/bridge_identity.py` is its reference checker:

```bash
python -I tools/bridge_identity.py contract/identity-vectors.json
```

Today only these checkers have judged the vectors: no program of HYDRA-UMC has.

## What is open

* That the code of HYDRA-UMC judges the vectors the same way: today only the checkers of this repository have.
* The manifest of the adapter for the connector hub (`adapter-manifest.proposed.json`): the adapter is owned by EH3D-HYDRA-BRIDGE, and the hub only accepts an `ownerProject` of HYDRA-UMC or URTC, so the hub has to accept one of EH3D.
* The transport itself (mutual TLS) and how a credential is issued, rotated and revoked: only the rules a receiver applies to a credential are written.
* The format of the bill of materials and of the placement file inside their artifacts.
