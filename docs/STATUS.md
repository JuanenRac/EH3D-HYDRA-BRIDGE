# EH3D-HYDRA-BRIDGE: status

## Current state

EH3D-HYDRA-BRIDGE is planned. It holds the base that every repository of the suite carries (manifest, README files in eight languages, changelog, CI, shared checks), the written scope, requirements, dependencies, threat model and decisions, and tests that keep the register of requirements and the status page in step. It also holds a proposed contract of the bridge (`CONTRACT.md`) with conformance vectors and a checker of them, and a proposed manifest of the adapter. There is no adapter, nothing has been run on a machine, and no capability of the bridge is complete.

## Capabilities

The official state of each capability is in `REQUIREMENTS.md`. The register has 11 requirements: 3 implemented, 3 prototype, 5 planned and 0 validated. By progress: 3 done, 3 partial, 0 pending and 5 blocked. This page never states a state that `REQUIREMENTS.md` does not.

## Open questions

* Whether HYDRA-UMC accepts the proposed contract, and who owns the adapter on its side.
* The connector hub takes only an owner of HYDRA-UMC or URTC in a manifest: the hub changes, or the adapter is owned by a repository of HYDRA-UMC.
* Exact capabilities of the HYDRA-UMC SDK and bridges to reuse.

## What it needs from other repositories

* EH3D-COMMON: the telemetry types.
* EH3D-SERVER: its API.
* HYDRA-UMC: the contracts and the connector hub that read the manifest.

## Known technical debt and omitted tests

* 93 tests: 80 of the base (the 3 of the repository, the 3 that keep the documents in step, the 9 that keep this register true and the 65 of the shared tools) and 13 of the proposed contract and manifest.
* The links, the identities and the transport are `planned`; each of those rows names the test that will show it.
