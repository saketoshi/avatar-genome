# D: LLMエージェントの構成・記憶・内省・自発行動・OSS

作成 2026-12-26。

**この版の限界(先に読むこと)**
- 開けた論文は D01〜D10 の10本だけ。途中でWebFetchの共有上限(毎時100回)に達し、残りは開けなかった。目標の15〜22本には届いていない。
- D11以降は **未確認**。検索結果に題名が出たこと、または依頼文で名前が挙がったことしか確かめていない。結果も数値も書いていない。根拠として引用しないこと。
- 「本文」はPDFの先頭約10万字を小型モデルの抽出経由で読んだもの。末尾は未読。「要旨のみ」はarXivの要旨ページ。引用前に原文の表と照合が必要。
- 近い先行研究の候補のうちD13が未読。**新規性は主張しない**。

## A. 開いて確認した論文

### [D01] Park ら (2023) Generative Agents: Interactive Simulacra of Human Behavior
- 掲載先と状態: arXiv 2304.03442(会議掲載の有無は今回の抽出では未確認)
- URL: https://arxiv.org/pdf/2304.03442
- 確認: 本文(末尾約2万字は未読)
- 主な結果:
  - 検索スコアは recency・importance・relevance を各[0,1]に正規化した和で、重みはすべて1。recencyの減衰は0.995(ゲーム内1時間ごと)、importanceはLLMが1〜10で採点、relevanceは埋め込みのコサイン類似度。
  - 内省は直近イベントの重要度合計が150を超えると起動(1日2〜3回程度)。直近100件から問いを3つ作る。
  - 評価者100人。TrueSkill μは、完全版29.89、内省なし26.88、内省・計画なし25.64、クラウドワーカー22.95、記憶・計画・内省なし21.21。最後の条件と完全版の差は d=8.16。
- 限界・反対の証拠: 測ったのは「信じられるか」という人の評価で、行動選択の個人差ではない。条件は順に取り除く形なので、記憶だけの効果や交互作用は分からない。検索失敗、記憶の脚色、過度の協調が報告されている。動機・感情モジュールの条件はない。
- この計画への含意: B2の検索と、G2の内省起動の既定値に使えるが、「もっともらしさの向上」を「個人差の発現」の証拠にしてはいけない。

### [D02] Sumers, Yao, Narasimhan, Griffiths (2023/2024) Cognitive Architectures for Language Agents (CoALA)
- 掲載先と状態: TMLR(v3がcamera-ready)、査読済み
- URL: https://arxiv.org/abs/2309.02427
- 確認: 要旨のみ
- 主な結果: 記憶モジュール、内部・外部の行動空間、意思決定手順でエージェントを整理する枠組み。実験数値はない。
- 限界・反対の証拠: 整理の枠組みであり、モジュール追加が行動を変える証拠ではない。
- この計画への含意: 各群の差を「どの記憶を読み、どの内部行動が増えたか」で書く共通語彙に使う。

### [D03] Pollertlam, Kornsuwannawit (2026) Beyond the Context Window: A Cost-Performance Analysis of Fact-Based Memory vs. Long-Context LLMs for Persistent Agents
- 掲載先と状態: arXiv 2603.04814、プレプリント
- URL: https://arxiv.org/abs/2603.04814
- 確認: 要旨のみ
- 主な結果: 事実の再生は、LongMemEvalとLoCoMoで全文投入(GPT-5-mini)がMem0型の記憶より高い。PersonaMemv2では記憶型も競争力がある。文脈10万トークンでは約10ターンで記憶型のほうが安くなる。
- 限界・反対の証拠: 正答率の具体値は要旨になく未確認。測定は質問応答で、行動選択ではない。
- この計画への含意: B2には「履歴全文投入」の対照が要る。なければG1の効果とB2の検索漏れを区別できない。

### [D04] Zhou, Han (2025) A Simple Yet Strong Baseline for Long-Term Conversational Memory of LLM Agents
- 掲載先と状態: arXiv 2511.17208 v2、プレプリント
- URL: https://arxiv.org/abs/2511.17208
- 確認: 要旨のみ
- 主な結果: 会話を出典ターン付きの自己完結した文に分け、密検索とLLMによる絞り込みで引く。LoCoMoとLongMemEval_Sで強い比較手法と同等以上、文脈はずっと短い。要旨に数値はない。
- 限界・反対の証拠: グラフ伝播は任意の追加要素で、それ自体の上乗せは要旨からは分からない。
- この計画への含意: 出典ターン付きの出来事単位は、G2の「出来事に根拠を持つ変化」を検証する記録形式として使える。

