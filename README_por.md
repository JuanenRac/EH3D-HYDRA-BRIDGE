<!-- =============================================================================
EH3D-HYDRA-BRIDGE
Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
GPL-3.0-or-later - see LICENSE
============================================================================= -->

<p align="center">
  <img src="images/EH3D_HYDRA_BRIDGE_BANNER.svg" alt="EH3D-HYDRA-BRIDGE banner" width="100%">
</p>

# 🛠️ EH3D-HYDRA-BRIDGE

<p align="center"><a href="README.md">🇺🇸 English</a> | <a href="README_spa.md">🇪🇸 Español</a> | <a href="README_fra.md">🇫🇷 Français</a> | <a href="README_ita.md">🇮🇹 Italiano</a> | <a href="README_deu.md">🇩🇪 Deutsch</a> | <a href="README_zho.md">🇨🇳 中文</a> | <a href="README_jpn.md">🇯🇵 日本語</a> | 🇵🇹 <b>Português</b></p>

### EH3D-HYDRA-BRIDGE: planeado como um adaptador entre o EH3D e o HYDRA-UMC que troca dados através de contratos versionados. Um contrato aceite com as suas identidades; ainda sem adaptador.

<p align="center">
  <img src="https://img.shields.io/badge/License-GPL%203.0--or--later-blue.svg" alt="GPL 3.0 or later">
  <img src="https://img.shields.io/badge/Stack-Markdown%20%2B%20Python-blue.svg" alt="Markdown and Python">
  <img src="https://img.shields.io/badge/Languages-8-00E5FF.svg" alt="Languages">
  <img src="https://img.shields.io/badge/Tests-116-2EA043.svg" alt="Tests">
  <img src="https://img.shields.io/badge/Version-0.0.6-0f6cbd.svg" alt="Version">
  <img src="https://img.shields.io/badge/Maturity-scaffolding-FFB020.svg" alt="Maturity">
</p>

---

**Verificação de honestidade - o que funciona hoje:** nenhum adaptador. O EH3D-HYDRA-BRIDGE contém o contrato 0.1 **aceite** da ponte ([docs/CONTRACT.md](docs/CONTRACT.md)) com as suas identidades, os seus vetores de conformidade, dois verificadores desses vetores, uma troca de ficheiros por hash através de uma pasta e um manifesto do adaptador que o concentrador de conectores do HYDRA-UMC ainda não aceita. O HYDRA-UMC não executou nada disto. Nenhum programa envia nem recebe uma mensagem, e nada atravessou uma rede.

---

> **Estado de segurança (safety) e de segurança informática:** este repositório está nos primeiros passos e não é um sistema de segurança (safety). Nada do que está escrito aqui substitui os limites, os bloqueios e a paragem de emergência da máquina e do seu controlador.

## 📋 Num relance

| | |
|---|---|
| Versão | `0.0.6` |
| Maturidade | Estrutura inicial |
| Testes | 116 |
| Tecnologias | Markdown, Python 3.10+ |
| Em hardware real | Ainda não executado em hardware |

