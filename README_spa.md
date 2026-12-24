<!-- =============================================================================
EH3D-HYDRA-BRIDGE
Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
GPL-3.0-or-later - see LICENSE
============================================================================= -->

<p align="center">
  <img src="images/EH3D_HYDRA_BRIDGE_BANNER.svg" alt="EH3D-HYDRA-BRIDGE banner" width="100%">
</p>

# 🛠️ EH3D-HYDRA-BRIDGE

<p align="center"><a href="README.md">🇺🇸 English</a> | 🇪🇸 <b>Español</b> | <a href="README_fra.md">🇫🇷 Français</a> | <a href="README_ita.md">🇮🇹 Italiano</a> | <a href="README_deu.md">🇩🇪 Deutsch</a> | <a href="README_zho.md">🇨🇳 中文</a> | <a href="README_jpn.md">🇯🇵 日本語</a> | <a href="README_por.md">🇵🇹 Português</a></p>

### EH3D-HYDRA-BRIDGE: planificado como un adaptador entre EH3D y HYDRA-UMC que intercambia datos mediante contratos versionados. Un contrato aceptado con sus identidades; todavía sin adaptador.

<p align="center">
  <img src="https://img.shields.io/badge/License-GPL%203.0--or--later-blue.svg" alt="GPL 3.0 or later">
  <img src="https://img.shields.io/badge/Stack-Markdown%20%2B%20Python-blue.svg" alt="Markdown and Python">
  <img src="https://img.shields.io/badge/Languages-8-00E5FF.svg" alt="Languages">
  <img src="https://img.shields.io/badge/Tests-116-2EA043.svg" alt="Tests">
  <img src="https://img.shields.io/badge/Version-0.0.6-0f6cbd.svg" alt="Version">
  <img src="https://img.shields.io/badge/Maturity-scaffolding-FFB020.svg" alt="Maturity">
</p>

---

**Comprobación de honestidad - lo que se ejecuta hoy:** ningún adaptador. EH3D-HYDRA-BRIDGE contiene el contrato 0.1 **aceptado** del puente ([docs/CONTRACT.md](docs/CONTRACT.md)) con sus identidades, sus vectores de conformidad, dos comprobadores de esos vectores, un intercambio de ficheros por hash mediante una carpeta y un manifiesto del adaptador que el concentrador de conectores de HYDRA-UMC aún no acepta. HYDRA-UMC no ha ejecutado nada de esto. Ningún programa envía ni recibe un mensaje, y nada ha cruzado una red.

---

> **Estado de seguridad (safety) y de seguridad informática:** este repositorio está en sus primeros pasos y no es un sistema de seguridad (safety). Nada de lo escrito aquí sustituye los límites, los enclavamientos y la parada de emergencia de la máquina y de su controlador.

## 📋 De un vistazo

| | |
|---|---|
| Versión | `0.0.6` |
| Madurez | Andamiaje |
| Pruebas | 116 |
| Pila tecnológica | Markdown, Python 3.10+ |
| En hardware real | Aún no se ha ejecutado en hardware |

