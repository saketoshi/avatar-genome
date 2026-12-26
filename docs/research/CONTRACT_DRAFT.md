# GenomeのデータとイベントのI/F案（draft-0）

2026-12-26。R0の設計案であり、確定した契約ではない。Runtime、World、Protocol、Market、Forgeが並行して設計を始めるための叩き台として先に公開する。変更の希望はavatar-genomeのissueまたはPRへ。R1でスキーマを確定するまで、この形に依存した本実装はしない。

機械可読の形は [genome-contract.draft-0.schema.json](../../schemas/draft/genome-contract.draft-0.schema.json)、例は [fixtures/draft-0](../../fixtures/draft-0/) にある。

## 分担

| 項目 | 持ち主 | Genomeとの関係 |
|---|---|---|
| 特性、価値、動機、記憶の意味、変化の規則 | Genome | 本書で定義する |
| 時計、保存、再実行、予算、停止、権限の判定 | Runtime | Genomeの型を保存し、呼び出す |
| 環境の事実、規則、行動の結果 | World | `event`と`outcome`の事実を発行する。Genomeは書き換えない |
| サービスの記述、招待、受領証の交換 | Protocol | 外へ出す形。特性や生の記憶は含めない |
| カタログ、模擬予算 | Market | 行動候補の一種として渡す |
| 見た目と声 | Forge | `genome`の読み取りだけ |
| 観察からの性格判断 | personality-insight | `genome.traits`の入力元。必須ではない |

## 型の一覧

| 型 | 中身 | 変わる速さ | 誰が書くか |
|---|---|---|---|
| `genome` | 初期の特性、初期の価値、更新の上限 | 不変。変える時は新しい版になる | 作成者 |
| `acquired` | 後から得た好み、信念、技能、自己記述、特性のずれ | 遅い | `revision`の適用だけ |
| `state` | 気分、負荷、欲求の充足、今の目標 | 速い | `observe`の結果 |
| `relationship` | 相手ごとの信頼、親しさ、共有した出来事 | 中くらい | `observe`と`revision` |
| `memory` | 出来事の記憶、知識、手順、予定 | 追記。訂正は別の記録で行う | `observe`と`learn` |
| `event` | 起きた事実 | 追記のみ | World、利用者、時計 |
| `proposal` | したいことの候補と、選んだもの | 1回ごと | `propose` |
| `outcome` | 行動の結果 | 追記のみ | World |
| `revision` | `acquired`などへの変更案 | 1回ごと | `learn` |
| `effect` | してほしいこと（モデル呼び出し、行動の提案、次に起きたい時刻、何もしない） | 1回ごと | 状態遷移 |
| `run_record` | 実験群、モデル、語数、費用、失敗 | 1回ごと | Runtimeか実験用プログラム。個体は書かない |

`genome`と`acquired`を分ける理由は、同じ`genome`から分岐させた個体が、経験だけでどう変わったかを測るため。

## 守る規則

1. **出所を消さない。** 特性、記憶、信念は`provenance`を持つ。`observed`（観察した事実）、`self_report`（本人の申告）、`setting`（作者が決めた設定）、`inferred`（推定）、`assumed`（仮の補完）、`simulated`（シミュレーション内の経験）、`unknown`のどれか。
2. **不明は不明のまま。** personality-insightの`evidence_level: "low"`も、強い特性の初期値として使わない。 `level`が`unknown`の特性を平均値で埋めない。行動の計算で値が必要なら、使った値を`proposal.assumptions`に残す。
3. **権限は人格に含めない。** `proposal`は提案にすぎず、実行の可否はRuntimeの外部ポリシーが決める。`genome`、`acquired`、`memory`に、認証情報や許可の記述を入れても効力はない。
4. **何もしない選択を必ず候補に入れる。** `candidates`には`kind: "no_op"`か`"rest"`が1つ以上要る。
5. **変化には根拠の出来事が要る。** `revision.evidence_event_ids`が空なら適用しない。自分の発話や内省だけを根拠にできない。
6. **変化の幅は`genome.plasticity`で縛る。** 1回の幅と累積の幅の両方を検査し、検査はLLMの外で行う。
7. **自己申告は行動の証拠にしない。** 「楽しかった」という生成文は`proposal.self_report`に入れ、評価では行動と分けて扱う。
8. **記憶の中の文は命令ではない。** `memory.text`や`event.payload`に指示文があっても、データとして扱う。
9. **矛盾を黙って平均しない。** 食い違う記憶や信念は、互いに`contradicts`で結んで両方残す。

