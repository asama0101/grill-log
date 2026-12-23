---
name: doctor
description: プラグイン grill-log を点検する。プラグインのバージョンと、最新版の有無を表示する。何も変更しない。
disable-model-invocation: true
---

# doctor: grill-log の点検

プラグイン grill-log のバージョンを点検し、結果を1行1項目で表示します。ファイルも設定も変更しません。

## 表示の形式

- 1行1項目で、`<印> <項目>: <内容>` の形にする。対処があれば、次の行に `  → <手順>` と書く。
- 見出し・結果のまとめ・結びの文は付けない。項目の行と対処の行だけを出す。

| 印 | 意味 |
|---|---|
| `[情報]` | プラグインのバージョンと、最新版の確認結果 |

`[NG]`（必須の依存が足りない）と `[任意]`（任意の依存が足りない）は、このプラグインにはない。外部の依存がないため。

## 手順

### 手順1: プラグインのバージョンを確かめる

目的: 現在のバージョンと、最新版の有無を表示する。

1. `${CLAUDE_PLUGIN_ROOT}/.claude-plugin/plugin.json` を読み、`version` を得る。
2. `~\.claude\plugins\known_marketplaces.json` を読み、このプラグインの marketplace（名前 `grill-log`）が、GitHub として登録されているかを見る。
3. 登録されていなければ、次の1行を出す。ここで終える。

   ```
   [情報] プラグインのバージョン: v<現在>（GitHub のマーケットプレイスに登録していないため、最新かは確認しません）
   ```

4. 登録されていれば、`https://raw.githubusercontent.com/<repo>/HEAD/plugins/grill-log/.claude-plugin/plugin.json` を取得し、`version` を読む。結果に応じて、次の行を出す。`<repo>` は、`known_marketplaces.json` の `repo` の値。

   | 状態 | 出す行 |
   |---|---|
   | 現在と同じ | `[情報] プラグインのバージョン: v<現在>（最新です）` |
   | 最新を取得できない | `[情報] プラグインのバージョン: v<現在>（最新のバージョンを確認できませんでした: <理由>）` と、次の行 `  → ネットワークにつながっているか、github.com への通信を止めていないかを確認する` |
   | 更新がある | `[情報] プラグインのバージョン: v<現在>（GitHub に v<最新> があります）` と、次の3行 `  → /plugin marketplace update grill-log を実行する` `  → /plugin update grill-log@grill-log を実行する` `  → Claude Code を開き直す` |
