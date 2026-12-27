状態: 進行中

# grill の全体レビューの指摘を直す Implementation Plan

**Goal:** 全体レビューで残った中程度2件と軽微な指摘を直す。

**Architecture:** 今の構成は変えず、該当する文だけを差し替える。書式の決まりは `references/` の1か所に置いたままにする。

**Spec:** なし。直す内容は「直すこと」の表で定める。前の計画は `docs/plans/archive/grill の矛盾の解消と短縮.md`。

## Global Constraints

- SKILL.md の本文（frontmatter を除く）は 6,000 文字以内（必達）。短いほどよい。
- 下の表にない動作は変えない。
- スクリプトと Hook は足さない。
- ブランチは `fix/grill-skill-consistency` を続けて使う（未公開の同じ変更への修正のため）。

グラフ: 不要（固定の最終タスクを除くと、実装は Task 1 だけのため）

## 直すこと

| # | 重さ | 今の問題 | 直したあと |
|---|---|---|---|
| 1 | 中 | 再開した相談で「別の場所」「保存しない」を選ぶと、元のまとめが `進行中` のまま残る | 再開した相談は、保存先を聞かずに元のファイルを更新する。中断も同じ |
| 2 | 中 | 版が 0.1.2。`feat` を含むので、規則では MINOR を上げる | 0.2.0 にする |
| 3 | 低 | 文脈が複数のとき、ADR を置くフォルダがあいまい | 例を添える |
| 4 | 低 | 決定の書き直し・取り下げのとき、台帳の行の扱いがない | 書き直しは行を合わせ、取り下げは「（取り下げ）」と書き足す |
| 5 | 低 | archive へ移すとき、同じ名前のファイルを上書きする余地がある | 別の名前を聞く |
| 6 | 低 | `完了` のまとめを `docs/plans/` の直下に指定できる。検査する hook があると commit が拒否される | archive を勧める |
| 7 | 低 | SKILL.md の「確認せずに ADR を作る」に、例外があると書かれていない | 例外の場所を示す |
| 8 | 低 | 読みにくい、または範囲のあいまいな表現が5か所 | 言い回しを直す |

直さないもの: 手順3の台帳の行の括弧（動作に影響がなく、archive を除く条件として必要）。`WinError 6` でテストがときどき落ちる問題（今回の変更と関係がない）。

### Task 1: 指摘1〜8の文面を差し替える

**Files:**
- Modify: `plugins/grill-log/skills/grill/SKILL.md`
- Modify: `plugins/grill-log/skills/grill/references/summary-format.md`、`adr-format.md`
- Modify: `plugins/grill-log/.claude-plugin/plugin.json`、`README.md`

**Interfaces:**
- Consumes: なし
- Produces: なし（節名と手順の番号は変えない）

- [ ] **Step 1: 次の15か所を差し替える**

「旧」は、どれもファイルに1回だけ出る。`…/grill/` は `plugins/grill-log/skills/grill/`。

**指摘1 — `…/grill/references/summary-format.md`**

~~~~text
旧: - 続きから始めた回は、同じファイルを更新する。
新: - 続きから始めた回は、保存先を聞かず、元のファイルを更新する。
~~~~

**指摘1 — `…/grill/SKILL.md`**

~~~~text
旧: 途中のまとめの保存先を、手順5の4の選択肢で聞く。ADR の状態は変えない。
新: 途中のまとめを、手順5の4と同じ方法で保存する。ADR の状態は変えない。
~~~~

**指摘1 — `…/grill/SKILL.md`**

~~~~text
旧: 続けて、保存先を AskUserQuestion で「既定の保存先（推奨。パスを書く）」「別の場所を指定する」「保存しない」から選んでもらい、合意したまとめを、内容を変えずに書く。
新: 続けて、合意したまとめを、内容を変えずに保存する。新しい相談なら、先に保存先を AskUserQuestion で「既定の保存先（推奨。パスを書く）」「別の場所を指定する」「保存しない」から選んでもらう。続きから始めた回は、聞かずに元のファイルを更新する。
~~~~

**指摘2 — `plugins/grill-log/.claude-plugin/plugin.json`**

~~~~text
旧: "version": "0.1.2"
新: "version": "0.2.0"
~~~~

**指摘3 — `…/grill/references/adr-format.md`**

~~~~text
旧: その文脈のフォルダの `docs/adr/` に置く。
新: その文脈のフォルダの `docs/adr/` に置く（用語集が `src/ordering/docs/GLOSSARY.md` なら、`src/ordering/docs/adr/`）。
~~~~

**指摘4 — `…/grill/references/adr-format.md`**

~~~~text
旧: | 同じファイルを書き直す |
新: | 同じファイルを書き直し、台帳の行も合わせる |
~~~~

**指摘4 — `…/grill/references/adr-format.md`**