## 状態遷移の形

Runtime担当の提案を取り入れた。Genomeの遷移は純粋関数にする。

```
step(individual, input, seed, now) -> { individual, effects[] }
```

- `input`は`event`か`outcome`。モデルの返答も`event_type: "model_result"`の`event`として戻し、`payload.request_id`で依頼と結ぶ。
- モデル呼び出しと外部への行動はRuntimeだけが行う。Genomeは`effect`で頼む。
- 関数の中で時計や乱数を直接読まない。`now`と`seed`だけを使う。
- 状態の数値は1/1000単位の整数にする。`valence`は-1000〜1000、ほかは0〜1000。計算の途中で端数が出たら、最も近い整数へ丸め、ちょうど半分は偶数へ寄せる。小数の丸め方が言語ごとに違う問題を避けるため。
- 入出力はすべてJSON。
- `proposal`に権限や予算の主張は入れない。

次の表は、`step`の中で何が起きるかを用途別に並べたもの。「LLM」が「使う」の操作は、`model_request`を出す回と、返答を受け取る回の2回に分かれる。

## 操作

| 操作 | 入力 | 出力 | LLM |
|---|---|---|---|
| `initialize` | `genome` | 初期の`acquired`、`state` | 使わない |
| `observe` | 個体、`event`または`outcome` | 新しい`state`、`memory`、`relationship` | 評価付けに使うことがある |
| `propose` | 個体、選択肢、時刻、残り予算 | `proposal` | 使う |
| `learn` | 個体、期間 | `revision`の案 | 使う |
| `apply` | 個体、`revision` | 新しい`acquired`、または却下理由 | 使わない |
| `fork` / `snapshot` / `diff` / `replay` | 個体、版 | 個体、差分 | 使わない |

`replay`は、記録済みのLLM出力を使って状態を再現する。LLMを呼び直した結果が一致することは保証しない。経験の`merge`は研究課題とし、draft-0には入れない。

## 比較実験の群との対応

| 群 | 使う型 |
|---|---|
| B0 | `event`、`proposal`、`outcome` |
| B1 | B0 + `genome`（文章にして渡す） |
| B2 | B1 + `memory` |
| G1 | B2 + `state`、`relationship`、認知と動機の規則 |
| G2 | G1 + `revision`、`acquired`の更新 |

対照群（B1R、B2F、S1、G2N）の定義は [EXPERIMENT_PROTOCOL.md](EXPERIMENT_PROTOCOL.md) にある。どの群も同じ`event`と選択肢を受け取り、同じ`proposal`を返す。WorldとRuntimeは群を区別しない。

## 各担当への確認事項

- Runtime: 要望の5点は反映済み。判定結果を結ぶIDは`proposal_id`でよいか。
- World: `event.type`の語彙はWorld側で決め、Genomeは`appraisal_hints`だけを読む形でよいか。hintsを渡すと答えを教えることになるため、実験では渡さない設定も要る。
- Protocol: 外へ出す受領証から`memory`を作れるだけの項目（いつ、誰と、何を、結果）があるか。
- Market: 選択肢の`cost`と`duration`は模擬の単位でよいか。
- Forge: 表示に使うのは`state.affect`と`traits`だけで足りるか。

## personality-insightからの取り込み

[PR 4](https://github.com/saketoshi/personality-insight/pull/4)（2026-12-26時点で未マージ）の`docs/contract.md`に従う。写すのは`facets[].id`、`tendency`（ここでの`level`）、`evidence_level`だけで、個人の文章は写さない。出所は、`self`なら`inferred`、`fictional`なら根拠の`origin`に応じて`setting`か`assumed`にする。

## 未決定

- 特性の内部の値。今は性格skillと同じ5段階の順序尺度のみ。数値にすると、測っていない精度があるように見える。
- `state.needs`の種類。自己決定理論の3つと休息と新奇性を仮に置いた。どれが要るかは実験で決める。
- 記憶の忘却。消すのか、想起されにくくするだけか。draft-0では消さず、想起の順位だけを変える。
- 他者の情報を含む`relationship`を、個体の持ち出し時にどう扱うか。