### [D05] Fu ら (2026) Can LLM Agents Organize Their Own Memory? (SoMem)
- 掲載先と状態: arXiv 2611.11929、プレプリント(2026-11-10)
- URL: https://arxiv.org/abs/2611.11929
- 確認: 要旨のみ
- 主な結果: エージェントが自分でリンク付き文書に記憶を整理し、要約は元のやり取りに戻れる。最強の比較手法との差は、LoCoMo +2.66、BEAM-100K +3.10、LongMemEval-S +2.00(パーセントポイント)。
- 限界・反対の証拠: 差は2〜3ポイントと小さい。有意差や全文投入との比較は要旨では未確認。
- この計画への含意: 記憶の工夫で得られる差は小さい可能性があり、B2は単純な構成で固定してよい。

### [D06] Fan ら (2026) Can Agent Memory Systems Track Evolving State? (StateMemBench / StateMem)
- 掲載先と状態: arXiv 2608.19652、プレプリント(2026-08-21)
- URL: https://arxiv.org/abs/2608.19652
- 確認: 要旨のみ
- 主な結果: 234の複数セッション場面で、既存の記憶・検索・全文投入はいずれも「今の状態」を答えるのが苦手。StateMemは最強の比較手法に対し0.205→0.363(DeepSeek-V4-Flash)、最強の記憶システムに対し0.149→0.233(Qwen-3.5-9B)。選んだ60場面で6つの基盤に被せると+32〜+67ポイント。長さと費用をそろえた対照では、そのうち+15〜+32ポイントが状態構造の寄与。この対照は、質問に関係する内容を構造なしで抜き出すもの。表の12組から計算すると、改善のうち構造の寄与は25〜90%で、モデルによって大きく違う。
- 限界・反対の証拠: ここでの「状態」は事実・制約・決定であり、気分や動機ではない。同じ基盤の全文投入はこの評価では上回る(0.363対0.149、0.233対0.149)が、再生型の評価(LongMemEval、LoCoMo)では「競争力がある」にとどまる。LongMemEvalのDeepSeekでは構造の寄与は−5〜+5ポイント。改善後も絶対値は低い。
- この計画への含意: **G1の利得は「文脈が増えただけ」でも生じうる。長さをそろえ、同じ情報を文章で渡す対照(T1)が要る。** 無関係な状態を渡す対照(S1)はこの論文の対照とは違い、計画側で足すもの。

### [D07] Xiong ら (2025) How Memory Management Impacts LLM Agents: An Empirical Study of Experience-Following Behavior
- 掲載先と状態: arXiv 2505.16067 v2、プレプリント(掲載先の記載なし)
- URL: https://arxiv.org/abs/2505.16067
- 確認: 要旨のみ(数値なし)
- 主な結果: 課題が検索された記憶に似ていると、出力もその記憶に似る。誤った経験は累積して後の成績を下げ、正しく見える経験が害になることもある。
- 限界・反対の証拠: 課題遂行での知見で、性格の一貫性への一般化は未検証。
- この計画への含意: B2の「一貫した個性」は過去行動の模倣だけで生じうるので、記憶と似ていない新しい場面で個人差を測る。

### [D08] Wang ら (2025) Simulating Human-Like Daily Activities with Desire-Driven Autonomy (D2A)
- 掲載先と状態: ICLR 2025、査読済み
- URL: https://arxiv.org/pdf/2412.06435
- 確認: 本文(末尾約2万字は未読)
- 主な結果:
  - 屋内11次元の欲求(空腹、社会的つながりなど)で活動を自分で選ぶ。基盤はLLaMA3.1-70B。
  - GPT-4oの一対比較での勝率は、屋内で対ReAct 0.85、対LLMob 0.72、対BabyAGI 0.66。屋外で1.0、0.71、0.65。
  - 判定者と人の一致は、人の合意が高い組で100%、中程度80%、難しい組66.7%。
  - 取り除き実験: 欲求値の言葉による説明を外すと充足が遅くなる。計画の幅は5が1より良い。Concordiaの多段計画を足すとわずかに悪化。
