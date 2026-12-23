# EH3D-HYDRA-BRIDGE: requirements

This register is the single source of the state of each capability: `STATUS.md` and the README files cite it and never state a state that it does not. A state is one of `planned`, `prototype`, `implemented` and `validated`. `validated` means that a person has run the capability on a real machine and the evidence of the manifest says `bench` or `field`; nothing here is validated, because there is no adapter: the repository holds the written scope, requirements, dependencies and threat model of a bridge that is not built, and a proposed contract with its checks.

The register has 11 requirements: 3 implemented, 5 prototype, 3 planned and 0 validated. By progress: 3 done, 5 partial, 0 pending and 3 blocked. High coverage is not proof of correctness, so each row says how it is checked: the test that names it, and what it shows.

## How to read the register

* **ID:** `HBRI-NNN`, never reused and never renumbered; a new capability takes the next number.
* **State:** `implemented` is code that is complete and tested on a computer, `prototype` is part of the capability, `planned` is not written.
* **Progress:** `done`, `partial`, `pending` (can be written without hardware) or `blocked` (waits for hardware or for another program of the suite).
* **Evidence:** `simulator` when the test runs against a simulated adapter (none exists yet), `host-test` when it checks a calculation, a reader or a screen-less piece, `none` when nothing is written yet.
* **Test:** the acceptance criterion: `file::name` is the test `name` of `tools/file.py`. The test must exist. For a capability that is not written the cell says `planned:` and the name of the test that will show it; the day that test exists, the row must change.
* **Limits:** what is not done or not proven; a row that is `partial` or `blocked` always says it.

The check is `tools/test_requirements.py`: it reads this table, finds each test and fails when a state, a test or a count does not agree.

## The contract and the links

| ID | Requirement | State | Progress | Evidence | Test | Limits |
|---|---|---|---|---|---|---|
| HBRI-001 | Write the contract of the bridge with conformance vectors that both sides pass. | prototype | partial | host-test | `test_contract::test_every_vector_is_judged_as_it_says` | A proposal that HYDRA-UMC has not accepted; only the checker of this repository has judged the vectors. |
| HBRI-002 | Separate service identities, tokens and mutual TLS: revoked, expired and scope-less credentials are refused. | prototype | partial | host-test | `test_identity::test_revoked_expired_and_scopeless_credentials_are_refused` | Only the rules a receiver applies to a credential are written and judged (identity vectors); no connection is opened, no certificate is checked and nothing issues, rotates or revokes a credential. |
| HBRI-003 | Manifest of the adapter that the connector hub of HYDRA-UMC accepts. | prototype | partial | host-test | `test_manifest::test_the_proposed_manifest_lacks_only_an_owner_the_hub_accepts` | The manifest names EH3D as the owner, and the hub does not accept it: its schema takes only an owner of HYDRA-UMC or URTC, so the hub has to accept one of EH3D. |
| HBRI-004 | Assembly link: a pick-and-place request round-trips with status, results and traceability. | planned | blocked | none | `planned:test_assembly::test_a_request_round_trips_with_status_and_results` | Waits for HYDRA-UMC to accept the contract, the pick-and-place side of both ecosystems and a real machine for the last proof. |
| HBRI-005 | Vision link: a template round-trips unchanged and inspection results return to the project. | planned | blocked | none | `planned:test_vision::test_a_template_round_trips_unchanged` | Waits for HYDRA-UMC to accept the contract and for the vision tool and nodes, and the last proof needs a real machine. |
| HBRI-006 | State link: telemetry out, cell state and emergency stop in, read-only. | prototype | partial | host-test | `test_state::test_no_write_path_exists_for_the_cell_state` | The rules of the contract and of the identities are judged: no message of EH3D carries or answers the state of the cell. Nothing is sent, and the telemetry types of EH3D-COMMON are not used yet. |
| HBRI-007 | Twin link: the models of the board and the enclosure reach the twin catalogue with their hashes. | planned | blocked | none | `planned:test_twin::test_published_models_keep_their_hashes` | Waits for HYDRA-UMC to accept the contract and for the models of the design tools. |
| HBRI-008 | Exchange of artifacts by hash. | prototype | partial | host-test | `test_exchange::test_a_file_goes_and_comes_back_by_its_hash` | Files are stored in and taken from a folder by their SHA-256; nothing carries the folder to the other side and HYDRA-UMC has not used it. |

## The repository while it has no adapter

| ID | Requirement | State | Progress | Evidence | Test | Limits |
|---|---|---|---|---|---|---|
| HBRI-009 | The register of requirements agrees with the status page and its identifiers run without a gap. | implemented | done | host-test | `test_docs::test_the_register_of_requirements_agrees_with_the_status_page` | - |
| HBRI-010 | The maturity of the manifest agrees with the presence of code: no code, no evidence. | implemented | done | host-test | `test_docs::test_the_maturity_of_the_manifest_agrees_with_the_presence_of_code` | - |
| HBRI-011 | The tables of the threat model and of the ideas left for later keep their shape. | implemented | done | host-test | `test_docs::test_the_tables_of_the_other_pages_keep_their_shape` | - |
