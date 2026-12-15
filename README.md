# Cyberpunk Triphibious CAD

陸・海・空を行き来する架空の車両10台を、3D下書きからSolidCraftで再構成しました。全1,308ソリッド。形状を編集するには SC、ほかのCADに渡すには STEP、ブラウザで見るには GLB を選んでください。

Ten fictional land, sea and air vehicles rebuilt in SolidCraft from 3D concepts. The collection contains 1,308 solids. Choose SC for editing, STEP for CAD interchange, STL for meshes or GLB for viewing.

![全10台の下書きとCADを比較 / Draft and CAD views of all ten vehicles](compare_all_10_cad.png)

## 3Dガレージ / Garage

リポジトリ直下で次のコマンドを実行し、ブラウザで [ガレージ](http://127.0.0.1:8000/index.html) を開きます。車番で切り替え、ドラッグで回転、ピンチやホイールで拡大できます。部品色、ワイヤー、断面、6方向のカメラを試せます。

Run this command from the repository root and open the garage link above. Select a vehicle, drag to orbit and scroll or pinch to zoom. Explore individual parts, wireframes, X sections and six camera presets.

~~~sh
python -m http.server 8000 --bind 127.0.0.1
~~~

公開版には下書きGLBを含めていません。各車のフォルダに対応する draft.glb を追加し、起動時に ?draft を付けると並列表示と重ね合わせが使えます。

The public bundle opens in CAD mode. To compare with an optional draft, place the matching draft.glb beside model.glb and open index.html?draft. The screenshot below shows the comparison setup.

![MANTA-RAY X garage](garage_all_10_viewer.png)

## 車両一覧 / Models

寸法はSTEPの外接箱の幅・高さ・奥行きです。IoUは下書きとCADの投影輪郭の重なりを示し、100%で完全一致です。内部構造や製造適性の評価は含みません。

Dimensions are STEP bounding-box extents in millimetres. IoU is silhouette intersection over union, ordered by top, side and front views. It does not assess internal geometry or manufacturability.

|車種 / Vehicle|有効ソリッド / Valid solids|X × Y × Z (mm)|IoU 上・側・前 / Top, side, front|ファイル / Files|
|---|---:|---|---|---|
|01 KAIRO-01|88|98.0 × 58.7 × 189.5|96.5% / 95.5% / 92.8%|[sc](cars/01_kairo01/model.sc) · [json](cars/01_kairo01/model.json) · [step](cars/01_kairo01/model.step) · [stl](cars/01_kairo01/model.stl) · [glb](cars/01_kairo01/model.glb) · [PNG](cars/01_kairo01/compare_draft_vs_cad.png)|
|02 MANTA-RAY X|138|199.0 × 70.0 × 177.1|94.1% / 92.8% / 92.2%|[sc](cars/02_manta/model.sc) · [json](cars/02_manta/model.json) · [step](cars/02_manta/model.step) · [stl](cars/02_manta/model.stl) · [glb](cars/02_manta/model.glb) · [PNG](cars/02_manta/compare_draft_vs_cad.png)|
|03 KABUTO|250|149.0 × 100.6 × 189.5|90.5% / 91.3% / 88.9%|[sc](cars/03_kabuto/model.sc) · [json](cars/03_kabuto/model.json) · [step](cars/03_kabuto/model.step) · [stl](cars/03_kabuto/model.stl) · [glb](cars/03_kabuto/model.glb) · [PNG](cars/03_kabuto/compare_draft_vs_cad.png)|
|04 SUZUME|127|128.0 × 129.0 × 190.0|95.1% / 95.6% / 93.3%|[sc](cars/04_suzume/model.sc) · [json](cars/04_suzume/model.json) · [step](cars/04_suzume/model.step) · [stl](cars/04_suzume/model.stl) · [glb](cars/04_suzume/model.glb) · [PNG](cars/04_suzume/compare_draft_vs_cad.png)|
|05 ORCA|121|103.0 × 85.0 × 198.0|94.6% / 92.0% / 89.9%|[sc](cars/05_orca/model.sc) · [json](cars/05_orca/model.json) · [step](cars/05_orca/model.step) · [stl](cars/05_orca/model.stl) · [glb](cars/05_orca/model.glb) · [PNG](cars/05_orca/compare_draft_vs_cad.png)|
|06 RAIJU|111|150.0 × 96.5 × 200.0|88.1% / 90.7% / 89.3%|[sc](cars/06_raiju/model.sc) · [json](cars/06_raiju/model.json) · [step](cars/06_raiju/model.step) · [stl](cars/06_raiju/model.stl) · [glb](cars/06_raiju/model.glb) · [PNG](cars/06_raiju/compare_draft_vs_cad.png)|
|07 YAMATO|137|130.8 × 102.5 × 198.0|95.1% / 95.3% / 85.7%|[sc](cars/07_yamato/model.sc) · [json](cars/07_yamato/model.json) · [step](cars/07_yamato/model.step) · [stl](cars/07_yamato/model.stl) · [glb](cars/07_yamato/model.glb) · [PNG](cars/07_yamato/compare_draft_vs_cad.png)|
|08 DRAGONFLY|111|126.0 × 87.9 × 198.0|91.3% / 94.6% / 87.9%|[sc](cars/08_dragonfly/model.sc) · [json](cars/08_dragonfly/model.json) · [step](cars/08_dragonfly/model.step) · [stl](cars/08_dragonfly/model.stl) · [glb](cars/08_dragonfly/model.glb) · [PNG](cars/08_dragonfly/compare_draft_vs_cad.png)|
|09 SHARK JET99|104|152.6 × 63.0 × 197.9|95.8% / 94.5% / 89.5%|[sc](cars/09_shark_jet99/model.sc) · [json](cars/09_shark_jet99/model.json) · [step](cars/09_shark_jet99/model.step) · [stl](cars/09_shark_jet99/model.stl) · [glb](cars/09_shark_jet99/model.glb) · [PNG](cars/09_shark_jet99/compare_draft_vs_cad.png)|
|10 AEGIS NOMAD|121|123.4 × 105.2 × 198.0|90.4% / 91.8% / 88.6%|[sc](cars/10_aegis_nomad/model.sc) · [json](cars/10_aegis_nomad/model.json) · [step](cars/10_aegis_nomad/model.step) · [stl](cars/10_aegis_nomad/model.stl) · [glb](cars/10_aegis_nomad/model.glb) · [PNG](cars/10_aegis_nomad/compare_draft_vs_cad.png)|

[全ファイルのSHA-256 / Model manifest](cars/manifest.json) · 各車の checks.json に検証結果、measurements.json に下書きの計測値、parts.json に部品情報を収録。Each folder includes validation results, draft measurements and a parts list.

## 再構築 / Rebuild

SolidCraft CLI 0.56.0 を PATH に追加し、対象車のディレクトリで実行します。下記は02の例です。配布ファイルを残すため、再出力には別名を使います。

Put SolidCraft CLI 0.56.0 on PATH. Run the command inside any vehicle directory. This example rebuilds MANTA with separate output names. The coloured GLB is supplied separately.

~~~sh
cd cars/02_manta
solidcraft-cli run model.json --save rebuilt.sc --out rebuilt.step --out rebuilt.stl --chord 0.04
~~~

## ライセンス / License

モデルとビューアは [MIT](LICENSE) で配布します。Models and viewer are MIT licensed. Three.js and its addons retain their [upstream MIT notice](vendor/LICENSE).
