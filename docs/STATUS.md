# EH3D-HYDRA-BRIDGE: status

## Current state

EH3D-HYDRA-BRIDGE is planned. It holds the base that every repository of the suite carries (manifest, README files in eight languages, changelog, CI, shared checks), the written scope, requirements, dependencies, threat model and decisions, and tests that keep the register of requirements and the status page in step. It also holds the accepted contract 0.1 of the bridge (`CONTRACT.md`) with its conformance vectors, the identities of the two sides, the checkers of both, an exchange of files by hash through a folder, and a manifest of the adapter that the connector hub does not accept yet. There is no adapter, nothing has been run on a machine, and no capability of the bridge is complete.

## Capabilities

The official state of each capability is in `REQUIREMENTS.md`. The register has 11 requirements: 3 implemented, 5 prototype, 3 planned and 0 validated. By progress: 3 done, 5 partial, 0 pending and 3 blocked. This page never states a state that `REQUIREMENTS.md` does not.

## Open questions

* Whether the code of HYDRA-UMC judges the vectors of the accepted contract the same way: only the checkers of this repository have.
* The connector hub takes only an owner of HYDRA-UMC or URTC in a manifest, and the adapter is owned by EH3D: the hub has to accept an owner of EH3D.
* Exact capabilities of the HYDRA-UMC SDK and bridges to reuse.

## What it needs from other repositories

* EH3D-COMMON: the telemetry types.
* EH3D-SERVER: its API.
* HYDRA-UMC: the contracts and the connector hub that read the manifest.

## Known technical debt and omitted tests

* 120 tests: 81 of the base (the 3 of the repository, the 4 that keep the documents in step, the 9 that keep this register true and the 65 of the shared tools), 15 of the contract and manifest, 9 of the identities, 4 of the state link and 10 of the exchange of files.
* The assembly, vision and twin links and the transport are `planned`; each of those rows names the test that will show it.