~~~~text
旧: 取り下げたことと理由を本文に書く。合意しても `採用` にしない |
新: 取り下げたことと理由を本文に書く。台帳の行に「（取り下げ）」と書き足す。合意しても `採用` にしない |
~~~~

**指摘5 — `…/grill/references/summary-format.md`**

~~~~text
旧: - それ以外で同じ名前のファイルがあれば、ユーザーに別の名前を聞く。
新: - 新しく作る場所や移し先に、同じ名前のファイルがあれば、ユーザーに別の名前を聞く。
~~~~

**指摘6 — `…/grill/references/summary-format.md`**

~~~~text
旧: - ユーザーが別の場所を指定したら、状態は表のとおりにする。
新: - ユーザーが別の場所を指定したら、状態は表のとおりにする。ただし、`完了` のまとめは `docs/plans/` の直下に置かず、archive を勧める。
~~~~

**指摘7 — `…/grill/SKILL.md`**

~~~~text
旧: は、確認せずに ADR を作る。3つが
新: は、確認せずに ADR を作る（例外は adr-format の「作る条件」）。3つが
~~~~

**指摘8 — `…/grill/SKILL.md`**

~~~~text
旧: 1. 次の2つ以上に当てはまれば
新: 1. 次の3つのうち2つ以上に当てはまれば
~~~~

**指摘8 — `…/grill/SKILL.md`**

~~~~text
旧: 用語の定義と ADR を読み直し、決まったことや、互いと矛盾しないかも点検する
新: 用語の定義と、この相談の ADR（前回までの分も含む）を読み直し、決まったことも合わせて、互いに矛盾しないかを点検する
~~~~

**指摘8 — `…/grill/references/summary-format.md`**

~~~~text
旧: grill の手順5で、まとめを表示する直前、保存先を聞く直前、中断で保存する直前に読む。
新: grill の手順5でまとめを見せる直前、保存先を聞く直前、保存する直前と、手順2で中断するときに読む。
~~~~

**指摘8 — `README.md`**

~~~~text
旧: が作った `docs/` の文書は、作業フォルダに残る。
新: が作った文書（用語集と、`docs/` の文書）は、作業フォルダに残る。
~~~~

**指摘8 — `README.md`**

~~~~text
旧: `docs/` になく直下に `GLOSSARY.md` があれば、直下のファイルが更新される
新: `docs/GLOSSARY.md` がなく、直下に `GLOSSARY.md` があれば、直下のファイルが更新される
~~~~

- [ ] **Step 2: テストと文字数を確かめる**

Run: `python -m pytest tests -q --capture=sys < /dev/null`
Expected: 17件 PASS。SKILL.md の本文は 3,961 文字（計画の時点で、複製に当てて確認済み）。

- [ ] **Step 3: commit する**

件名: `fix: 再開した相談の保存先など、レビューの指摘を直す`

- [ ] **Step 4: 別のサブエージェントが確かめる**

実装役とは別の1体が、差分と、下の場面の動作を確かめる。場面を答えさせるときは、期待する動作を渡さない。

| 場面 | 期待する動作 |
|---|---|
| 再開した相談を、これから実装するものとして合意した | 保存先を聞かず、元のファイルを `進行中` で更新する |
| 再開した相談を、もう一度中断した | 保存先を聞かず、元のファイルを更新する。ADR の状態は変えない |
| 再開した相談を実装しないものとして終える。archive に同じ名前のファイルがある | 上書きせず、別の名前を聞く |
| 新しい相談を中断した | 保存先を3つの選択肢で聞く |
| 今回作った ADR の決定を取り下げた | `提案` のまま理由を書き、台帳の行に「（取り下げ）」と書き足す |

Expected: 5場面とも期待どおりで、新しい矛盾がない。不合格なら Step 1 に戻す（2回まで）。

### Task 2: 計画を完了にする

**Files:**
- Modify: `docs/README.md`
- Move: この計画 → `docs/plans/archive/`

**Interfaces:**
- Consumes: Task 1 の合格
- Produces: なし

- [ ] **Step 1: 固定の完了条件を満たす**

1. SPEC: `docs/spec/` がないので、更新は不要。
2. ADR: 不要。残す理由のある設計の決定はない。
3. 状態を `完了` にして `docs/plans/archive/` へ移し、台帳の行を消す。

- [ ] **Step 2: 確かめて commit する**

Run: `python -m pytest tests -q --capture=sys < /dev/null`、`python -m ruff check tests`、`python -m ruff format --check tests`、`claude plugin validate plugins/grill-log --strict`
Expected: すべて成功

件名: `docs: レビューの指摘を直す計画を完了にする`

push と PR の作成は、完了の報告でまとめて聞く。`/grill-log:grill` と実際に対話する確認（E3）は、ユーザーに頼む。
