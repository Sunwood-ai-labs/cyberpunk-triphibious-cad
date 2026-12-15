<div align="center">

<img src="assets/readme/header.png" alt="Cyberpunk Triphibious CAD: Ten land, sea and air vehicles, rebuilt part by part as SolidCraft CAD" width="100%">

# Cyberpunk Triphibious CAD

Ten fictional land, sea and air vehicles, rebuilt part by part as closed SolidCraft solids from AI-generated 3D drafts. Open the garage, drag the divider and compare each draft with its CAD from the same viewpoint.

[![CI status](https://github.com/Sunwood-ai-labs/cyberpunk-triphibious-cad/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/Sunwood-ai-labs/cyberpunk-triphibious-cad/actions/workflows/ci.yml) [![Latest release](https://img.shields.io/github/v/release/Sunwood-ai-labs/cyberpunk-triphibious-cad)](https://github.com/Sunwood-ai-labs/cyberpunk-triphibious-cad/releases/latest) [![MIT license](https://img.shields.io/github/license/Sunwood-ai-labs/cyberpunk-triphibious-cad)](https://github.com/Sunwood-ai-labs/cyberpunk-triphibious-cad/blob/main/LICENSE)

[![English README](https://img.shields.io/badge/README-English-52d6c8)](README.md) [![日本語 README](https://img.shields.io/badge/README-日本語-52d6c8)](README.ja.md) [![Live 3D garage](https://img.shields.io/badge/Live-3D%20garage-ededed)](https://sunwood-ai-labs.github.io/cyberpunk-triphibious-cad/?lang=en)

</div>

## ✨ Overview

- 10 vehicles, 1,308 closed solids in total.
- Every vehicle ships as SolidCraft (`.sc`), STEP, STL, a coloured GLB and the parameter JSON that builds it.
- Each folder also holds the AI-generated draft GLB, the draft measurements the CAD was built from, and the recorded checks.
- The 3D garage compares draft and CAD with a draggable divider, side by side, as an overlay, or CAD only.

## 🎬 Live demo

Open the [3D garage](https://sunwood-ai-labs.github.io/cyberpunk-triphibious-cad/?lang=en) and pick a vehicle on the left. Drag the divider to compare the draft (left) with the CAD (right). Keys: ← → switch vehicles, 1–4 switch the view mode, V cycles the viewpoint.

<img src="assets/readme/demo-desktop.en.png" alt="3D garage on a desktop screen: draft and CAD of one vehicle split by a divider, with the vehicle list and specs" width="100%">


## 🚗 Vehicles

Dimensions are the STEP bounding box in millimetres. IoU is the silhouette intersection over union between the draft and the CAD (100% means identical).

|#|Vehicle|Concept|Solids|X × Y × Z (mm)|IoU % top / side / front|Files|
|---|---|---|---:|---|---|---|
|01|KAIRO-01|Neo-Tokyo VTOL Amphibious Cyber Coupe|88|98.0 × 58.7 × 189.5|96.5 / 95.5 / 92.8|[SC](cars/01_kairo01/model.sc) · [JSON](cars/01_kairo01/model.json) · [STEP](cars/01_kairo01/model.step) · [STL](cars/01_kairo01/model.stl) · [GLB](cars/01_kairo01/model.glb) · [compare](cars/01_kairo01/compare_draft_vs_cad.png)|
|02|MANTA-RAY X|Submersible Hydro-Wing Stealth Interceptor|138|199.0 × 70.0 × 177.1|94.1 / 92.8 / 92.2|[SC](cars/02_manta/model.sc) · [JSON](cars/02_manta/model.json) · [STEP](cars/02_manta/model.step) · [STL](cars/02_manta/model.stl) · [GLB](cars/02_manta/model.glb) · [compare](cars/02_manta/compare_draft_vs_cad.png)|
|03|KABUTO|Armored Triphibious 6x6 Dropship Truck|250|149.0 × 100.6 × 189.5|90.5 / 91.3 / 88.9|[SC](cars/03_kabuto/model.sc) · [JSON](cars/03_kabuto/model.json) · [STEP](cars/03_kabuto/model.step) · [STL](cars/03_kabuto/model.stl) · [GLB](cars/03_kabuto/model.glb) · [compare](cars/03_kabuto/compare_draft_vs_cad.png)|
|04|SUZUME|Shibuya Micro Triphibious Kei-Car|127|128.0 × 129.0 × 190.0|95.1 / 95.6 / 93.3|[SC](cars/04_suzume/model.sc) · [JSON](cars/04_suzume/model.json) · [STEP](cars/04_suzume/model.step) · [STL](cars/04_suzume/model.stl) · [GLB](cars/04_suzume/model.glb) · [compare](cars/04_suzume/compare_draft_vs_cad.png)|
|05|ORCA|Deep-Sea & Stratosphere Recon SUV|121|103.0 × 85.0 × 198.0|94.6 / 92.0 / 89.9|[SC](cars/05_orca/model.sc) · [JSON](cars/05_orca/model.json) · [STEP](cars/05_orca/model.step) · [STL](cars/05_orca/model.stl) · [GLB](cars/05_orca/model.glb) · [compare](cars/05_orca/compare_draft_vs_cad.png)|
|06|RAIJU|Enclosed Triphibious Cyber Tilt-Rotor Trike|111|150.0 × 96.5 × 200.0|88.1 / 90.7 / 89.3|[SC](cars/06_raiju/model.sc) · [JSON](cars/06_raiju/model.json) · [STEP](cars/06_raiju/model.step) · [STL](cars/06_raiju/model.stl) · [GLB](cars/06_raiju/model.glb) · [compare](cars/06_raiju/compare_draft_vs_cad.png)|
|07|YAMATO|Neo-Osaka Amphibious Hover-Crawler Van|137|130.8 × 102.5 × 198.0|95.1 / 95.3 / 85.7|[SC](cars/07_yamato/model.sc) · [JSON](cars/07_yamato/model.json) · [STEP](cars/07_yamato/model.step) · [STL](cars/07_yamato/model.stl) · [GLB](cars/07_yamato/model.glb) · [compare](cars/07_yamato/compare_draft_vs_cad.png)|
|08|DRAGONFLY|Tandem-Wing Amphibious Cyber Buggy|111|126.0 × 87.9 × 198.0|91.3 / 94.6 / 87.9|[SC](cars/08_dragonfly/model.sc) · [JSON](cars/08_dragonfly/model.json) · [STEP](cars/08_dragonfly/model.step) · [STL](cars/08_dragonfly/model.stl) · [GLB](cars/08_dragonfly/model.glb) · [compare](cars/08_dragonfly/compare_draft_vs_cad.png)|
|09|SHARK JET99|Triphibious Hydroplane & Sky-Racer Wedge|104|152.6 × 63.0 × 197.9|95.8 / 94.5 / 89.5|[SC](cars/09_shark_jet99/model.sc) · [JSON](cars/09_shark_jet99/model.json) · [STEP](cars/09_shark_jet99/model.step) · [STL](cars/09_shark_jet99/model.stl) · [GLB](cars/09_shark_jet99/model.glb) · [compare](cars/09_shark_jet99/compare_draft_vs_cad.png)|
|10|AEGIS NOMAD|All-Weather Arctic/Ocean/Air Command Rig|121|123.4 × 105.2 × 198.0|90.4 / 91.8 / 88.6|[SC](cars/10_aegis_nomad/model.sc) · [JSON](cars/10_aegis_nomad/model.json) · [STEP](cars/10_aegis_nomad/model.step) · [STL](cars/10_aegis_nomad/model.stl) · [GLB](cars/10_aegis_nomad/model.glb) · [compare](cars/10_aegis_nomad/compare_draft_vs_cad.png)|

[Manifest with SHA-256 of every file](cars/manifest.json)

## 🖼️ Gallery

Each vehicle: the AI concept image, the 3D draft beside its CAD, and the six-view comparison sheet.

### 01 KAIRO-01

<img src="img/01.jpg" alt="KAIRO-01 concept image" width="480">

<img src="assets/gallery/01.en.jpg" alt="KAIRO-01 3D draft (left) and CAD (right)" width="100%">

<img src="cars/01_kairo01/compare_draft_vs_cad.png" alt="KAIRO-01 draft vs CAD" width="100%">

### 02 MANTA-RAY X

<img src="img/02.jpg" alt="MANTA-RAY X concept image" width="480">

<img src="assets/gallery/02.en.jpg" alt="MANTA-RAY X 3D draft (left) and CAD (right)" width="100%">

<img src="cars/02_manta/compare_draft_vs_cad.png" alt="MANTA-RAY X draft vs CAD" width="100%">

### 03 KABUTO

<img src="img/03.jpg" alt="KABUTO concept image" width="480">

<img src="assets/gallery/03.en.jpg" alt="KABUTO 3D draft (left) and CAD (right)" width="100%">

<img src="cars/03_kabuto/compare_draft_vs_cad.png" alt="KABUTO draft vs CAD" width="100%">

### 04 SUZUME

<img src="img/04.jpg" alt="SUZUME concept image" width="480">

<img src="assets/gallery/04.en.jpg" alt="SUZUME 3D draft (left) and CAD (right)" width="100%">

<img src="cars/04_suzume/compare_draft_vs_cad.png" alt="SUZUME draft vs CAD" width="100%">

### 05 ORCA

<img src="img/05.jpg" alt="ORCA concept image" width="480">

<img src="assets/gallery/05.en.jpg" alt="ORCA 3D draft (left) and CAD (right)" width="100%">

<img src="cars/05_orca/compare_draft_vs_cad.png" alt="ORCA draft vs CAD" width="100%">

### 06 RAIJU

<img src="img/06.jpg" alt="RAIJU concept image" width="480">

<img src="assets/gallery/06.en.jpg" alt="RAIJU 3D draft (left) and CAD (right)" width="100%">

<img src="cars/06_raiju/compare_draft_vs_cad.png" alt="RAIJU draft vs CAD" width="100%">

### 07 YAMATO

<img src="img/07.jpg" alt="YAMATO concept image" width="480">

<img src="assets/gallery/07.en.jpg" alt="YAMATO 3D draft (left) and CAD (right)" width="100%">

<img src="cars/07_yamato/compare_draft_vs_cad.png" alt="YAMATO draft vs CAD" width="100%">

### 08 DRAGONFLY

<img src="img/08.jpg" alt="DRAGONFLY concept image" width="480">

<img src="assets/gallery/08.en.jpg" alt="DRAGONFLY 3D draft (left) and CAD (right)" width="100%">

<img src="cars/08_dragonfly/compare_draft_vs_cad.png" alt="DRAGONFLY draft vs CAD" width="100%">

### 09 SHARK JET99

<img src="img/09.jpg" alt="SHARK JET99 concept image" width="480">

<img src="assets/gallery/09.en.jpg" alt="SHARK JET99 3D draft (left) and CAD (right)" width="100%">

<img src="cars/09_shark_jet99/compare_draft_vs_cad.png" alt="SHARK JET99 draft vs CAD" width="100%">

### 10 AEGIS NOMAD

<img src="img/10.jpg" alt="AEGIS NOMAD concept image" width="480">

<img src="assets/gallery/10.en.jpg" alt="AEGIS NOMAD 3D draft (left) and CAD (right)" width="100%">

<img src="cars/10_aegis_nomad/compare_draft_vs_cad.png" alt="AEGIS NOMAD draft vs CAD" width="100%">

## 🧰 File formats

|File|Use|
|---|---|
|`model.sc`|Editable SolidCraft design|
|`model.json`|Parameters and commands that rebuild the design|
|`model.step`|CAD interchange|
|`model.stl`|Mesh for printing and viewers|
|`model.glb`|Coloured parts for the browser|
|`draft.glb`|AI-generated 3D draft the CAD was built from|
|`measurements.json`|Draft bounds, silhouettes and section data used to build the CAD|
|`checks.json`|Recorded solid, watertightness and IoU checks|
|`parts.json`|Part list|

## 🚀 Quick start

Run the garage locally from the repository root:

~~~sh
python -m http.server 8000 --bind 127.0.0.1
~~~

Then open <http://127.0.0.1:8000/index.html>. Use `?car=NN&mode=wipe|side|overlay|cad&view=0-5` to link to a vehicle, a mode and a viewpoint.

## ✅ Verification

Every file is covered by a SHA-256 in the manifest. The check below also reads each `checks.json` and fails on invalid solids, a mismatch in solid counts, a non-watertight STL or an IoU under 85%.

~~~sh
uv run scripts/validate.py
uv run scripts/lint_readme_polish.py --repo .
~~~

The same checks run in CI on every push.

## ⚠️ Known limitations

- Part-to-part interference is not verified. Some neighbouring parts overlap slightly on purpose.
- Bumpers, fenders, pillars and tyre tread are simpler and more angular than the drafts.
- IoU compares silhouettes only. It says nothing about internal geometry or manufacturability.
- The concept images and 3D drafts are AI generated and are unrelated to real cars or brands.

## 🔁 Rebuild

Put SolidCraft CLI 0.56 on PATH and run it inside a vehicle folder. This example rebuilds one vehicle under separate output names so the shipped files stay intact.

~~~sh
cd cars/02_manta
solidcraft-cli run model.json --save rebuilt.sc --out rebuilt.step --out rebuilt.stl
~~~

## 🗂️ Repository layout

~~~text
index.html        3D garage
vendor/           three.js and addons (MIT)
img/              concept thumbnails
cars/NN_name/     one folder per vehicle
cars/manifest.json
scripts/          validate.py, lint_readme_polish.py
assets/readme/    header and demo captures
~~~

## 🤝 Contributing

Issues and pull requests are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).

## 📄 License

Models and the garage are released under the [MIT License](LICENSE). three.js and its addons keep their [upstream MIT notice](vendor/LICENSE).

[日本語版 README](README.ja.md)
