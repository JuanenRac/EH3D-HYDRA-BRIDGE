<!-- =============================================================================
EH3D-HYDRA-BRIDGE
Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
GPL-3.0-or-later - see LICENSE
============================================================================= -->

<p align="center">
  <img src="images/EH3D_HYDRA_BRIDGE_BANNER.svg" alt="EH3D-HYDRA-BRIDGE banner" width="100%">
</p>

# 🛠️ EH3D-HYDRA-BRIDGE

<p align="center">🇺🇸 <b>English</b> | <a href="README_spa.md">🇪🇸 Español</a> | <a href="README_fra.md">🇫🇷 Français</a> | <a href="README_ita.md">🇮🇹 Italiano</a> | <a href="README_deu.md">🇩🇪 Deutsch</a> | <a href="README_zho.md">🇨🇳 中文</a> | <a href="README_jpn.md">🇯🇵 日本語</a> | <a href="README_por.md">🇵🇹 Português</a></p>

### EH3D-HYDRA-BRIDGE: planned as an adapter between EH3D and HYDRA-UMC that exchanges data through versioned contracts. A proposed contract with its identities; no adapter yet.

<p align="center">
  <img src="https://img.shields.io/badge/License-GPL%203.0--or--later-blue.svg" alt="GPL 3.0 or later">
  <img src="https://img.shields.io/badge/Stack-Markdown%20%2B%20Python-blue.svg" alt="Markdown and Python">
  <img src="https://img.shields.io/badge/Languages-8-00E5FF.svg" alt="Languages">
  <img src="https://img.shields.io/badge/Tests-116-2EA043.svg" alt="Tests">
  <img src="https://img.shields.io/badge/Version-0.0.5-0f6cbd.svg" alt="Version">
  <img src="https://img.shields.io/badge/Maturity-scaffolding-FFB020.svg" alt="Maturity">
</p>

---

**Honesty check - what actually runs today:** no adapter. EH3D-HYDRA-BRIDGE holds the **proposed** contract 0.1 of the bridge ([docs/CONTRACT.md](docs/CONTRACT.md)) with its identities, its conformance vectors, two checkers of those vectors, an exchange of files by hash through a folder and a manifest of the adapter that the connector hub of HYDRA-UMC does not accept yet. HYDRA-UMC has not accepted or run any of it. No program sends or receives a message, and nothing has crossed a network.

---

> **Safety and security status:** this repository is at its first steps and is not a safety system. Nothing written here replaces the limits, interlocks and emergency stop of the machine and its controller.

## 📋 At a glance

| | |
|---|---|
| Version | `0.0.5` |
| Maturity | Scaffolding |
| Tests | 116 |
| Stack | Markdown, Python 3.10+ |
| On real hardware | Not run on hardware yet |

