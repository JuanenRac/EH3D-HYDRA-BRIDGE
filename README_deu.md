<!-- =============================================================================
EH3D-HYDRA-BRIDGE
Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
GPL-3.0-or-later - see LICENSE
============================================================================= -->

<p align="center">
  <img src="images/EH3D_HYDRA_BRIDGE_BANNER.svg" alt="EH3D-HYDRA-BRIDGE banner" width="100%">
</p>

# 🛠️ EH3D-HYDRA-BRIDGE

<p align="center"><a href="README.md">🇺🇸 English</a> | <a href="README_spa.md">🇪🇸 Español</a> | <a href="README_fra.md">🇫🇷 Français</a> | <a href="README_ita.md">🇮🇹 Italiano</a> | 🇩🇪 <b>Deutsch</b> | <a href="README_zho.md">🇨🇳 中文</a> | <a href="README_jpn.md">🇯🇵 日本語</a> | <a href="README_por.md">🇵🇹 Português</a></p>

### EH3D-HYDRA-BRIDGE: geplant als ein Adapter zwischen EH3D und HYDRA-UMC, der Daten über versionierte Verträge austauscht. Ein vorgeschlagener Vertrag mit seinen Identitäten; noch kein Adapter.

<p align="center">
  <img src="https://img.shields.io/badge/License-GPL%203.0--or--later-blue.svg" alt="GPL 3.0 or later">
  <img src="https://img.shields.io/badge/Stack-Markdown%20%2B%20Python-blue.svg" alt="Markdown and Python">
  <img src="https://img.shields.io/badge/Languages-8-00E5FF.svg" alt="Languages">
  <img src="https://img.shields.io/badge/Tests-116-2EA043.svg" alt="Tests">
  <img src="https://img.shields.io/badge/Version-0.0.5-0f6cbd.svg" alt="Version">
  <img src="https://img.shields.io/badge/Maturity-scaffolding-FFB020.svg" alt="Maturity">
</p>

---

**Ehrlichkeitscheck - was heute tatsächlich läuft:** kein Adapter. EH3D-HYDRA-BRIDGE enthält den **vorgeschlagenen** Vertrag 0.1 der Brücke ([docs/CONTRACT.md](docs/CONTRACT.md)) mit seinen Identitäten, seine Konformitätsvektoren, zwei Prüfer für diese Vektoren, einen Dateiaustausch per Hash über einen Ordner und ein Manifest des Adapters, das der Connector-Hub von HYDRA-UMC noch nicht annimmt. HYDRA-UMC hat nichts davon angenommen oder ausgeführt. Kein Programm sendet oder empfängt eine Nachricht, und nichts ging je über ein Netz.

---

> **Stand von Sicherheit und IT-Sicherheit:** dieses Repository steht am Anfang und ist kein Sicherheitssystem (Safety). Nichts hier Geschriebenes ersetzt die Grenzen, Verriegelungen und den Not-Aus der Maschine und ihrer Steuerung.

## 📋 Auf einen Blick

| | |
|---|---|
| Version | `0.0.5` |
| Reifegrad | Gerüst |
| Tests | 116 |
| Technologie-Stack | Markdown, Python 3.10+ |
| Auf echter Hardware | Noch nicht auf Hardware ausgeführt |

