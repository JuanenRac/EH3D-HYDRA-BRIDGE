# EH3D-HYDRA-BRIDGE: the contract of the bridge

Status: **proposed, version 0.1**. Neither ecosystem has accepted it, no adapter sends or receives these messages and nothing here has crossed a network. It is written so that both sides can discuss something exact. While it is proposed it may change in any way.

## What it is for

The messages that EH3D and HYDRA-UMC exchange through the bridge, for the four links of the scope: assembly, vision, state and twin. It says nothing about the transport, the identities or the credentials: those are another requirement (HBRI-002).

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

Identifiers and names are texts of 1 to 128 characters without control characters; `reason` may be empty and has at most 512. Counts and sequences are whole numbers from 0 to 1000000000 (`boards` from 1 to 10000).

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

## Conformance

`contract/vectors.json` holds messages that are valid and messages that are not, each with the reason. A side conforms when it accepts every valid one and refuses every other one. `tools/bridge_contract.py` is a reference checker of the messages, for the vectors; it is not an adapter.

```bash
python -I tools/bridge_contract.py contract/vectors.json
```

Today only that checker has judged the vectors: no program of HYDRA-UMC has.

## What is open

* Whether HYDRA-UMC accepts this contract, and who owns the adapter on its side.
* The manifest of the adapter for the connector hub (`adapter-manifest.proposed.json`): the hub only accepts an `ownerProject` of HYDRA-UMC or URTC, so either the hub accepts one of EH3D or the owner of the adapter is a repository of HYDRA-UMC.
* The transport and the identities (HBRI-002).
* The format of the bill of materials and of the placement file inside their artifacts.