**Ir a:** [Resumen](#-resumen) · [Arquitectura](#-arquitectura) · [Inicio rápido](#-inicio-rápido) · [Pruebas](#-pruebas) · [Estructura del repositorio](#-estructura-del-repositorio) · [Proyectos relacionados](#-proyectos-relacionados)

## 🚦 Estado del proyecto

Cada línea es una parte de este repositorio y la luz dice hasta dónde llega hoy. Se escribe con lo que el repositorio puede demostrar (pruebas, compilaciones, ejecuciones), no con lo previsto.

🟢 Hecho y verificado · 🟡 Funciona, con límites conocidos · 🟠 Hecho a medias o sin verificar · 🔴 Sin hacer o sin funcionar

| Área | Estado | Qué significa aquí |
|---|---|---|
| Comprobaciones del repositorio | 🟡 | La comprobación del repositorio, la de las imágenes y las 116 pruebas se ejecutan en un ordenador y pasan. |
| Pruebas | 🟠 | 116 pruebas: 80 de la base del repositorio y 36 del contrato, las identidades, el enlace de estado, el intercambio de ficheros y el manifiesto. |
| Hardware real | 🟠 | No se ha ejecutado en ninguna máquina ni placa: nada de aquí se ha probado en hardware. |
| Requisitos | 🟠 | De los 11 requisitos, 3 están implementados, 5 en prototipo y 3 planificados; ninguno está validado y todo solo se ha ejecutado con datos hechos por las pruebas. |
| Función planificada | 🔴 | Sin empezar: no hay adaptador y ninguno de los cuatro enlaces funciona. |

## 🎯 Resumen

* **Planificado:** EH3D-HYDRA-BRIDGE pretende ser un adaptador entre EH3D y HYDRA-UMC que intercambia datos mediante contratos versionados, en su propio repositorio, hablando con EH3D-SERVER, gemelo de los adaptadores BRIDGE-* de HYDRA-UMC. Lo que existe es el contrato aceptado: ocho tipos de mensaje para los cuatro enlaces, ninguno capaz de mandar una máquina, con los ficheros citados por su SHA-256.

## 🧩 Papel en EH3D

EH3D-HYDRA-BRIDGE forma parte de la EH3D Fabrication Suite y es la contraparte de los adaptadores puente de HYDRA-UMC. Lo que hará, lo que todavía no hará, sus requisitos y sus relaciones con otros repositorios están escritos en la carpeta `docs/`.

## 🏛️ Arquitectura

<p align="center">
  <img src="images/architecture.svg" alt="Arquitectura de EH3D-HYDRA-BRIDGE: quién lo usa, qué contiene y de qué depende" width="100%">
</p>

Cómo encajan las partes de este repositorio: quién lo usa, qué contiene y de qué depende. La imagen se dibuja desde `docs/architecture.json` y se comprueba contra el código.

## 🚀 Inicio rápido

Necesitas Python 3.10 o posterior; no hay nada que instalar.

```bash
python -I tools/ci_validate.py
python -I tools/make_architecture.py --check
python -I tools/make_structure.py --check --readmes
python -I -m unittest discover -s tools -p "test_*.py"
python -I tools/bridge_contract.py contract/vectors.json
```

## 🧪 Pruebas

Hay 116 pruebas (`python -I -m unittest discover -s tools -p "test_*.py"`), y pasan: 80 de la base y 36 del contrato (sus vectores, el comprobador de referencia, el manifiesto), de las identidades, del enlace de estado y del intercambio de ficheros. Los vectores solo los han juzgado los comprobadores de este repositorio.

## 🏗️ Compilación y publicación

La versión vive en el fichero `VERSION` y en `eh3d.project.json`, y cada versión tiene su entrada en [CHANGELOG.md](CHANGELOG.md). No hay nada que compilar; las versiones se publican en GitHub.

## 📂 Estructura del repositorio

<p align="center">
  <img src="images/repository-structure.svg" alt="Estructura del repositorio EH3D-HYDRA-BRIDGE" width="100%">
</p>

<details>
<summary>Versión en texto del árbol</summary>

```text
EH3D-HYDRA-BRIDGE/
├── docs/
│   ├── architecture.json structure.json         los datos de las dos imágenes
│   ├── SCOPE.md REQUIREMENTS.md                 el alcance y el registro de requisitos con la prueba de cada uno
│   ├── CONTRACT.md                              el contrato del puente y sus identidades
│   ├── adapter-manifest.proposed.json           el manifiesto propuesto del adaptador
│   ├── DEPENDENCIES.md THREAT_MODEL.md          relaciones con otros repositorios y modelo de amenazas
│   ├── DECISIONS.md STATUS.md                   decisiones que se aplican aquí y estado honesto
│   ├── NOT_YET.md RULES.md                      ideas para más adelante y reglas para escribir código
│   └── adr/                                     los registros de decisiones aceptadas
├── AGENTS.md                                    reglas para quien cambia el repositorio
├── tools/                                       la comprobación del repositorio, sus pruebas y las herramientas de las imágenes
├── contract/                                    los vectores de conformidad del contrato
├── images/                                      banner y las imágenes de Arquitectura y Estructura del repositorio
├── .github/                                     flujos de CI y del panel, plantillas de issues y pull requests
├── eh3d.project.json                            manifiesto: versión, rol, madurez y comando de compilación
├── VERSION                                      la versión del repositorio
├── CHANGELOG.md                                 qué cambió en cada versión
├── SECURITY.md SUPPORT.md                       cómo informar de una vulnerabilidad y dónde preguntar
└── CONTRIBUTING.md CODE_OF_CONDUCT.md LICENSE   cómo contribuir, el código de conducta y la licencia
```

</details>

## 🗺️ Hoja de ruta y límites conocidos

**Límites conocidos hoy**

* No hay adaptador. El contrato está aceptado pero ningún programa de HYDRA-UMC lo ha ejecutado, y el manifiesto tiene un propietario que el concentrador de conectores de HYDRA-UMC no admite.

**Siguiente**

* Acordar el contrato con HYDRA-UMC, decidir quién es dueño del adaptador por su lado y escribir después las identidades y el primer enlace con pruebas.

## 🌍 Idiomas

El README y los textos existen en inglés, español, francés, italiano, alemán, chino, japonés y portugués de Portugal.

## 🔗 Proyectos relacionados

* [EH3D-DOCS](https://github.com/JuanenRac/EH3D-DOCS): el mapa de la suite, su arquitectura, las convenciones y las comprobaciones compartidas
* Relaciones planificadas, aún sin construir (EH3D-COMMON, EH3D-SERVER, HYDRA-UMC-SDK, HYDRA-UMC-CONNECTOR-HUB, HYDRA-UMC-BRIDGE-OPENPNP, HYDRA-UMC-TWIN, EH3D-PHOENIX-PNP, EH3D-VISION-STUDIO): véase [docs/DEPENDENCIES.md](docs/DEPENDENCIES.md)

## 📚 Documentación

* [Las convenciones de la suite](https://github.com/JuanenRac/EH3D-DOCS/blob/main/docs/CONVENTIONS.md)
* [Registro de cambios](CHANGELOG.md)
* [Alcance](docs/SCOPE.md): para qué sirve el programa, qué no hará y qué no decide nunca.
* [Requisitos](docs/REQUIREMENTS.md): el registro de capacidades, el estado de cada una y la prueba que la muestra.
* [Estado](docs/STATUS.md): qué existe, qué falta y qué sigue abierto.
* [Todavía no](docs/NOT_YET.md): buenas ideas que quedan fuera de esta versión.
* [Contrato](docs/CONTRACT.md): los mensajes del puente, sus identidades y sus vectores de conformidad.
* [Reglas para cambiar el repositorio](AGENTS.md): las reglas para quien cambie el repositorio.

## 🤝 Contribuir y comunidad

* Antes de una pull request ejecuta `python -I tools/ci_validate.py` y las pruebas de la base: todo debe pasar. Consulta [CONTRIBUTING.md](CONTRIBUTING.md) y el [código de conducta](CODE_OF_CONDUCT.md).
* El README existe en ocho idiomas: un cambio en el texto se hace en los ocho archivos, y las dos imágenes se dibujan a partir de `docs/architecture.json` y `docs/structure.json` con `tools/make_architecture.py` y `tools/make_structure.py`.
* Informa de una vulnerabilidad en privado: [SECURITY.md](SECURITY.md). Preguntas, ideas e informes: electrohobby3d@gmail.com ([SUPPORT.md](SUPPORT.md)).

## 👤 AUTOR

**JuanenRac (Electro Hobby 3D)** · electrohobby3d@gmail.com

## 📜 LICENCIA

Software: GPL-3.0-or-later. Véase [LICENSE](LICENSE). Los diseños de hardware de la suite usan CERN OHL-S.