**Jump to:** [Overview](#-overview) · [Architecture](#-architecture) · [Quick start](#-quick-start) · [Testing](#-testing) · [Repository Structure](#-repository-structure) · [Related Projects](#-related-projects)

## 🚦 Project status

Each line is one part of this repository and the light says how far it is today. It is written from what the repository can show (tests, builds, runs), not from what is planned.

🟢 Done and verified · 🟡 Works, with known limits · 🟠 Partly done or not verified yet · 🔴 Not done or not working

| Area | State | What it means here |
|---|---|---|
| Repository checks | 🟡 | The repository check, the check of the pictures and the 116 tests run on a computer and pass. |
| Tests | 🟠 | 116 tests: 80 of the base of the repository and 36 of the contract, the identities, the state link, the exchange of files and the manifest. |
| Real hardware | 🟠 | Not run on any machine or board: nothing here has been tried on hardware. |
| Requirements | 🟠 | Of the 11 requirements, 3 are implemented, 5 are at prototype and 3 are planned; none is validated, and everything has only run on data made by the tests. |
| Planned function | 🔴 | Not started: there is no adapter and none of the four links works. |

## 🎯 Overview

* **Planned:** EH3D-HYDRA-BRIDGE is meant to be an adapter between EH3D and HYDRA-UMC that exchanges data through versioned contracts, in its own repository, talking to EH3D-SERVER, twin of the BRIDGE-* adapters of HYDRA-UMC. What exists is the proposal of the contract: eight message types for the four links, none of which can command a machine, with files cited by their SHA-256.

## 🧩 Role in EH3D

EH3D-HYDRA-BRIDGE is part of the EH3D Fabrication Suite and the counterpart of the bridge adapters of HYDRA-UMC. What it will do, what it will not do yet, its requirements and its relations with other repositories are written in the `docs/` folder.

## 🏛️ Architecture

<p align="center">
  <img src="images/architecture.svg" alt="EH3D-HYDRA-BRIDGE architecture: who uses it, what it holds and what it depends on" width="100%">
</p>

How the parts of this repository fit together: who uses it, what it holds and what it depends on. The picture is drawn from `docs/architecture.json` and checked against the code.

## 🚀 Quick start

You need Python 3.10 or newer; there is nothing to install.

```bash
python -I tools/ci_validate.py
python -I tools/make_architecture.py --check
python -I tools/make_structure.py --check --readmes
python -I -m unittest discover -s tools -p "test_*.py"
python -I tools/bridge_contract.py contract/vectors.json
```

## 🧪 Testing

There are 116 tests (`python -I -m unittest discover -s tools -p "test_*.py"`), and they pass: 80 of the base and 36 of the contract (its vectors, the reference checker, the manifest), of the identities, of the state link and of the exchange of files. The vectors have only been judged by the checkers of this repository.

## 🏗️ Build & Release

The version lives in the `VERSION` file and in `eh3d.project.json`, and each version has its entry in [CHANGELOG.md](CHANGELOG.md). There is nothing to build; releases are published on GitHub.

## 📂 Repository Structure

<p align="center">
  <img src="images/repository-structure.svg" alt="Repository structure of EH3D-HYDRA-BRIDGE" width="100%">
</p>

<details>
<summary>Text version of the tree</summary>

```text
EH3D-HYDRA-BRIDGE/
├── docs/
│   ├── architecture.json structure.json         the data of the two pictures
│   ├── SCOPE.md REQUIREMENTS.md                 the scope, and the register of requirements with the test of each
│   ├── CONTRACT.md                              the contract of the bridge and its identities
│   ├── adapter-manifest.proposed.json           the proposed manifest of the adapter
│   ├── DEPENDENCIES.md THREAT_MODEL.md          relations with other repositories and the threat model
│   ├── DECISIONS.md STATUS.md                   decisions that apply here and the honest status
│   ├── NOT_YET.md RULES.md                      ideas left for later and rules for writing code
│   └── adr/                                     the accepted decision records
├── AGENTS.md                                    rules for anyone who changes the repository
├── tools/                                       the repository check, its tests and the picture tools
├── contract/                                    the conformance vectors of the contract
├── images/                                      banner and the Architecture and Repository Structure pictures
├── .github/                                     CI and dashboard workflows, issue and pull-request templates
├── eh3d.project.json                            manifest: version, role, maturity and build command
├── VERSION                                      the version of the repository
├── CHANGELOG.md                                 what changed in each version
├── SECURITY.md SUPPORT.md                       how to report a vulnerability and where to ask
└── CONTRIBUTING.md CODE_OF_CONDUCT.md LICENSE   how to contribute, the code of conduct and the licence
```

</details>

## 🗺️ Roadmap & Known limits

**Known limits today**

* There is no adapter. The contract is a proposal that nobody has accepted, and the manifest has an owner the connector hub of HYDRA-UMC does not take.

**Next**

* Agree the contract with HYDRA-UMC, decide who owns the adapter on its side, then write the identities and the first link with tests.

## 🌍 Languages

README and texts exist in English, Spanish, French, Italian, German, Chinese, Japanese and European Portuguese.

## 🔗 Related Projects

* [EH3D-DOCS](https://github.com/JuanenRac/EH3D-DOCS): the map of the suite, its architecture, the conventions and the shared checks
* Planned relations, not built yet (EH3D-COMMON, EH3D-SERVER, HYDRA-UMC-SDK, HYDRA-UMC-CONNECTOR-HUB, HYDRA-UMC-BRIDGE-OPENPNP, HYDRA-UMC-TWIN, EH3D-PHOENIX-PNP, EH3D-VISION-STUDIO): see [docs/DEPENDENCIES.md](docs/DEPENDENCIES.md)

## 📚 Documentation

* [The conventions of the suite](https://github.com/JuanenRac/EH3D-DOCS/blob/main/docs/CONVENTIONS.md)
* [Changelog](CHANGELOG.md)
* [Scope](docs/SCOPE.md): what the program is for, what it will not do and what it never decides.
* [Requirements](docs/REQUIREMENTS.md): the register of capabilities, the state of each and the test that shows it.
* [Status](docs/STATUS.md): what exists, what is missing and what is still open.
* [Not yet](docs/NOT_YET.md): good ideas that are left out of this version.
* [Contract](docs/CONTRACT.md): the messages of the bridge, their identities and their conformance vectors.
* [Rules for changing the repository](AGENTS.md): the rules for anyone who changes the repository.

## 🤝 Contributing & Community

* Before a pull request run `python -I tools/ci_validate.py` and the tests of the base: all must pass. See [CONTRIBUTING.md](CONTRIBUTING.md) and the [code of conduct](CODE_OF_CONDUCT.md).
* The README exists in eight languages: a change to the text is made in all eight files, and the two pictures are drawn from `docs/architecture.json` and `docs/structure.json` by `tools/make_architecture.py` and `tools/make_structure.py`.
* Report a vulnerability privately: [SECURITY.md](SECURITY.md). Questions, ideas and reports: electrohobby3d@gmail.com ([SUPPORT.md](SUPPORT.md)).

## 👤 AUTHOR

**JuanenRac (Electro Hobby 3D)** · electrohobby3d@gmail.com

## 📜 LICENSE

Software: GPL-3.0-or-later. See [LICENSE](LICENSE). Hardware designs of the suite use CERN OHL-S.