**Ir para:** [Visão geral](#-visão-geral) · [Arquitetura](#-arquitetura) · [Início rápido](#-início-rápido) · [Testes](#-testes) · [Estrutura do repositório](#-estrutura-do-repositório) · [Projetos relacionados](#-projetos-relacionados)

## 🚦 Estado do projeto

Cada linha é uma parte deste repositório e a luz diz até onde chega hoje. É escrita com o que o repositório consegue demonstrar (testes, compilações, execuções), não com o que está previsto.

🟢 Feito e verificado · 🟡 Funciona, com limites conhecidos · 🟠 Feito a meio ou ainda por verificar · 🔴 Por fazer ou a não funcionar

| Área | Estado | O que significa aqui |
|---|---|---|
| Verificações do repositório | 🟡 | A verificação do repositório, a das imagens e os 116 testes correm num computador e passam. |
| Testes | 🟠 | 116 testes: 80 da base do repositório e 36 do contrato, das identidades, da ligação de estado, da troca de ficheiros e do manifesto. |
| Hardware real | 🟠 | Não foi executado em nenhuma máquina nem placa: nada aqui foi experimentado em hardware. |
| Requisitos | 🟠 | Dos 11 requisitos, 3 estão implementados, 5 em protótipo e 3 planeados; nenhum está validado e tudo só correu com dados feitos pelos testes. |
| Função planeada | 🔴 | Por começar: não há adaptador e nenhuma das quatro ligações funciona. |

## 🎯 Visão geral

* **Planeado:** o EH3D-HYDRA-BRIDGE pretende ser um adaptador entre o EH3D e o HYDRA-UMC que troca dados através de contratos versionados, num repositório próprio, a comunicar com o EH3D-SERVER, par dos adaptadores BRIDGE-* do HYDRA-UMC. O que existe é o contrato aceite: oito tipos de mensagem para as quatro ligações, nenhum capaz de comandar uma máquina, com os ficheiros citados pelo seu SHA-256.

## 🧩 Papel no EH3D

EH3D-HYDRA-BRIDGE faz parte da EH3D Fabrication Suite e é a contraparte dos adaptadores-ponte do HYDRA-UMC. O que fará, o que ainda não fará, os seus requisitos e as suas relações com outros repositórios estão escritos na pasta `docs/`.

## 🏛️ Arquitetura

<p align="center">
  <img src="images/architecture.svg" alt="Arquitetura de EH3D-HYDRA-BRIDGE: quem o usa, o que contém e de que depende" width="100%">
</p>

Como as partes deste repositório se encaixam: quem o usa, o que contém e de que depende. A imagem é desenhada a partir de `docs/architecture.json` e verificada com o código.

## 🚀 Início rápido

Precisa de Python 3.10 ou mais recente; não há nada a instalar.

```bash
python -I tools/ci_validate.py
python -I tools/make_architecture.py --check
python -I tools/make_structure.py --check --readmes
python -I -m unittest discover -s tools -p "test_*.py"
python -I tools/bridge_contract.py contract/vectors.json
```

## 🧪 Testes

Há 116 testes (`python -I -m unittest discover -s tools -p "test_*.py"`), e passam: 80 da base e 36 do contrato (os seus vetores, o verificador de referência, o manifesto), das identidades, da ligação de estado e da troca de ficheiros. Os vetores só foram avaliados pelos verificadores deste repositório.

## 🏗️ Compilação e publicação

A versão vive no ficheiro `VERSION` e em `eh3d.project.json`, e cada versão tem a sua entrada em [CHANGELOG.md](CHANGELOG.md). Não há nada a compilar; as versões são publicadas no GitHub.

## 📂 Estrutura do repositório

<p align="center">
  <img src="images/repository-structure.svg" alt="Estrutura do repositório EH3D-HYDRA-BRIDGE" width="100%">
</p>

<details>
<summary>Versão em texto da árvore</summary>

```text
EH3D-HYDRA-BRIDGE/
├── docs/
│   ├── architecture.json structure.json         os dados das duas imagens
│   ├── SCOPE.md REQUIREMENTS.md                 o âmbito e o registo de requisitos com o teste de cada um
│   ├── CONTRACT.md                              o contrato da ponte e as suas identidades
│   ├── adapter-manifest.proposed.json           o manifesto proposto do adaptador
│   ├── DEPENDENCIES.md THREAT_MODEL.md          relações com outros repositórios e modelo de ameaças
│   ├── DECISIONS.md STATUS.md                   decisões que se aplicam aqui e estado honesto
│   ├── NOT_YET.md RULES.md                      ideias para mais tarde e regras para escrever código
│   └── adr/                                     os registos das decisões aceites
├── AGENTS.md                                    regras para quem altera o repositório
├── tools/                                       a verificação do repositório, os seus testes e as ferramentas das imagens
├── contract/                                    os vetores de conformidade do contrato
├── images/                                      banner e as imagens de Arquitetura e Estrutura do repositório
├── .github/                                     fluxos de CI e do painel, modelos de issues e pull requests
├── eh3d.project.json                            manifesto: versão, papel, maturidade e comando de compilação
├── VERSION                                      a versão do repositório
├── CHANGELOG.md                                 o que mudou em cada versão
├── SECURITY.md SUPPORT.md                       como comunicar uma vulnerabilidade e onde perguntar
└── CONTRIBUTING.md CODE_OF_CONDUCT.md LICENSE   como contribuir, o código de conduta e a licença
```

</details>

## 🗺️ Roteiro e limites conhecidos

**Limites conhecidos hoje**

* Não há adaptador. O contrato está aceite, mas nenhum programa do HYDRA-UMC o executou, e o manifesto tem um proprietário que o concentrador de conectores do HYDRA-UMC não admite.

**A seguir**

* Acordar o contrato com o HYDRA-UMC, decidir quem é dono do adaptador do lado dele e depois escrever as identidades e a primeira ligação com testes.

## 🌍 Idiomas

O README e os textos existem em inglês, espanhol, francês, italiano, alemão, chinês, japonês e português europeu.

## 🔗 Projetos relacionados

* [EH3D-DOCS](https://github.com/JuanenRac/EH3D-DOCS): o mapa da suite, a sua arquitetura, as convenções e as verificações partilhadas
* Relações planeadas, ainda por construir (EH3D-COMMON, EH3D-SERVER, HYDRA-UMC-SDK, HYDRA-UMC-CONNECTOR-HUB, HYDRA-UMC-BRIDGE-OPENPNP, HYDRA-UMC-TWIN, EH3D-PHOENIX-PNP, EH3D-VISION-STUDIO): ver [docs/DEPENDENCIES.md](docs/DEPENDENCIES.md)

## 📚 Documentação

* [As convenções da suite](https://github.com/JuanenRac/EH3D-DOCS/blob/main/docs/CONVENTIONS.md)
* [Registo de alterações](CHANGELOG.md)
* [Âmbito](docs/SCOPE.md): para que serve o programa, o que não fará e o que nunca decide.
* [Requisitos](docs/REQUIREMENTS.md): o registo das capacidades, o estado de cada uma e o teste que a mostra.
* [Estado](docs/STATUS.md): o que existe, o que falta e o que continua em aberto.
* [Ainda não](docs/NOT_YET.md): boas ideias que ficam fora desta versão.
* [Contrato](docs/CONTRACT.md): as mensagens da ponte, as suas identidades e os seus vetores de conformidade.
* [Regras para alterar o repositório](AGENTS.md): as regras para quem altera o repositório.

## 🤝 Contribuir e comunidade

* Antes de um pull request, execute `python -I tools/ci_validate.py` e os testes da base: tudo tem de passar. Consulte [CONTRIBUTING.md](CONTRIBUTING.md) e o [código de conduta](CODE_OF_CONDUCT.md).
* O README existe em oito idiomas: uma alteração ao texto faz-se nos oito ficheiros, e as duas imagens são desenhadas a partir de `docs/architecture.json` e `docs/structure.json` com `tools/make_architecture.py` e `tools/make_structure.py`.
* Comunique uma vulnerabilidade em privado: [SECURITY.md](SECURITY.md). Perguntas, ideias e relatórios: electrohobby3d@gmail.com ([SUPPORT.md](SUPPORT.md)).

## 👤 AUTOR

**JuanenRac (Electro Hobby 3D)** · electrohobby3d@gmail.com

## 📜 LICENÇA

Software: GPL-3.0-or-later. Ver [LICENSE](LICENSE). Os projetos de hardware da suite usam a CERN OHL-S.
