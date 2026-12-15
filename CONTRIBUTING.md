# Contributing / コントリビュート

Thanks for your interest. Issues and pull requests are welcome.
関心をお寄せいただきありがとうございます。Issue と Pull Request を歓迎します。

## Before you open a pull request

1. Run `uv run scripts/validate.py` and keep it green. It checks every file against `cars/manifest.json` and the recorded CAD checks.
2. If you change a model, update its `checks.json`, regenerate the SHA-256 entries in `cars/manifest.json`, and say how you rebuilt it.
3. If you change a README, keep `README.md` and `README.ja.md` parallel and run `uv run scripts/lint_readme_polish.py --repo . --require-demo`.

## 提出前に

1. `uv run scripts/validate.py` を実行し、成功した状態にしてください。`cars/manifest.json` と、記録された検証結果を照合します。
2. モデルを変えたら、その車の `checks.json` と `cars/manifest.json` の SHA-256 を更新し、再構築の手順を書いてください。
3. README を変えたら `README.md` と `README.ja.md` の構成をそろえ、`uv run scripts/lint_readme_polish.py --repo . --require-demo` を実行してください。

Please do not add large generated files, logs that contain local paths, or personal data.
大きな生成物、ローカルのパスを含むログ、個人情報は追加しないでください。
