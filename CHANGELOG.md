# Changelog

All notable changes to this project are documented here.

## [Unreleased]

## [0.0.8] - Stricter texts of the exchange and commands that start

**Contract:** unsafe characters in a text are refused and the missing types are declared in the proposed manifest.

**Fixes:** the documented commands start, and files of the exchange get the usual permissions on Linux.

### Fixed

- A text with a lone surrogate, a control character of the second block or a character that turns its direction is refused, and the contract says that characters are code points and how whole numbers are written; seven new vectors.
- The proposed manifest declares the three types that were missing.
- On Linux a file of the exchange gets the usual permissions of a new file instead of being readable only by who stored it.
- The roadmap of the README files and the documents no longer ask for what is already done or say that there is no code.

- **The documented commands start (fix):** `python -I tools/bridge_exchange.py` and `bridge_identity.py` stopped because they could not find the module next to them.

- A zizmor check of the GitHub workflows runs on every pull request and push that changes them; it is advice, only findings of high severity or above fail the run.

## [0.0.7] - Fixes and improvements

### Fixed

- **The three reference checkers end a wrong use with 2, the code of the suite (fix, changes exit codes).** They ended with 64, an unknown option given to `bridge_contract.py` or `bridge_identity.py` was read as a file and ended with 1, and `--help` after a command of `bridge_exchange.py` was refused.

### Changed

- **One word for one thing in the translations:** Spanish says "archivo" (it said "fichero" in places); Chinese says "机器" for the machine. The term the suite already used most was taken; no native speaker reviewed it.
- **The contract 0.1 is accepted, and the adapter belongs to EH3D:** `docs/CONTRACT.md`, the two vector files, the register of requirements, the scope, the status page and the READMEs in eight languages say `accepted` instead of `proposed`; the messages do not change, and a change of them is a new version of the contract with new vectors. No program of HYDRA-UMC has run it and the connector hub does not accept the manifest of the adapter yet.

## [0.0.6] - Proposed identities and a read only state link

### Added

- **The identities of the two sides:** the section "Identities" of the contract says that each side has one service identity (`eh3d-adapter`, `hydra-adapter`) with a credential of at most 90 days, a scope of types, a revoked flag and the fingerprint of the client certificate of the connection. `tools/bridge_identity.py` is the reference checker and `contract/identity-vectors.json` holds 12 cases: a revoked, an expired, a not yet valid and a scope-less credential, another certificate, a type outside the scope, a side that sends what the other side sends, and a credential that lives too long are refused. No connection is opened and no certificate is checked.

- **The state link is read only for EH3D, and a test says it:** `tools/test_state.py` checks that only HYDRA-UMC says the state of the cell, that nothing EH3D sends carries a field of the cell or of its emergency stop, that the emergency stop is a flag and never a text, and that a credential of EH3D cannot carry the state of the cell even with that scope.

- **The manifest of the adapter reads the four links:** `docs/adapter-manifest.proposed.json` adds `assembly.result` and `state.cell` to its read capabilities, and a test keeps each capability a type of the contract; the connector hub of HYDRA-UMC still takes only an owner of HYDRA-UMC or URTC, so it does not accept it.

- **Files are exchanged by hash through a folder:** `tools/bridge_exchange.py` stores a file under its SHA-256 (`put`), says whether a message is valid and every file it cites is there and right (`check`) and writes a cited file only when it agrees (`get`). Nothing carries the folder to the other side.

- **The contract stays a proposal:** HYDRA-UMC has not accepted it. The register of requirements has 5 prototype rows (the identities and the state link are new) and 3 planned; the READMEs in eight languages, the status page and the tree of the repository follow; 23 new tests (116 in all).

### Changed

- The requirement row of the project status in the eight READMEs gives the numbers of the register of requirements (implemented, prototype and planned).

- The README now starts with the name and e-mail of the author.

## [0.0.5] - First proposal of the bridge contract

- **No workflow runs on a timer any more:** the scheduled triggers (and the notice sent to the central dashboard, where there was one) are removed, so GitHub Actions only works on the software of this repository when it changes or when a person starts it.