- 限界・反対の証拠: 性格は「extremely sociable」等の形容詞を欲求の期待値と減衰率(2.0/1.5/1.0/0.5 毎時)に直接写したもので、個人差は設計者が入れている。抽出した範囲では、人格のみ・記憶・動機・内省を段階的に比べた条件は見当たらない。減衰は線形、次元は経験則(著者自身の限界)。
- この計画への含意: G1の動機部品の第一候補だが、写像で埋め込んだ差の再確認にならないよう、同じ特性文を持つB1/B2との比較と、写像を入れ替えた対照が必要。

### [D09] Szeider (2025) What Do LLM Agents Do When Left Alone? Evidence of Spontaneous Meta-Cognitive Patterns
- 掲載先と状態: arXiv 2509.21224、プレプリント
- URL: https://arxiv.org/abs/2509.21224
- 確認: 要旨のみ
- 主な結果: 課題なしの連続実行を6モデル・計18回。複数周期の制作、自己の認知過程の探究、自己の本性の概念化という3つの型に分かれ、傾向はモデルごとに強く異なった。毎回同じ型になるモデルもあった。
- 限界・反対の証拠: 18回と少ない。性格の異なる人物を設定した比較ではない。
- この計画への含意: **自発行動は基盤モデルの癖に支配されうる。** B0の無課題実行を必ず測り、可能なら2つ以上の基盤モデルで再現を見る。

### [D10] Huang ら (2024) Large Language Models Cannot Self-Correct Reasoning Yet
- 掲載先と状態: ICLR 2024、査読済み
- URL: https://arxiv.org/abs/2310.01798
- 確認: 要旨のみ(正答率の数値は未確認)
- 主な結果: 外部の手がかりなしの自己修正では推論の誤りを直せず、修正後に悪化することもある。
- 限界・反対の証拠: 正解のある推論課題の話で、正解のない性格更新に直接は当てはまらない。
- この計画への含意: G2の内省は、記録された出来事と結果を必ず入力し、「出来事なしの内省」を対照に置く。

## B. 最も近い先行研究の候補

最初の調査では題名だけだった。D13はまだ未読。

### [D11] 著者未確認 (2026) Towards Human-Like Interaction: A Structured Psychological Computation Framework for Persistent Personality, Dynamic Affect, and Experiential Learning
- この後に本文を確認した。内容は[C_llm_personality.md](C_llm_personality.md)のC22を見る。

### [D12] 著者未確認 (2026) Structured Personality Control and Adaptation for LLM Agents
- この後に本文を確認した。内容は[C_llm_personality.md](C_llm_personality.md)のC23を見る。

### [D13] 著者未確認 (2025) Simulating Generative Social Agents via Theory-Informed Workflow Design
- 掲載先と状態: arXiv 2508.08726、査読状況は未確認 · URL: https://arxiv.org/html/2508.08726v1 · 確認: 未確認
- 主な結果: 未確認 · 限界: 未確認
- この計画への含意: 動機に関する取り除き実験の検索で最上位に出たため、動機モジュールの条件があるかを確認する。

### [D14] 著者未確認 (2026) HEART-Bench: Do LLMs Make Persona-Consistent Decisions?
- この後に本文を確認した。内容は[C_llm_personality.md](C_llm_personality.md)のC03を見る。

### [D15] 著者未確認 (2025) Simulating Human Behavior with the Psychological-mechanism Agent: Integrating Feeling, Thought, and Action
- この後に本文を確認した。内容は[C_llm_personality.md](C_llm_personality.md)のC29を見る。

## C. その他の未確認文献

すべて **未確認**(本文も要旨も開いていない)。

