# EH3D-HYDRA-BRIDGE: threat model

Basic model. The contract, its reference checkers and the exchange of files are written and tested; the adapter and the transport are not, so every row about them is a plan, not a result. The rows are the threats to design against from the first line of code.

| Threat | Planned mitigation | Planned test | State | Residual risk |
|---|---|---|---|---|
| A bridge credential used to reach a machine | scoped service identities; the bridge holds no machine job scopes | negative tests | planned | not assessed: nothing is implemented |
| Cell state or emergency stop written from EH3D | read-only path by construction | architecture test | planned | not assessed: nothing is implemented |
| Traffic on an untrusted network | TLS with mutual authentication | negative tests | planned | not assessed: nothing is implemented |
| Replay of old requests | identifiers and expiry in every request | replay tests | planned | not assessed: nothing is implemented |
| Corrupt or malicious project or input files (oversized entries, path tricks, deep nesting, resource exhaustion) | name rules, size and depth limits, bounded readers | fuzzing and hostile samples | planned | not assessed: nothing is implemented |
| Temporary files, logs and reports that reveal private designs | no private data in outputs; redaction | automated pattern search | planned | not assessed: nothing is implemented |
| Compromised dependency or binary | pinned versions, licence and advisory checks, software bill of materials for releases | CI checks | planned | not assessed: nothing is implemented |
| Power loss or forced close during a save | atomic write: temporary file, then rename; old file never deleted first | interruption tests at controlled points | planned | not assessed: nothing is implemented |

Minimum negative tests once there is code: hostile files and resource limits; secrets absent from logs, errors and reports; pinned dependencies and licence review before publishing. Report a vulnerability privately as described in SECURITY.md, without attaching private designs.