- **A first proposal of the contract of the bridge (not accepted by either ecosystem):** `docs/CONTRACT.md` defines one JSON message with eight types for the four links; the list is closed and no type commands a machine, and the state of the cell is only ever said by HYDRA-UMC. `contract/vectors.json` holds valid and invalid messages and `tools/bridge_contract.py` judges them; no program of HYDRA-UMC has.
- **Files are exchanged by hash:** a message cites a file by role, SHA-256, size and media type, and a file that does not agree is thrown away.
- **A proposed manifest of the adapter:** `docs/adapter-manifest.proposed.json`, with read capabilities only. The connector hub of HYDRA-UMC does not accept it yet, because its schema takes only an owner of HYDRA-UMC or URTC. 13 new tests.

- **The validation of the repository refuses the address of a real machine of the workshop:** `tools/ci_validate.py` (the shared copy) fails when a tracked file holds it and asks for an address of the documentation range (192.0.2.0/24).

## [0.0.4] - More tests and the current shared checks

- **Tests for the shared tools of the base:** `tools/test_shared_tools.py` adds 65 tests that run the lessons linter, the workflow check, the CHANGELOG check of a pull request and the banner check on small inputs made by the test itself: the findings of each rule, the baselines (damaged, missing, written and read again), the exit codes (0, 1 and 64) and the order and shape of what they print. The base now has 80 tests.
- **The register of requirements names a test for each row:** `docs/REQUIREMENTS.md` has one row for each capability with an identifier (`HBRI-001` on), its state (planned, prototype, implemented or validated), how far it is (done, partial, pending or blocked), its evidence (simulator, host-test or none), the test that shows it and its limits; a capability that is not written names the test that will show it. `tools/test_requirements.py` reads the table and fails when a test does not exist, when a state does not agree with the progress or the evidence, when `docs/STATUS.md` does not say the same numbers, when a README does not link the documents or when a document holds a date or a private reference. `docs/SCOPE.md`, `docs/STATUS.md` and `docs/NOT_YET.md` are rewritten to the same shape and the eight READMEs link the five documents.
- The shared workflow checker (`tools/workflow_hygiene.py`) is the current one of the documentation hub: the filters under a trigger (branches, paths, types) are no longer read as events.

## [0.0.3] - Tests that keep the requirements and the status in step

- **The title of the 0.0.2 section says what it contains:** the brand, the shared checks and the hardened workflows (the repository has no library, command line or tests of its own yet).

- **The shared validation tools are updated:** the validator also runs the workflow and lessons checks of the suite with their latest rules, including a check to run before every push.
- **The CI validation checks the workflows and the lessons of past CI failures against a baseline:** `tools/workflow_hygiene.py` and `tools/lessons_lint.py` (copies of the shared tools) run in the validation, and only findings that are not in `tools/workflow_hygiene_baseline.json` and `tools/lessons_lint_baseline.json` fail it, so what exists today stays as it is and a new one is caught. `python tools/workflow_hygiene.py --root . --detail` and `python tools/lessons_lint.py --repo .` list the findings.
- **The validation of the CI is the reusable one of the documentation hub:** the job `validate` calls `validate.yml` of EH3D-DOCS (pinned by commit) and the check of the CHANGELOG is a job of its own.
- **A test keeps the register of requirements and the status page in agreement:** the identifiers must run `HBRI-001`, `HBRI-002`, ... with no gap or repetition, each state must be one of planned, prototype, implemented or validated, the count that the status page gives must be the number of rows, and a page that says all are planned fails the day a row is not.
- **A test ties the maturity of the manifest to the presence of code:** while the repository has no `Cargo.toml` and no `src/`, the manifest must say `scaffolding` with no evidence; the day code appears, the test fails until the manifest and the README say how far it is.
- **A test keeps the shape of the tables of the threat model and of the ideas left for later:** every row has the columns of its table and none of them is empty.

## [0.0.2] - The brand, the shared checks and the hardened workflows

- **Brand:** Add the application icon and the logos of the program.
- **Shared checks updated:** the validator also compares the badge and the Version row of the README with the manifest, fails when one of its checks cannot run, and the CHANGELOG step of the workflow reads the base branch from the environment.
- **The workflows are hardened:** every action is pinned by its commit with its version in a comment, and the checkouts keep no credentials.

## [0.0.1] - The base of the repository

- **The base that every repository of the suite has:** the manifest, the README files in eight languages, this changelog, the CI workflow, the issue and pull-request templates, and the shared checks of EH3D-DOCS (the repository check and the drawers of the two README pictures).
- **A planned project, described honestly:** the scope, the requirements (all planned), the relations with other repositories, the threat model, the decisions that apply and the rules for writing code are in `docs/`; there is no code yet.