**Springe zu:** [Überblick](#-überblick) · [Architektur](#-architektur) · [Schnellstart](#-schnellstart) · [Tests](#-tests) · [Struktur des Repositorys](#-struktur-des-repositorys) · [Verwandte Projekte](#-verwandte-projekte)

## 🚦 Projektstatus

Jede Zeile ist ein Teil dieses Repositorys, und die Ampel sagt, wie weit er heute ist. Sie beruht auf dem, was das Repository zeigen kann (Tests, Builds, Läufe), nicht auf dem, was geplant ist.

🟢 Fertig und überprüft · 🟡 Funktioniert, mit bekannten Grenzen · 🟠 Teilweise fertig oder noch nicht überprüft · 🔴 Nicht gemacht oder funktioniert nicht

| Bereich | Stand | Was das hier bedeutet |
|---|---|---|
| Repository-Prüfungen | 🟡 | Die Repository-Prüfung, die Prüfung der Bilder und die 116 Tests laufen auf einem Rechner und bestehen. |
| Tests | 🟠 | 116 Tests: 80 der Basis des Repositorys und 36 für den Vertrag, die Identitäten, die Zustandsverbindung, den Dateiaustausch und das Manifest. |
| Echte Hardware | 🟠 | Auf keiner Maschine und keiner Platine ausgeführt: nichts hier wurde auf Hardware ausprobiert. |
| Anforderungen | 🟠 | Von den 11 Anforderungen sind 3 umgesetzt, 5 im Prototyp und 3 geplant; keine ist validiert, und alles lief bisher nur mit von den Tests erzeugten Daten. |
| Geplante Funktion | 🔴 | Nicht begonnen: Es gibt keinen Adapter, und keine der vier Verbindungen funktioniert. |

## 🎯 Überblick

* **Geplant:** EH3D-HYDRA-BRIDGE soll ein Adapter zwischen EH3D und HYDRA-UMC werden, der Daten über versionierte Verträge austauscht, in einem eigenen Repository, im Gespräch mit EH3D-SERVER, als Gegenstück zu den BRIDGE-*-Adaptern von HYDRA-UMC. Vorhanden ist der Vorschlag des Vertrags: acht Nachrichtentypen für die vier Verbindungen, von denen keiner eine Maschine steuern kann, mit Dateien, die über ihren SHA-256 benannt werden.

## 🧩 Rolle in EH3D

EH3D-HYDRA-BRIDGE gehört zur EH3D Fabrication Suite und ist das Gegenstück zu den Brücken-Adaptern von HYDRA-UMC. Was es tun wird, was es noch nicht tun wird, seine Anforderungen und seine Beziehungen zu anderen Repositories stehen im Ordner `docs/`.

## 🏛️ Architektur

<p align="center">
  <img src="images/architecture.svg" alt="Architektur von EH3D-HYDRA-BRIDGE: wer es nutzt, was es enthält und wovon es abhängt" width="100%">
</p>

Wie die Teile dieses Repositorys zusammenpassen: wer es nutzt, was es enthält und wovon es abhängt. Das Bild wird aus `docs/architecture.json` gezeichnet und gegen den Code geprüft.

## 🚀 Schnellstart

Du brauchst Python 3.10 oder neuer; es gibt nichts zu installieren.

```bash
python -I tools/ci_validate.py
python -I tools/make_architecture.py --check
python -I tools/make_structure.py --check --readmes
python -I -m unittest discover -s tools -p "test_*.py"
python -I tools/bridge_contract.py contract/vectors.json
```

## 🧪 Tests

Es gibt 116 Tests (`python -I -m unittest discover -s tools -p "test_*.py"`), und sie bestehen: 80 der Basis und 36 für den Vertrag (seine Vektoren, der Referenzprüfer, das Manifest), die Identitäten, die Zustandsverbindung und den Dateiaustausch. Die Vektoren haben bisher nur die Prüfer dieses Repositorys beurteilt.

## 🏗️ Build und Veröffentlichung

Die Version steht in der Datei `VERSION` und in `eh3d.project.json`, und jede Version hat ihren Eintrag in [CHANGELOG.md](CHANGELOG.md). Es gibt nichts zu bauen; Releases werden auf GitHub veröffentlicht.

## 📂 Struktur des Repositorys

<p align="center">
  <img src="images/repository-structure.svg" alt="Struktur des Repositorys EH3D-HYDRA-BRIDGE" width="100%">
</p>

<details>
<summary>Textversion des Baums</summary>

```text
EH3D-HYDRA-BRIDGE/
├── docs/
│   ├── architecture.json structure.json         die Daten der beiden Bilder
│   ├── SCOPE.md REQUIREMENTS.md                 der Umfang und das Anforderungsregister mit dem Test jeder Anforderung
│   ├── CONTRACT.md                              der Vertrag der Brücke und seine Identitäten
│   ├── adapter-manifest.proposed.json           das vorgeschlagene Manifest des Adapters
│   ├── DEPENDENCIES.md THREAT_MODEL.md          Beziehungen zu anderen Repositories und Bedrohungsmodell
│   ├── DECISIONS.md STATUS.md                   hier geltende Entscheidungen und ehrlicher Status
│   ├── NOT_YET.md RULES.md                      Ideen für später und Regeln zum Schreiben von Code
│   └── adr/                                     die angenommenen Entscheidungsprotokolle
├── AGENTS.md                                    Regeln für alle, die das Repository ändern
├── tools/                                       die Repository-Prüfung, ihre Tests und die Bild-Werkzeuge
├── contract/                                    die Konformitätsvektoren des Vertrags
├── images/                                      Banner und die Bilder von Architektur und Repository-Struktur
├── .github/                                     CI- und Dashboard-Workflows, Vorlagen für Issues und Pull Requests
├── eh3d.project.json                            Manifest: Version, Rolle, Reifegrad und Build-Befehl
├── VERSION                                      die Version des Repositorys
├── CHANGELOG.md                                 was sich in jeder Version geändert hat
├── SECURITY.md SUPPORT.md                       Schwachstellen melden und Fragen stellen
└── CONTRIBUTING.md CODE_OF_CONDUCT.md LICENSE   Mitwirken, Verhaltenskodex und Lizenz
```

</details>

## 🗺️ Roadmap und bekannte Grenzen

**Bekannte Grenzen heute**

* Es gibt keinen Adapter. Der Vertrag ist ein Vorschlag, den niemand angenommen hat, und das Manifest hat einen Eigentümer, den der Connector-Hub von HYDRA-UMC nicht zulässt.

**Als Nächstes**

* Den Vertrag mit HYDRA-UMC vereinbaren, entscheiden, wem der Adapter auf dessen Seite gehört, dann die Identitäten und die erste Verbindung mit Tests schreiben.

## 🌍 Sprachen

README und Texte gibt es auf Englisch, Spanisch, Französisch, Italienisch, Deutsch, Chinesisch, Japanisch und europäischem Portugiesisch.

## 🔗 Verwandte Projekte

* [EH3D-DOCS](https://github.com/JuanenRac/EH3D-DOCS): die Karte der Suite, ihre Architektur, die Konventionen und die gemeinsamen Prüfungen
* Geplante Beziehungen, noch nicht gebaut (EH3D-COMMON, EH3D-SERVER, HYDRA-UMC-SDK, HYDRA-UMC-CONNECTOR-HUB, HYDRA-UMC-BRIDGE-OPENPNP, HYDRA-UMC-TWIN, EH3D-PHOENIX-PNP, EH3D-VISION-STUDIO): siehe [docs/DEPENDENCIES.md](docs/DEPENDENCIES.md)

## 📚 Dokumentation

* [Die Konventionen der Suite](https://github.com/JuanenRac/EH3D-DOCS/blob/main/docs/CONVENTIONS.md)
* [Änderungsprotokoll](CHANGELOG.md)
* [Umfang](docs/SCOPE.md): wofür das Programm da ist, was es nicht tut und was es nie entscheidet.
* [Anforderungen](docs/REQUIREMENTS.md): das Register der Fähigkeiten, der Stand jeder einzelnen und der Test, der sie zeigt.
* [Stand](docs/STATUS.md): was es gibt, was fehlt und was noch offen ist.
* [Noch nicht](docs/NOT_YET.md): gute Ideen, die in dieser Version fehlen.
* [Vertrag](docs/CONTRACT.md): die Nachrichten der Brücke, ihre Identitäten und ihre Konformitätsvektoren.
* [Regeln für Änderungen am Repository](AGENTS.md): die Regeln für alle, die das Repository ändern.

## 🤝 Mitwirken und Community

* Führe vor einem Pull Request `python -I tools/ci_validate.py` und die Tests der Basis aus: alles muss bestehen. Siehe [CONTRIBUTING.md](CONTRIBUTING.md) und den [Verhaltenskodex](CODE_OF_CONDUCT.md).
* Das README gibt es in acht Sprachen: Eine Textänderung wird in allen acht Dateien gemacht, und die beiden Bilder werden aus `docs/architecture.json` und `docs/structure.json` mit `tools/make_architecture.py` und `tools/make_structure.py` gezeichnet.
* Melde eine Schwachstelle privat: [SECURITY.md](SECURITY.md). Fragen, Ideen und Meldungen: electrohobby3d@gmail.com ([SUPPORT.md](SUPPORT.md)).

## 👤 AUTOR

**JuanenRac (Electro Hobby 3D)** · electrohobby3d@gmail.com

## 📜 LIZENZ

Software: GPL-3.0-or-later. Siehe [LICENSE](LICENSE). Die Hardware-Entwürfe der Suite verwenden die CERN OHL-S.
