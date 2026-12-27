# 開発メモ

開発者向けの内容。利用者向けの説明は、リポジトリ直下の README に書く。

## 構成

```text
grill-log/
├─ .claude-plugin/marketplace.json
├─ plugins/grill-log/
│  ├─ .claude-plugin/plugin.json
│  ├─ NOTICE
│  └─ skills/
│     ├─ grill/SKILL.md           本体（手順1〜5）
│     ├─ grill/references/        ADR・用語集・まとめ・台帳の書式
│     └─ doctor/SKILL.md          点検（スクリプトなし）
├─ tests/test_plugin.py
└─ docs/images/grill-flow.svg
```

## 設計の判断

| 判断 | 理由 |
|---|---|
| 4つのスキルを1つの `grill` にまとめた | grill 系はこのプラグインだけを入れれば足りるようにする |
| 記録するかを最初に聞く | コード以外の相談で、ファイルを増やさない |
| 外部のプラグインを参照しない | このプラグインだけを入れた環境で動くようにする。大きすぎる仕事は、範囲を分けて扱う |
| 条件を満たす ADR は、確認せずに作る | 確認の手間を減らす。作らないほうがよい事情があるときだけ提案する |
| 台帳がなければ作る | 台帳のない `docs/adr/` があると、利用者の hook が commit を拒否することがある |
| 詳細を `references/` に分ける | 会話の圧縮で再添付されるのは、スキルごとに先頭の約5,000トークンだけ（`plugin-rules.md` B6） |
| ADR の書式を、元から変えた | 先頭に `状態:` の行を置く。`docs-rules.md` の規則に合わせたため |
| 用語集を `docs/` に置く | 記録する文書を1か所に集める。直下に既にあれば、2つに分かれないよう、そちらを使い続ける |
| スクリプトと Hook を持たない | 依存なしで動くようにする。決まりは書式ファイルの1か所に寄せて、食い違いを防ぐ |

## 検査

- `python -m pytest tests -q`: `plugin-rules.md` の E1・E2 の検査。
- `claude plugin validate plugins/grill-log --strict`: 公式の検証。
- 目的の確認（E3）は、テストにできない。新しい作業フォルダで `/grill-log:grill` を呼び、記録の有無を聞かれること、質問が出ること、用語が決まったときに `docs/GLOSSARY.md` が作られることを目視する。
