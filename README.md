# grill-log

質問を重ねて計画を詰め、決まった用語と決定を記録する Claude Code プラグイン。

```
/grill-log:grill 新しい社内ポータルの構成を決めたい
```

用語は `docs/GLOSSARY.md` に、重い決定は ADR（設計判断の記録）に、全体のまとめはファイルに残す。記録しないで詰めることもできる。

![grill の流れ: 準備、質問のラウンド、記録、大きさの確認、終了。大きすぎるときだけ範囲を分ける](docs/images/grill-flow.svg)

## 機能

| 項目 | できること | できないこと |
|---|---|---|
| 質問 | 決定の木をたどり、推奨案つきの質問をラウンドで出す | ユーザーの代わりに決定を下す |
| 記録 | 用語を `docs/GLOSSARY.md` に、重い決定を `docs/adr/` に、まとめを `docs/plans/`（実装しない相談は `docs/plans/archive/`）に書き、台帳 `docs/README.md` を更新する | 用語集に実装の詳細を書く |
| 記録の有無 | 最初に「記録する」「記録しない」を選べる | 記録しないときにファイルを残す |
| 範囲の分割 | 大きすぎる仕事は、範囲を分けて最初の1つから詰めることを提案する | 承認なしに分ける |

元になったスキルは、grilling・grill-me・grill-with-docs・domain-modeling の4つ。これらを1つにまとめた。大きすぎる仕事の判定は、wayfinder の考え方を参考にした。

## 導入方法

前提: Claude Code が動くこと。動作を確かめた OS は Windows 11。ネットワークは、GitHub から導入するときと、`doctor` で最新版を確かめるときに要る。ほかのプラグインは要らない。`grill-me`・`grilling`・`domain-modeling` の単体プラグインを入れている場合は、同じ言葉で起動が重なるので、無効にする。

### 1. marketplace を登録して、導入する

```
/plugin marketplace add asama0101/grill-log
```

```
/plugin install grill-log@grill-log
```

### 2. 導入を確かめる

```
/grill-log:doctor
```

`[情報] プラグインのバージョン` の行が出れば、導入できている。

### オフラインで導入する

1. ネットワークのある環境で取得したリポジトリを、媒体で持ち込む。
2. `/plugin marketplace add <持ち込んだリポジトリのパス>` を実行する。
3. `/plugin install grill-log@grill-log` を実行する。

### 更新

```
/plugin marketplace update grill-log
```

```
/plugin update grill-log@grill-log
```

更新したら、Claude Code を開き直す。

### アンインストール

```
/plugin uninstall grill-log@grill-log
```

プラグイン本体が消える。`/grill-log:grill` が作った文書（用語集と、`docs/` の文書）は、作業フォルダに残る。

## 使い方

作業フォルダで、考えたいことを添えて呼ぶ。

```
/grill-log:grill 注文と請求の境界を決めたい
```

最初に、記録するかを聞かれる。そのあと、質問が番号つきで出る。各質問に推奨案が付く。「はい」で推奨案を受け入れ、違うときは答えを書く。

| 場面 | 起きること（記録するとき） |
|---|---|
| 用語が決まった | `docs/GLOSSARY.md` が、その場で更新される。`docs/GLOSSARY.md` がなく、直下に `GLOSSARY.md` があれば、直下のファイルが更新される |
| 戻しにくい決定が出た | `docs/adr/NNNN-題.md` が作られ、知らされる。作らないほうがよいときは、提案される |
| 仕事が大きすぎる | 範囲を分ける提案が出る。残りは、まとめに未決として書かれる |
| 質問が尽きた | まとめの全文が出る（記録しない場合も出る）。合意のあと、保存先を確認して保存する。実装には進まない |

「計画を詰めたい」「grill me」「用語を整理したい」などの言い回しでも、Claude が自動で起動する。

> **警告:** 「記録する」を選ぶと、表示された作業フォルダにファイルを作る。既存のファイルは、追記・更新だけで、削除はしない（完了したまとめは `docs/plans/archive/` へ移す）。ホームなど、プロジェクトでないフォルダを選ばない。`docs/` を作ると、台帳や SPEC を検査する hook を使っている環境では、そのプロジェクトで検査が働き始める。

## 困ったとき

| 症状 | 対処 |
|---|---|
| 別の設計スキルが先に起動する | `/grill-log:grill` で直接呼ぶ |
| 範囲の分割を提案されたが、続けたい | 「このまま続ける」を選ぶ。同じ状況では再提案されない |
| `GLOSSARY.md` に実装の詳細が入った | 用語の定義だけを残して、詳細は別の文書に移す |

## ライセンス

MIT。[LICENSE](LICENSE) を参照。元のスキル（Matt Pocock の mattpocock/skills）の出典は、[NOTICE](plugins/grill-log/NOTICE) に書いてある。
