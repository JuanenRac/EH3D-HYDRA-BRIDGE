<!-- =============================================================================
EH3D-HYDRA-BRIDGE
Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
GPL-3.0-or-later - see LICENSE
============================================================================= -->

<p align="center">
  <img src="images/EH3D_HYDRA_BRIDGE_BANNER.svg" alt="EH3D-HYDRA-BRIDGE banner" width="100%">
</p>

# 🛠️ EH3D-HYDRA-BRIDGE

<p align="center"><a href="README.md">🇺🇸 English</a> | <a href="README_spa.md">🇪🇸 Español</a> | <a href="README_fra.md">🇫🇷 Français</a> | <a href="README_ita.md">🇮🇹 Italiano</a> | <a href="README_deu.md">🇩🇪 Deutsch</a> | <a href="README_zho.md">🇨🇳 中文</a> | 🇯🇵 <b>日本語</b> | <a href="README_por.md">🇵🇹 Português</a></p>

### EH3D-HYDRA-BRIDGE：バージョン管理された契約を通じてデータを交換する、EH3D と HYDRA-UMC の間のアダプターとして計画中。契約とそのアイデンティティは承認済みですが、アダプターはまだありません。

<p align="center">
  <img src="https://img.shields.io/badge/License-GPL%203.0--or--later-blue.svg" alt="GPL 3.0 or later">
  <img src="https://img.shields.io/badge/Stack-Markdown%20%2B%20Python-blue.svg" alt="Markdown and Python">
  <img src="https://img.shields.io/badge/Languages-8-00E5FF.svg" alt="Languages">
  <img src="https://img.shields.io/badge/Tests-116-2EA043.svg" alt="Tests">
  <img src="https://img.shields.io/badge/Version-0.0.6-0f6cbd.svg" alt="Version">
  <img src="https://img.shields.io/badge/Maturity-scaffolding-FFB020.svg" alt="Maturity">
</p>

---

**正直さの確認 - 今日実際に動くもの：** アダプターはありません。EH3D-HYDRA-BRIDGE にあるのは、**承認済み**のブリッジ契約 0.1（[docs/CONTRACT.md](docs/CONTRACT.md)）とそのアイデンティティ、その適合性ベクトル、ベクトルの検査ツール 2 つ、フォルダを使ったハッシュによるファイル交換、そして HYDRA-UMC のコネクターハブがまだ受け付けないアダプターのマニフェストです。HYDRA-UMC はこれらを何も実行していません。メッセージを送受信するプログラムはなく、ネットワークを通ったこともありません。

---

> **安全性とセキュリティの現状：** このリポジトリは最初の段階で、安全装置ではありません。ここに書かれたことが、機械とそのコントローラーの上限、インターロック、非常停止の代わりになることはありません。

## 📋 ひと目で

| | |
|---|---|
| バージョン | `0.0.6` |
| 成熟度 | 足場 |
| テスト | 116 |
| 技術スタック | Markdown, Python 3.10+ |
| 実機での動作 | まだハードウェアでは実行していません |

