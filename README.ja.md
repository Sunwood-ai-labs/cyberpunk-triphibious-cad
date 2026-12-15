<div align="center">

<img src="assets/readme/header.ja.png" alt="Cyberpunk Triphibious CAD: 陸・海・空を行き来する車両10台を、部品ごとのSolidCraft CADに組み直しました" width="100%">

# Cyberpunk Triphibious CAD

陸・海・空を行き来する架空の車両10台を、AIが作った3D下書きから、閉じたソリッドの部品へ組み直しました。ガレージで境界線をドラッグすると、同じ視点で下書きとCADを見比べられます。

[![CI status](https://github.com/Sunwood-ai-labs/cyberpunk-triphibious-cad/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/Sunwood-ai-labs/cyberpunk-triphibious-cad/actions/workflows/ci.yml) [![Latest release](https://img.shields.io/github/v/release/Sunwood-ai-labs/cyberpunk-triphibious-cad)](https://github.com/Sunwood-ai-labs/cyberpunk-triphibious-cad/releases/latest) [![MIT license](https://img.shields.io/github/license/Sunwood-ai-labs/cyberpunk-triphibious-cad)](https://github.com/Sunwood-ai-labs/cyberpunk-triphibious-cad/blob/main/LICENSE)

[![English README](https://img.shields.io/badge/README-English-52d6c8)](README.md) [![日本語 README](https://img.shields.io/badge/README-日本語-52d6c8)](README.ja.md) [![Live 3D garage](https://img.shields.io/badge/Live-3D%20garage-ededed)](https://sunwood-ai-labs.github.io/cyberpunk-triphibious-cad/)

</div>

## ✨ 概要

- 車両10台、閉じたソリッドは合計1,308個です。
- 各車両を SolidCraft(`.sc`)、STEP、STL、部品色つきGLB、再構築用のパラメーターJSONで配布します。
- 各フォルダに、AIが作った下書きGLB、CADの元にした下書きの実測値、検証結果も入れています。
- 3Dガレージでは、境界線のドラッグ、並べて表示、重ね合わせ、CADのみの4通りで下書きとCADを比べられます。

## 🎬 デモ

[3Dガレージ](https://sunwood-ai-labs.github.io/cyberpunk-triphibious-cad/)を開き、左の一覧から車両を選びます。境界線をドラッグすると、下書き(左)とCAD(右)を見比べられます。キーボードは ← → で車両、1〜4 で表示、V で視点を切り替えます。

<img src="assets/readme/demo-desktop.png" alt="デスクトップ幅の3Dガレージ。境界線で分けた下書きとCAD、車両一覧と諸元" width="100%">


## 🚗 車両一覧

寸法はSTEPの外接箱(mm)です。IoU は下書きとCADの投影輪郭の重なりで、100%で完全一致です。

|#|車両|コンセプト|ソリッド|X × Y × Z (mm)|IoU % 上 / 側 / 前|ファイル|
|---|---|---|---:|---|---|---|
|01|KAIRO-01|Neo-Tokyo VTOL Amphibious Cyber Coupe|88|98.0 × 58.7 × 189.5|96.5 / 95.5 / 92.8|[SC](cars/01_kairo01/model.sc) · [JSON](cars/01_kairo01/model.json) · [STEP](cars/01_kairo01/model.step) · [STL](cars/01_kairo01/model.stl) · [GLB](cars/01_kairo01/model.glb) · [比較](cars/01_kairo01/compare_draft_vs_cad.png)|
|02|MANTA-RAY X|Submersible Hydro-Wing Stealth Interceptor|138|199.0 × 70.0 × 177.1|94.1 / 92.8 / 92.2|[SC](cars/02_manta/model.sc) · [JSON](cars/02_manta/model.json) · [STEP](cars/02_manta/model.step) · [STL](cars/02_manta/model.stl) · [GLB](cars/02_manta/model.glb) · [比較](cars/02_manta/compare_draft_vs_cad.png)|
|03|KABUTO|Armored Triphibious 6x6 Dropship Truck|250|149.0 × 100.6 × 189.5|90.5 / 91.3 / 88.9|[SC](cars/03_kabuto/model.sc) · [JSON](cars/03_kabuto/model.json) · [STEP](cars/03_kabuto/model.step) · [STL](cars/03_kabuto/model.stl) · [GLB](cars/03_kabuto/model.glb) · [比較](cars/03_kabuto/compare_draft_vs_cad.png)|
|04|SUZUME|Shibuya Micro Triphibious Kei-Car|127|128.0 × 129.0 × 190.0|95.1 / 95.6 / 93.3|[SC](cars/04_suzume/model.sc) · [JSON](cars/04_suzume/model.json) · [STEP](cars/04_suzume/model.step) · [STL](cars/04_suzume/model.stl) · [GLB](cars/04_suzume/model.glb) · [比較](cars/04_suzume/compare_draft_vs_cad.png)|
|05|ORCA|Deep-Sea & Stratosphere Recon SUV|121|103.0 × 85.0 × 198.0|94.6 / 92.0 / 89.9|[SC](cars/05_orca/model.sc) · [JSON](cars/05_orca/model.json) · [STEP](cars/05_orca/model.step) · [STL](cars/05_orca/model.stl) · [GLB](cars/05_orca/model.glb) · [比較](cars/05_orca/compare_draft_vs_cad.png)|
|06|RAIJU|Enclosed Triphibious Cyber Tilt-Rotor Trike|111|150.0 × 96.5 × 200.0|88.1 / 90.7 / 89.3|[SC](cars/06_raiju/model.sc) · [JSON](cars/06_raiju/model.json) · [STEP](cars/06_raiju/model.step) · [STL](cars/06_raiju/model.stl) · [GLB](cars/06_raiju/model.glb) · [比較](cars/06_raiju/compare_draft_vs_cad.png)|
|07|YAMATO|Neo-Osaka Amphibious Hover-Crawler Van|137|130.8 × 102.5 × 198.0|95.1 / 95.3 / 85.7|[SC](cars/07_yamato/model.sc) · [JSON](cars/07_yamato/model.json) · [STEP](cars/07_yamato/model.step) · [STL](cars/07_yamato/model.stl) · [GLB](cars/07_yamato/model.glb) · [比較](cars/07_yamato/compare_draft_vs_cad.png)|
|08|DRAGONFLY|Tandem-Wing Amphibious Cyber Buggy|111|126.0 × 87.9 × 198.0|91.3 / 94.6 / 87.9|[SC](cars/08_dragonfly/model.sc) · [JSON](cars/08_dragonfly/model.json) · [STEP](cars/08_dragonfly/model.step) · [STL](cars/08_dragonfly/model.stl) · [GLB](cars/08_dragonfly/model.glb) · [比較](cars/08_dragonfly/compare_draft_vs_cad.png)|
|09|SHARK JET99|Triphibious Hydroplane & Sky-Racer Wedge|104|152.6 × 63.0 × 197.9|95.8 / 94.5 / 89.5|[SC](cars/09_shark_jet99/model.sc) · [JSON](cars/09_shark_jet99/model.json) · [STEP](cars/09_shark_jet99/model.step) · [STL](cars/09_shark_jet99/model.stl) · [GLB](cars/09_shark_jet99/model.glb) · [比較](cars/09_shark_jet99/compare_draft_vs_cad.png)|
|10|AEGIS NOMAD|All-Weather Arctic/Ocean/Air Command Rig|121|123.4 × 105.2 × 198.0|90.4 / 91.8 / 88.6|[SC](cars/10_aegis_nomad/model.sc) · [JSON](cars/10_aegis_nomad/model.json) · [STEP](cars/10_aegis_nomad/model.step) · [STL](cars/10_aegis_nomad/model.stl) · [GLB](cars/10_aegis_nomad/model.glb) · [比較](cars/10_aegis_nomad/compare_draft_vs_cad.png)|

[全ファイルのSHA-256つきマニフェスト](cars/manifest.json)

## 🖼️ ギャラリー

各車両のAIコンセプト画像、3D下書きとCADの並置、6面の比較シートです。

### 01 KAIRO-01

<img src="img/01.jpg" alt="KAIRO-01 コンセプト画像" width="480">

<img src="assets/gallery/01.jpg" alt="KAIRO-01 3D下書き(左)とCAD(右)" width="100%">

<img src="cars/01_kairo01/compare_draft_vs_cad.png" alt="KAIRO-01 下書きとCADの比較" width="100%">

### 02 MANTA-RAY X

<img src="img/02.jpg" alt="MANTA-RAY X コンセプト画像" width="480">

<img src="assets/gallery/02.jpg" alt="MANTA-RAY X 3D下書き(左)とCAD(右)" width="100%">

<img src="cars/02_manta/compare_draft_vs_cad.png" alt="MANTA-RAY X 下書きとCADの比較" width="100%">

### 03 KABUTO

<img src="img/03.jpg" alt="KABUTO コンセプト画像" width="480">

<img src="assets/gallery/03.jpg" alt="KABUTO 3D下書き(左)とCAD(右)" width="100%">

<img src="cars/03_kabuto/compare_draft_vs_cad.png" alt="KABUTO 下書きとCADの比較" width="100%">

### 04 SUZUME

<img src="img/04.jpg" alt="SUZUME コンセプト画像" width="480">

<img src="assets/gallery/04.jpg" alt="SUZUME 3D下書き(左)とCAD(右)" width="100%">

<img src="cars/04_suzume/compare_draft_vs_cad.png" alt="SUZUME 下書きとCADの比較" width="100%">

### 05 ORCA

<img src="img/05.jpg" alt="ORCA コンセプト画像" width="480">

<img src="assets/gallery/05.jpg" alt="ORCA 3D下書き(左)とCAD(右)" width="100%">

<img src="cars/05_orca/compare_draft_vs_cad.png" alt="ORCA 下書きとCADの比較" width="100%">

### 06 RAIJU

<img src="img/06.jpg" alt="RAIJU コンセプト画像" width="480">

<img src="assets/gallery/06.jpg" alt="RAIJU 3D下書き(左)とCAD(右)" width="100%">

<img src="cars/06_raiju/compare_draft_vs_cad.png" alt="RAIJU 下書きとCADの比較" width="100%">

### 07 YAMATO

<img src="img/07.jpg" alt="YAMATO コンセプト画像" width="480">

<img src="assets/gallery/07.jpg" alt="YAMATO 3D下書き(左)とCAD(右)" width="100%">

<img src="cars/07_yamato/compare_draft_vs_cad.png" alt="YAMATO 下書きとCADの比較" width="100%">

### 08 DRAGONFLY

<img src="img/08.jpg" alt="DRAGONFLY コンセプト画像" width="480">

<img src="assets/gallery/08.jpg" alt="DRAGONFLY 3D下書き(左)とCAD(右)" width="100%">

<img src="cars/08_dragonfly/compare_draft_vs_cad.png" alt="DRAGONFLY 下書きとCADの比較" width="100%">

### 09 SHARK JET99

<img src="img/09.jpg" alt="SHARK JET99 コンセプト画像" width="480">

<img src="assets/gallery/09.jpg" alt="SHARK JET99 3D下書き(左)とCAD(右)" width="100%">

<img src="cars/09_shark_jet99/compare_draft_vs_cad.png" alt="SHARK JET99 下書きとCADの比較" width="100%">

### 10 AEGIS NOMAD

<img src="img/10.jpg" alt="AEGIS NOMAD コンセプト画像" width="480">

<img src="assets/gallery/10.jpg" alt="AEGIS NOMAD 3D下書き(左)とCAD(右)" width="100%">

<img src="cars/10_aegis_nomad/compare_draft_vs_cad.png" alt="AEGIS NOMAD 下書きとCADの比較" width="100%">

## 🧰 ファイル形式

|ファイル|用途|
|---|---|
|`model.sc`|SolidCraft で編集できる設計データ|
|`model.json`|設計を再構築するパラメーターとコマンド|
|`model.step`|ほかのCADへ渡す形式|
|`model.stl`|印刷やビューアー向けのメッシュ|
|`model.glb`|ブラウザ向けの部品色つきモデル|
|`draft.glb`|CADの元にしたAI生成の3D下書き|
|`measurements.json`|CADの元にした下書きの外接箱・輪郭・断面データ|
|`checks.json`|閉じたソリッド、STLの水密性、IoU の検証結果|
|`parts.json`|部品一覧|

## 🚀 使い方

リポジトリ直下でガレージをローカルで起動します。

~~~sh
python -m http.server 8000 --bind 127.0.0.1
~~~

ブラウザで <http://127.0.0.1:8000/index.html> を開きます。`?car=NN&mode=wipe|side|overlay|cad&view=0-5` で、車両・表示・視点を指定したリンクにできます。

## ✅ 検証

全ファイルをマニフェストの SHA-256 で照合します。次の確認は各 `checks.json` も読み、無効ソリッド、ソリッド数の不一致、水密でないSTL、IoU 85% 未満のどれかがあると失敗します。

~~~sh
uv run scripts/validate.py
uv run scripts/lint_readme_polish.py --repo .
~~~

同じ確認をCIで push のたびに実行します。

## ⚠️ 既知の制限

- 部品どうしの干渉は検証していません。隣り合う部品に、わずかな重なりを持たせたものがあります。
- バンパー、フェンダー、ピラー、タイヤの溝は、下書きより角張って簡略化しています。
- IoU は投影した輪郭の重なりだけを比べます。内部構造や製造適性は評価していません。
- コンセプト画像と3D下書きはAIで生成したもので、実在の車やブランドとは関係ありません。

## 🔁 再構築

SolidCraft CLI 0.56 系を PATH に追加し、車両のフォルダ内で実行します。配布ファイルを残すため、出力は別名にします。次の例は1台を再構築します。

~~~sh
cd cars/02_manta
solidcraft-cli run model.json --save rebuilt.sc --out rebuilt.step --out rebuilt.stl
~~~

## 🗂️ リポジトリ構成

~~~text
index.html        3Dガレージ
vendor/           three.js と追加モジュール(MIT)
img/              コンセプトのサムネイル
cars/NN_name/     車両ごとのフォルダ
cars/manifest.json
scripts/          validate.py, lint_readme_polish.py
assets/readme/    ヘッダーとデモの画像
~~~

## 🤝 コントリビュート

Issue と Pull Request を歓迎します。[CONTRIBUTING.md](CONTRIBUTING.md) を参照してください。

## 📄 ライセンス

モデルとガレージは [MIT ライセンス](LICENSE) で配布します。three.js と追加モジュールは [上流のMIT表記](vendor/LICENSE) を維持しています。

[English README](README.md)