| ID | 題名 | URL | 読む理由 |
|---|---|---|---|
| D16 | MicroVerse: An Instrument for Measuring Self-Authored Identity Drift in Long-Horizon Multi-Agent Language-Model Simulations | https://arxiv.org/pdf/2608.15844 | 自分で書いた自己像の変質の測り方(G2) |
| D17 | Sentipolis: Emotion-Aware Agents for Social Simulations | https://arxiv.org/html/2601.18027 | 感情モジュールの効果(G1) |
| D18(C28で確認済み) | PsychoAgent: An Affect-Sensitive Cognitive Architecture for Conflict-Aware Memory in LLM Agents | https://arxiv.org/pdf/2608.07438 | 感情と記憶の結合(G1) |
| D19(C27で確認済み) | Evolving Agents: Interactive Simulation of Dynamic and Diverse Human Personalities | https://arxiv.org/pdf/2404.02718 | 性格変化の先行例(G2) |
| D20 | Emergi-PersonaOS: A Persona Agent Operating System for Situational Adaptation and Controllable Evolution | https://arxiv.org/pdf/2609.27417 | 制御された変化(G2) |
| D21 | Personality-Driven Decision-Making in LLM-Based Autonomous Agents | https://arxiv.org/pdf/2504.00727 | B1だけで選択が変わるか |
| D22 | RAG vs. GraphRAG: A Systematic Evaluation and Key Insights | https://arxiv.org/abs/2502.11371 | グラフ型記憶と通常検索の比較 |
| D23 | Proactive Conversational Agents with Inner Thoughts | https://arxiv.org/abs/2501.00383v2 | 自発的な発話 |
| D24 | We audited LoCoMo: 6.4% of the answer key is wrong and the judge accepts up to 63% of intentionally…(ブログ。数値は題名の文言で、検証していない) | https://penfieldlabs.substack.com/p/we-audited-locomo-64-of-the-answer | LoCoMo批判 |
| D25 | ConvoMem Benchmark: Why Your First 150 Conversations Don't Need RAG | https://arxiv.org/html/2511.10523v1 | 短い履歴での全文投入 |
| D26 | Honest Lying: Understanding Memory Confabulation in Reflexive Agents | https://icml.cc/virtual/2026/78008 | 内省による作話(G2の害) |

取得を試みて開けなかった既知の文献: Humanoid Agents(2310.05418)、Reflexion(2303.11366)、HippoRAG 2(2502.14802)、LongMemEval(2410.10813)、Sleep-time Compute(2504.13171)。LoCoMoの原論文は試していない。
連想・グラフ記憶とsleep-time computeの節は、開いた一次資料がないため**空白**。グラフ型が通常検索に勝つとも負けるとも、この文書からは言えない。

## OSS

GitHubの各ページ(保存コピー、2026-09-30〜12-18取得)で確認。最終コミット日とリリース日は大半がページに出ず、リリース一覧とPyPIも上限で開けなかったため **未確認**。「採否」は筆者の判断で、コードは実行していない。