**移動先：** [概要](#-概要) · [アーキテクチャ](#-アーキテクチャ) · [クイックスタート](#-クイックスタート) · [テスト](#-テスト) · [リポジトリの構成](#-リポジトリの構成) · [関連プロジェクト](#-関連プロジェクト)

## 🚦 プロジェクトの状況

各行はこのリポジトリの一部分で、信号は今日どこまで進んでいるかを示します。計画ではなく、リポジトリが示せるもの（テスト、ビルド、実行）に基づいて書かれています。

🟢 完了・検証済み · 🟡 動作する（既知の制限あり） · 🟠 一部のみ、または未検証 · 🔴 未実装または動作しない

| 領域 | 状態 | ここでの意味 |
|---|---|---|
| リポジトリ チェック | 🟡 | リポジトリ チェック、画像のチェック、116 件のテストはコンピューター上で実行され、通っています。 |
| テスト | 🟠 | 116 件：リポジトリの基盤が 80 件、契約、アイデンティティ、状態リンク、ファイル交換、マニフェストが 36 件。 |
| 実機 | 🟠 | どの機械やボードでも実行していません。ここにあるものは、ハードウェア上で試していません。 |
| 要件 | 🟠 | 11 件の要件のうち、3 件は実装済み、5 件はプロトタイプ、3 件は計画段階です。検証済みのものはなく、すべてテストが作ったデータでしか動かしていません。 |
| 計画中の機能 | 🔴 | 未着手：アダプターはなく、4 つの連携はいずれも動きません。 |

## 🎯 概要

* **計画中：** EH3D-HYDRA-BRIDGE は、バージョン管理された契約を通じてデータを交換する EH3D と HYDRA-UMC の間のアダプターを目指し、独立したリポジトリで EH3D-SERVER と通信します（HYDRA-UMC の BRIDGE-* アダプターに対応）。現在あるのは承認済みの契約です。4 つの連携に対する 8 種類のメッセージで、機械を操作できるものは一つもなく、ファイルは SHA-256 で参照します。

## 🧩 EH3D での役割

EH3D-HYDRA-BRIDGE は EH3D Fabrication Suite の一部で、HYDRA-UMC のブリッジ アダプターに対応するものです。何をするか、まだ何をしないか、要件、他のリポジトリとの関係は `docs/` フォルダーに書かれています。

## 🏛️ アーキテクチャ

<p align="center">
  <img src="images/architecture.svg" alt="EH3D-HYDRA-BRIDGE のアーキテクチャ：誰が使い、何を持ち、何に依存するか" width="100%">
</p>

このリポジトリの各部分の関係：誰が使い、何を持ち、何に依存するか。図は `docs/architecture.json` から描かれ、コードと照合されます。

## 🚀 クイックスタート

Python 3.10 以降が必要で、インストールするものはありません。

```bash
python -I tools/ci_validate.py
python -I tools/make_architecture.py --check
python -I tools/make_structure.py --check --readmes
python -I -m unittest discover -s tools -p "test_*.py"
python -I tools/bridge_contract.py contract/vectors.json
```

## 🧪 テスト

テストは 116 件あり （`python -I -m unittest discover -s tools -p "test_*.py"`）、すべて通ります：基盤が 80 件、契約（ベクトル、参照検査ツール、マニフェスト）、アイデンティティ、状態リンク、ファイル交換が 36 件。ベクトルを判定したのはこのリポジトリの検査ツールだけです。

## 🏗️ ビルドとリリース

バージョンは `VERSION` ファイルと `eh3d.project.json` にあり、各バージョンには [CHANGELOG.md](CHANGELOG.md) の項目があります。ビルドするものはなく、リリースは GitHub で公開されます。

## 📂 リポジトリの構成

<p align="center">
  <img src="images/repository-structure.svg" alt="EH3D-HYDRA-BRIDGE のリポジトリ構成" width="100%">
</p>

<details>
<summary>ツリーのテキスト版</summary>

```text
EH3D-HYDRA-BRIDGE/
├── docs/
│   ├── architecture.json structure.json         2 つの図のデータ
│   ├── SCOPE.md REQUIREMENTS.md                 範囲と、要件一覧およびそれぞれのテスト
│   ├── CONTRACT.md                              ブリッジ契約とそのアイデンティティ
│   ├── adapter-manifest.proposed.json           アダプターのマニフェスト案
│   ├── DEPENDENCIES.md THREAT_MODEL.md          他のリポジトリとの関係と脅威モデル
│   ├── DECISIONS.md STATUS.md                   適用される決定事項と正直な状況
│   ├── NOT_YET.md RULES.md                      後回しにしたアイデアとコードの記述規則
│   └── adr/                                     承認された決定の記録
├── AGENTS.md                                    リポジトリを変更する人のための規則
├── tools/                                       リポジトリ チェック、そのテスト、画像のツール
├── contract/                                    契約の適合性ベクトル
├── images/                                      バナーとアーキテクチャ・リポジトリ構成の図
├── .github/                                     CI とダッシュボードのワークフロー、Issue と PR のテンプレート
├── eh3d.project.json                            マニフェスト：バージョン、役割、成熟度、ビルドコマンド
├── VERSION                                      リポジトリのバージョン
├── CHANGELOG.md                                 各バージョンの変更点
├── SECURITY.md SUPPORT.md                       脆弱性の報告方法と問い合わせ先
└── CONTRIBUTING.md CODE_OF_CONDUCT.md LICENSE   貢献方法、行動規範、ライセンス
```

</details>

## 🗺️ ロードマップと既知の制限

**現時点で分かっている制限**

* アダプターはありません。契約は承認済みですが HYDRA-UMC のプログラムはまだ実行しておらず、マニフェストの所有者は HYDRA-UMC のコネクターハブが受け付けないものです。

**次のステップ**

* HYDRA-UMC と契約を合意し、先方のアダプターの所有者を決めてから、認証と最初の連携をテスト付きで作成します。

## 🌍 言語

README とテキストは、英語、スペイン語、フランス語、イタリア語、ドイツ語、中国語、日本語、ヨーロッパポルトガル語で提供されています。

## 🔗 関連プロジェクト

* [EH3D-DOCS](https://github.com/JuanenRac/EH3D-DOCS)：スイートの地図、アーキテクチャ、規約、共有チェック
* 計画中の関係（未構築）（EH3D-COMMON, EH3D-SERVER, HYDRA-UMC-SDK, HYDRA-UMC-CONNECTOR-HUB, HYDRA-UMC-BRIDGE-OPENPNP, HYDRA-UMC-TWIN, EH3D-PHOENIX-PNP, EH3D-VISION-STUDIO）：[docs/DEPENDENCIES.md](docs/DEPENDENCIES.md) を参照

## 📚 ドキュメント

* [スイートの規約](https://github.com/JuanenRac/EH3D-DOCS/blob/main/docs/CONVENTIONS.md)
* [変更履歴](CHANGELOG.md)
* [スコープ](docs/SCOPE.md)： このプログラムの目的、行わないこと、決して判断しないこと。
* [要件](docs/REQUIREMENTS.md)： 機能の一覧、それぞれの状態、それを示すテスト。
* [状況](docs/STATUS.md)： 存在するもの、足りないもの、まだ未決のこと。
* [まだ対象外](docs/NOT_YET.md)： このバージョンに含めなかった良いアイデア。
* [契約](docs/CONTRACT.md)： ブリッジのメッセージ、そのアイデンティティ、適合性ベクトル。
* [リポジトリ変更の規則](AGENTS.md)： リポジトリを変更する人のための規則。

## 🤝 コントリビュートとコミュニティ

* プル リクエストの前に `python -I tools/ci_validate.py` と基盤のテストを実行してください。すべて通る必要があります。[CONTRIBUTING.md](CONTRIBUTING.md) と[行動規範](CODE_OF_CONDUCT.md)を参照してください。
* README は 8 言語あります。文章を変更するときは 8 つのファイルすべてを変更し、2 つの図は `docs/architecture.json` と `docs/structure.json` から `tools/make_architecture.py` と `tools/make_structure.py` で描画します。
* 脆弱性は非公開で報告してください：[SECURITY.md](SECURITY.md)。質問、アイデア、報告：electrohobby3d@gmail.com（[SUPPORT.md](SUPPORT.md)）。

## 👤 作者

**JuanenRac (Electro Hobby 3D)** · electrohobby3d@gmail.com

## 📜 ライセンス

ソフトウェア：GPL-3.0-or-later。[LICENSE](LICENSE) を参照。スイートのハードウェア設計には CERN OHL-S を使います。
