# grill-log

Claude Code プラグイン `grill-log`。本体は `plugins/<名前>/`、marketplace は `.claude-plugin/marketplace.json`。

## コマンド

- テスト: `python -m pytest tests -q`
- lint: `ruff check tests`、`ruff format --check tests`
- 検証: `claude plugin validate plugins/grill-log --strict`
- 開発中の読み込み: `claude --plugin-dir ./plugins/grill-log`

## 構成

- `plugins/grill-log/skills/grill/SKILL.md`: スキル本体。本文は 6,000 文字以内。詳細は `references/` に分ける
- `plugins/grill-log/skills/doctor/SKILL.md`: 点検スキル（スクリプトなし）
- `tests/test_plugin.py`: `plugin-rules.md` の最低限の検査

## 守ること

- スキル・プラグインの規則は、`~/.claude/reference/plugin-rules.md` に従う。
- README の章は、`~/.claude/rules/readme-rules.md` の順に並べる。章を変えたら、`tests/test_plugin.py` の章順の検査も直す。
- バージョンは、`plugin.json` だけに書く（`marketplace.json` には書かない）。更新を届けるときに上げる。
- 取り込んだ文書の出典は、`plugins/grill-log/NOTICE` に書く。

詳細は `docs/development.md`。