| 対象 | ライセンス | 最終リリース・活動 | 再利用できるもの | 採否と理由 |
|---|---|---|---|---|
| joonspk-research/generative_agents | Apache-2.0(画像素材の条件は記載なし) | リリース表示なし、31コミット。日付未確認 | 検索・内省の実装、Smallville環境 | **比較のみ**。Python 3.9.12で検証された旧構成で費用も高い。式と閾値だけ自前で再実装 |
| StanfordHCI/genagents | MIT | リリース表示なし、13コミット。日付未確認 | エージェントの記憶・応答の実装 | **比較のみ**。実在者の面接に基づく1,000人超のデータは非公開で、架空人物限定の方針とも合わない。GSS由来の公開分も実在調査が元なので使わない |
| letta-ai/letta | Apache-2.0 | 旧V1サーバーは`archive`ブランチへ退役、現行はletta-code。日付未確認 | 記憶ブロックの考え方 | **不採用**。旧版への依存は避ける |
| letta-ai/letta-code | Apache-2.0 | 日付未確認 | gitで追跡する記憶(MemFS)、`/sleeptime`、定期起動 | **比較のみ**。自分の文脈を書き換えるので、群間の条件統制が崩れる。gitで差分を残す発想は借りる |
| letta-ai/sleep-time-compute | MIT | 4コミット。日付未確認 | GSM/AIME用の実験スクリプト | **不採用**。数学課題の再現用で性格研究の部品ではない |
| a16z-infra/ai-town | MIT | リリース表示なし、1,147コミット。日付未確認 | 画面付きの町(Convex、PixiJS) | **不採用(R0)**。表示用の要素が多い。後のデモ候補 |
| camel-ai/oasis | Apache-2.0 | 2026-08-19に依存更新の告知。版は未確認 | SNS環境、23種の行動、最大100万体 | **比較のみ**。集団規模向けで、個人内の仕組みの検証には過大 |
| google-deepmind/concordia | Apache-2.0 | 版と日付は未確認 | 部品の付け外し、進行役と人物の分離、同時・非同期の進行 | **採用候補(第一)**。B0〜G2を部品の有無で表せる。D08もConcordiaの計画部品を比較に使用。小さな試作で費用と記録の取りやすさを見て決める |
| microsoft/TinyTroupe | MIT | mainは0.9.0(2026-12-26に確認。日付の記載なし) | 人物のJSON仕様、API応答のキャッシュ、費用記録、t検定・KS検定での検証 | **比較のみ**。仕様形式とキャッシュ方式は参考にする。APIが頻繁に変わると明記 |
| mem0ai/mem0 | Apache-2.0 | 版と日付は未確認 | 追記のみの抽出、意味・BM25・固有名の併用検索 | **比較のみ**。公表値(LoCoMo 92.5、LongMemEval 94.4)は自社の有料基盤のもので、OSS版では同じ数値にならないと明記。D03も参照 |
| jakdot/pyactr | GPL-3.0 | 日付未確認 | ACT-Rの記号・準記号過程 | **比較のみ**。GPLなので本体に組み込まず、必要な式は文献から自前で実装 |
| SoarGroup/Soar | BSD-2-Clause | 9.6.5への言及あり、最新版は未確認 | 認知アーキテクチャ、Python等の接続 | **不採用(R0)**。規則の手書きが要り、同一LLMでの部品比較から外れる |
| ACT-R本体(Lisp) | 未確認 | 未確認 | 未確認 | **保留**。公式配布元を開いていない |

## 争点

予測は筆者の提案。数値の閾値は予備実験のばらつきを見て事前登録で確定する。

1. **H1 明示的な状態が行動の差を生む** 対 **H1' 文脈が増えただけ**(D06、D08)
   - 予測: H1が正しければ、G1は、長さと費用をそろえた無関係または他人の状態を入れた対照より、人物間の選択の差(人物内のばらつきに対する比)が大きい。差の信頼区間が0を含めばH1を支持しない。
2. **H2 個人差は設計者が埋め込んだ写像の再現にすぎない**(D08)
   - 予測: H2が正しければ、写像から計算した選択の予測でG1の人物差がほぼ説明され、写像を書いていない場面では差がB2と同程度まで消える。未記述の場面でもG1がB2を上回ればH2は退けられる。
3. **H3 個性の一貫性は記憶の模倣で足りる**(D07)
   - 予測: H3が正しければ、B2とG1の差は過去と似た場面でも新しい場面でも出ない。新しい場面でだけG1が上回れば退けられる。
4. **H4 記憶の効果は検索方式ではなく、情報が入っているかで決まる**(D03、D05)
   - 予測: H4が正しければ、履歴全文投入のB2と検索型のB2で選択の分布は変わらない。全文投入でG1の優位が消えるなら、G1の効果は検索漏れの補填だったことになる。
5. **H5 内省は出来事に根拠を持つ変化を生む** 対 **H5' 内省は出来事と無関係に流される**(D01、D10)
   - 予測: H5が正しければ、出来事を入れ替えると更新の向きも変わり、出来事なしの内省では更新がほぼ0になる。出来事なしでも同程度に動く、または向きが出来事と対応しないなら退けられる。
6. **H6 自発行動は人物ではなく基盤モデルの癖で決まる**(D09)
   - 予測: H6が正しければ、無課題での行動の種類は、人物設定よりモデルの違いで多く説明される。G1で人物の説明分がモデルの説明分を上回れば退けられる。

### 計画への変更提案
- 対照群を3つ追加: (a) 長さと費用をそろえた偽状態、(b) 履歴全文投入のB2、(c) 出来事なし、または出来事を入れ替えた内省。
- 主要指標は「もっともらしさ」の評価ではなく、同じ場面での選択の人物間差と人物内再現性にする。
- D13を読むまで、群構成の凍結をしない。新規性は主張しない。
