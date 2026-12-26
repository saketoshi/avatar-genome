# B. 人間の認知・記憶・情動・アイデンティティ・関係

調査日 2026-12-26。本文・要旨の読み取りは WebFetch(小型モデルによる要約つき)経由で、原文PDFの目視照合はしていない。引用前に原文確認が必要。
**確認の意味** — 本文: 論文本文のページを開いた / 要旨のみ: 要旨・書誌ページだけ / 未確認: 検索で所在だけ確認し、ページは開けていない(取得上限、ボット確認画面、または空ページ)。未確認の項目には数値を書かず、内容は一般知識による仮の記述とする。「含意」と「争点」はすべて本稿の解釈であり、文献の主張ではない。

## 注意・作業記憶

### [B01] Cowan, N. (2010) The Magical Mystery Four: How is Working Memory Capacity Limited, and Why?
- 掲載先と状態: Current Directions in Psychological Science 19(1), 51–57(査読済み)
- URL: https://pmc.ncbi.nlm.nih.gov/articles/PMC2864034
- 確認: 本文
- 主な結果: 若年成人の中心的な保持容量は約3〜5チャンク。Miller の 7±2 より小さい。7歳児の推定は約1.5、年長児と成人は約3.0。
- 限界・反対の証拠: この値は、反復・群化・感覚記憶を抑えた統制条件での値。限界の理由は「不明」とされ、固定容量でなく注意資源を全項目へ薄く配る説との論争がある。
- この計画への含意: 同時に参照できる項目数を3〜5に絞る設計は出発点になるが、「チャンク」はLLMのトークン数と対応しないため、容量は操作変数として振るべき。

### [B02] Cowan, N. (2001) The magical number 4 in short-term memory
- 掲載先と状態: Behavioral and Brain Sciences(査読済み、公開コメント付き)
- URL: https://pubmed.ncbi.nlm.nih.gov/11515286/
- 確認: 未確認(ボット確認画面で要旨が出ず)
- 主な結果: B01 が引く範囲では、問題解決の数理モデルが約4項目に落ち着きやすいと論じた。
- 限界・反対の証拠: B01 と同じ。
- この計画への含意: 引用は、確認済みの B01 を主とする。

## 記憶の種類・忘却・固定化

### [B03] Renoult, L. ほか (2019) From Knowing to Remembering: The Semantic–Episodic Distinction
- 掲載先と状態: 査読済み総説(掲載誌は要確認)
- URL: https://pubmed.ncbi.nlm.nih.gov/31672430/
- 確認: 未確認
- 主な結果: (仮)エピソード記憶と意味記憶は完全に別の系ではなく、相互依存するという立場の総説。
- 限界・反対の証拠: 未確認。手続き記憶の原典は今回取得しておらず、欠落として残る。
- この計画への含意: 「出来事」「一般知識」「手順」のストア分割は工学上の便宜とし、人間の証拠で正当化しすぎない。

### [B04] Anderson, J. R. & Schooler, L. J. (1991) Reflections of the Environment in Memory
- 掲載先と状態: Psychological Science 2(6)(査読済み)
- URL: https://www.psychologicalscience.org/journals/psychological-science/j.1467-9280.1991.tb00174.x/
- 確認: 要旨のみ
- 主な結果: 新聞見出し(New York Times)、親の発話、電子メールで、項目が次に必要になる確率は過去の出現頻度・新しさ・パターンに従い、記憶の練習・保持・間隔効果と同じ形になると報告。
- 限界・反対の証拠: 環境統計と記憶曲線の一致は適応的説明と整合するが、機構の証明ではない。冪指数や当てはまりは本文未読のため記載しない。
- この計画への含意: 検索優先度は「新しさ×頻度」の必要確率で決め、その分布はキャラクターの環境ログから推定する。

### [B05] Murre, J. M. J. & Dros, J. (2015) Replication and Analysis of Ebbinghaus' Forgetting Curve
- 掲載先と状態: PLOS ONE(査読済み、オープンアクセス)
- URL: https://pmc.ncbi.nlm.nih.gov/articles/PMC4492928
- 確認: 本文(末尾一部を除く)
- 主な結果: 節約率は20分 0.472、1時間 0.373、9時間 0.276、1日 0.317、2日 0.230、6日 0.168、31日 0.041。Ebbinghaus の曲線を再現したと報告。
- 限界・反対の証拠: **被験者は著者1人(22歳男性)**、材料は無意味綴り、約70時間・75日間。1日で上がる点は示唆にとどまる。
- この計画への含意: 数値をキャラクターの忘却率に流用しない。意味のある個人的出来事への一般化根拠はなく、忘却は「あり/なし/速度」の感度分析で扱う。

### [B06] Kumaran, D., Hassabis, D. & McClelland, J. L. (2016) What Learning Systems do Intelligent Agents Need? Complementary Learning Systems Theory Updated
- 掲載先と状態: Trends in Cognitive Sciences(査読済み総説。読んだのは著者最終原稿)
- URL: https://web.stanford.edu/~jlmcc/papers/KumaranHassabisMcClelland16FinalMS.pdf
- 確認: 本文(末尾一部を除く)
- 主な結果: 速い海馬系と構造を学ぶ新皮質系の2系統が必要とする。更新点は、既存スキーマに合う情報なら新皮質も速く学ぶこと、再生が報酬・新奇な出来事に偏って経験の統計を重みづけし直しうること。
- 限界・反対の証拠: 再生の証拠は主に齧歯類。固定化後に海馬の痕跡がどうなるか、急速な固定化の条件は未解決として列挙。推論が符号化時か検索時かも区別できていない。
- この計画への含意: 省察による「出来事→信念」の書き換えは、既存の信念に合う出来事ほど速く、矛盾する出来事ほど反復を要する、という検証可能な規則にできる。

## 連想・再構成・自伝的記憶

### [B07] Collins, A. M. & Loftus, E. F. (1975) A spreading-activation theory of semantic processing
- 掲載先と状態: Psychological Review 82, 407–(査読済み)
- URL: https://typeset.io/papers/a-spreading-activation-theory-of-semantic-processing-4e28t5lvm7
- 確認: 未確認
- 主な結果: (仮)概念網上を活性化が広がり、関連概念の処理が速くなるとする理論。
- 限界・反対の証拠: B08 が、同じプライミング現象を活性化拡散なしで説明する。
- この計画への含意: グラフ拡散を実装する理由は「人間がそうだから」では弱く、単純な類似検索との比較で利得を示す必要がある。

### [B08] Ratcliff, R. & McKoon, G. (1988) A Retrieval Theory of Priming in Memory 【対立説】
- 掲載先と状態: Psychological Review 95(3), 385–408(査読済み)
- URL: https://bvbvf1.bib-bvb.de/vufind/PrimoRecord/cdi_proquest_miscellaneous_78369153
- 確認: 要旨のみ
- 主な結果: 手がかりと標的が検索時に「複合手がかり」として記憶と照合されるとし、活性化拡散の証拠とされた現象を説明。プライミングの範囲と減衰に関する2実験がこの説を支持すると主張。
- 限界・反対の証拠: 後続論争(媒介プライミング等)は今回読めていない。
- この計画への含意: 「現在状況+想起候補」をまとめて照合するベクトル検索は複合手がかり説に近く、拡散グラフの必須の対照条件になる。

### [B09] Loftus, E. F. (2005) Planting misinformation in the human mind: A 30-year investigation of the malleability of memory
- 掲載先と状態: Learning & Memory 12(4), 361–366(査読済み総説)
- URL: https://pubmed.ncbi.nlm.nih.gov/16027179/
- 確認: 要旨のみ
- 主な結果: 事後の誤情報が過去の記憶を損なうという知見を総括。かかりやすい条件、警告の効果、元の痕跡の行方、起きていない複雑な出来事の信念形成を扱う。
- 限界・反対の証拠: 効果量は要旨にない。豊かな偽記憶の頻度は B10・B11 で争われている。
- この計画への含意: 原ログ(不変)と想起された版(可変)を分けて保存し、差を「再構成」として測る。

### [B10] Murphy, G. ほか (2023) Lost in the mall again: a preregistered replication and extension of Loftus & Pickrell (1995)
- 掲載先と状態: 査読済み(掲載誌は要確認)
- URL: https://pubmed.ncbi.nlm.nih.gov/37017540/
- 確認: 要旨のみ
- 主な結果: 事前登録、N=123(元研究の約5倍)。研究者の判定で35%が偽記憶を報告(元研究は25%)。
- 限界・反対の証拠: B11 参照。
- この計画への含意: 偽記憶率は判定基準に強く依存するため、キャラクター評価でも基準を事前に固定する。

### [B11] Szojka, Z. A., Block, S. & La Rooy, D. (2025) Is It Time to Leave the Shopping Mall Behind? 【批判】
- 掲載先と状態: Applied Cognitive Psychology 39, e70083(論評)
- URL: https://gala.gre.ac.uk/id/eprint/50722/8/50722%20SZOJKA_Is_It_Time_To_Leave_The_Shopping_Mall_Behind_Measurement_Flaws_Plausibility_And_External_Validity_%28OA%29_2025.pdf
- 確認: 本文
- 主な結果: B10 データの再分析(Andrews & Brewin 2024)の紹介: 偽記憶と判定された人の想起は核心6項目中平均1.47、覚えているとの自己申告は14%(研究者判定は35%)、厳しい基準では4%。評定者間一致 κ=0.49。
- 限界・反対の証拠: 数値は再分析の二次引用で、Andrews & Brewin の原典は未読。
- この計画への含意: 同じデータが35%にも4%にもなる。LLM審判による「変化した」判定も、κと基準感度を必ず報告する。

### [B12] Conway, M. A. & Pleydell-Pearce, C. W. (2000) The construction of autobiographical memories in the self-memory system
- 掲載先と状態: Psychological Review 107(2), 261–288(査読済み)
- URL: https://research-information.bris.ac.uk/en/publications/the-construction-of-autobiographical-memories-in-the-self-memory-/
- 確認: 書誌のみ確認(要旨・内容は未確認)
- 主な結果: (仮)自伝的記憶は、現在の目標(作業自己)と自伝的知識基盤から、その都度構成される。
- 限界・反対の証拠: (解釈)記述力が高い反面、量的な予測は弱く反証しにくい。
- この計画への含意: 「目標が想起を選ぶ」という因果経路は、目標だけを差し替えて想起集合の変化を測れば直接検証できる。

## 展望記憶・メタ認知

### [B13] Anderson, F. T. & McDaniel, M. A. (2019) Retrieval in prospective memory: Multiple processes or just delay?
- 掲載先と状態: Quarterly Journal of Experimental Psychology 72(9), 2197–2207(査読済み)
- URL: https://profiles.wustl.edu/en/publications/retrieval-in-prospective-memory-multiple-processes-or-just-delay/
- 確認: 要旨のみ
- 主な結果: 焦点的手がかり(進行中課題の処理で自然に目に入る)は、非焦点的手がかりより実行成績が高い。情報蓄積を速めた非焦点課題でも焦点条件に届かず、単一過程の遅延説より多重過程説を支持。
- 限界・反対の証拠: 多重過程説の提唱者側の研究。遅延説側の原典は未読。
- この計画への含意: 予定を常時プロンプトに載せると「忘れる」現象が消えるため、手がかりが場面に現れたときだけ想起する条件と分ける。

### [B14] Uttl, B. (2011) Transparent Meta-Analysis: Does Aging Spare Prospective Memory with Focal vs. Non-Focal Cues? 【反証】
- 掲載先と状態: PLOS ONE(査読済み、メタ分析)
- URL: https://pmc.ncbi.nlm.nih.gov/articles/PMC3033399
- 確認: 本文
- 主な結果: 加齢低下は焦点 d=−0.69 [−0.89, −0.50]、非焦点 d=−0.64 [−0.78, −0.51] でほぼ同じ。ただしこれは交絡を含む説明用の値。交絡のない本来型の課題では、焦点 d=−1.09 [−1.36, −0.85]、非焦点 d=−0.86 [−1.15, −0.51]。「焦点的手がかりなら加齢で保たれる」という主張に反する。
- 限界・反対の証拠: 横断研究のみ。交絡のない非焦点の本来型は4対比だけ。争点は**年齢差**であり、焦点性の主効果そのものの否定ではない。
- この計画への含意: 焦点性は課題条件として使えるが、個人差(年齢など)との交互作用は前提にしない。

### [B15] Rahnev, D. (2025) A comprehensive assessment of current methods for measuring metacognition
- 掲載先と状態: Nature Communications 16, 701(査読済み)
- URL: https://rahnevlab.gatech.edu/documents/papers/Rahnev_2025.pdf
- 確認: 本文(末尾一部を除く)
- 主な結果: 17指標を比較。折半信頼性は50試行で平均 r=0.424、100試行で0.861、400試行で0.965。一方、再検査信頼性は多くが低く、M-Ratio の ICC は50試行0.16、400試行でも0.42。確信度そのものは0.86超。
- 限界・反対の証拠: 再検査は1データセット(6日間)。知覚系課題が中心で、自伝的・社会的判断への一般化は不明。
- この計画への含意: 折半で安定でも日をまたぐと安定しない。**個体差の主張には、同一キャラクターの独立セッション間ICCが必須**で、100試行は同じ日の中での安定の目安にすぎない。必要数は予備実験のICCから決める。

## 熟慮・信念更新

### [B16] Lieder, F. & Griffiths, T. L. (2020) Resource-rational analysis
- 掲載先と状態: Behavioral and Brain Sciences(査読済み、公開コメント付き)
- URL: https://pubmed.ncbi.nlm.nih.gov/30714890/
- 確認: 未確認(取得上限)
- 主な結果: (仮)限られた計算資源の最適利用として認知機構を導く方法論。
- 限界・反対の証拠: B17。
- この計画への含意: 熟慮量は「利害の大きさ×不確実性−計算費用」で決める案として使い、人間らしさの証拠とはしない。

### [B17] Rahnev, D. (2020) Resource-rational analysis versus resource-rational humans 【批判】
- 掲載先と状態: Behavioral and Brain Sciences, e19(論評)
- URL: https://pmc.ncbi.nlm.nih.gov/articles/PMC7702215
- 確認: 本文
- 主な結果: 資源合理性は方法論の道具であり、人間が実際に合理的だという証拠にはならないと批判。理由は、方法の柔軟すぎ、実験課題の単純さ、真に合理的な戦略の計算不能性。
- 限界・反対の証拠: 論評であり新規データはない。
- この計画への含意: 費用関数を後から調整すれば何でも説明できるので、熟慮の費用パラメータは評価前に凍結する。

### [B18] Garrett, N. & Sharot, T. (2017) Optimistic update bias holds firm
- 掲載先と状態: Consciousness and Cognition 50, 12–22(査読済み)
- URL: https://pmc.ncbi.nlm.nih.gov/articles/PMC5380127
- 確認: 本文
- 主な結果: 否定的出来事の更新量は良い知らせ10.66、悪い知らせ6.62(p<0.001)。肯定的出来事は8.71対7.79(p<0.01)。非対称更新は残ると主張。
- 限界・反対の証拠: バイアス提唱者側による反論論文。肯定的出来事での差は小さい。B19 が正反対の結論。
- この計画への含意: 非対称の大きさは出来事の種類で大きく変わり、普遍定数として埋め込めない。

### [B19] Burton, J. W. ほか (2022) Optimism where there is none: asymmetric belief updating observed with valence-neutral life events 【批判】
- 掲載先と状態: 査読済みとみられる(掲載誌は要確認)
- URL: https://discovery-pp.ucl.ac.uk/id/eprint/10136229
- 確認: 未確認(題名のみ)
- 主な結果: 題名によれば、感情価が中立の出来事でも同じ非対称が観測される。これが正しければ、更新法の統計的な人工物の疑いが強い。
- 限界・反対の証拠: B18。Shah et al. (2016) の原典も未読。
- この計画への含意: 楽観バイアスを既定のパラメータにせず、測るなら中立出来事の対照を必ず置く。

## 情動・気分

### [B20] Moors, A., Ellsworth, P. C., Scherer, K. R. & Frijda, N. H. (2013) Appraisal Theories of Emotion: State of the Art and Future Development
- 掲載先と状態: 査読済み総説(Emotion Review とみられる。要確認)
- URL: https://archive-ouverte.unige.ch/unige:97856
- 確認: 未確認(取得上限)
- 主な結果: (仮)情動は、目標との関連や対処可能性などの評価から生じる過程。同じ出来事でも評価が違えば情動が変わる。
- 限界・反対の証拠: 構成主義(B21)は、評価を原因でなく情動経験の記述とみなしうる。
- この計画への含意: 「出来事×目標→評価→行動傾向」は個体差が行動に出る経路の有力候補で、評価変数だけを消す切除実験で試せる。

### [B21] Russell, J. A. (2003) Core affect and the psychological construction of emotion 【構成主義】
- 掲載先と状態: Psychological Review(査読済み)
- URL: https://pubmed.ncbi.nlm.nih.gov/12529060/
- 確認: 未確認(ボット確認画面)
- 主な結果: (仮)快−不快と覚醒の2次元からなるコア情動を基礎とし、個別情動は構成されるとする。
- 限界・反対の証拠: 評価理論・基本情動説と対立。2次元では怒りと恐れのように行動傾向が違う状態を分けにくい。
- この計画への含意: 2次元状態と個別評価状態を対照条件にし、選択の予測力で比べる。

### [B22] Beedie, C., Terry, P. & Lane, A. (2005) Distinctions between emotion and mood
- 掲載先と状態: Cognition & Emotion(査読済み)
- URL: https://research.aber.ac.uk/en/publications/distinctions-between-emotion-and-mood/
- 確認: 未確認
- 主な結果: (仮)気分と情動の区別を、一般の人の説明と学術文献で比較した研究。
- 限界・反対の証拠: 人々が区別して語ることは、機構が別である証拠にはならない。
- この計画への含意: 気分は「対象がなく遅く減衰する状態」、情動は「対象つきの短い反応」と操作的に定義し、人間の事実とは書かない。

### [B23] Dejonckheere, E. ほか (2019) Complex affect dynamics add limited information to the prediction of psychological well-being 【帰無に近い結果】
- 掲載先と状態: Nature Human Behaviour 3(5), 478–491(査読済み)
- URL: https://research.tilburguniversity.edu/en/publications/complex-affect-dynamics-add-limited-information-to-the-prediction-2/
- 確認: 要旨のみ
- 主な結果: 15研究・1,777人の時系列。情動の動態指標は互いに強く重なり、平均的な快・不快と変動性に加えて、生活満足・抑うつ・境界性症状の予測をほとんど改善しない。
- 限界・反対の証拠: 結果変数は幸福感・症状であり、行動選択ではない。慣性の原典 Kuppens, Allen & Sheeber (2010)(https://pmc.ncbi.nlm.nih.gov/articles/PMC2901421 )は未確認。
- この計画への含意: **情動の慣性パラメータの前に「平均水準だけ」の対照を置く**。それを上回らなければ動態は捨てる。

### [B24] Ferrer, R. A. ほか (2020) The role of incidental affective states in appetitive risk behavior: A meta-analysis
- 掲載先と状態: Health Psychology 39(12), 1109–1124(査読済み、メタ分析)
- URL: https://pmc.ncbi.nlm.nih.gov/articles/PMC8406737
- 確認: 本文(末尾一部を除く)
- 主な結果: 91実験・271効果量。無関係な否定的情動は喫煙・飲酒等の行動を増やす(d=0.29 [0.13, 0.45])。気分操作に限ると d=0.30 [0.04, 0.57]。**意図への効果は d=0.06 で非有意**。肯定的情動の行動効果は d=0.08 で非有意。
- 限界・反対の証拠: 欲求的リスク行動に限定。個別情動の比較は設計上結論できない。
- この計画への含意: 状態の効果は小さく、「言うこと(意図)」に出ず「すること」に出る場合がある。自己申告でなく選択を主要指標にする根拠になる。

## アイデンティティ・愛着・信頼・社会的影響・変化

### [B25] McAdams, D. P. & McLean, K. C. (2013) Narrative Identity
- 掲載先と状態: Current Directions in Psychological Science 22(3), 233–238(査読済み総説)
- URL: https://journals.sagepub.com/doi/abs/10.1177/0963721413475622
- 確認: 要旨のみ
- 主な結果: 再構成された過去と想像された未来を結ぶ内的な人生物語。苦難に救いを見いだす語りや主体性の語りは、精神的健康・成熟と関連する。
- 限界・反対の証拠: 関連は主に相関で、著者自身が因果の解明を今後の課題とする。
- この計画への含意: 物語の一貫性は「語りの良さ」であり行動変化の証拠ではないため、省察の文章評価と後続選択の評価を分ける。

### [B26] Fraley, R. C. ほか (2021) Do life events lead to enduring changes in adult attachment styles? A naturalistic longitudinal investigation
- 掲載先と状態: 査読済み縦断研究(掲載誌は要確認)
- URL: https://pubmed.ncbi.nlm.nih.gov/32790474/
- 確認: 未確認(取得上限のあと、ボット確認画面)
- 主な結果: 数値は未確認のため記載しない。問いは、人生の出来事が愛着様式を一時的に動かすだけか、持続的に変えるか。
- 限界・反対の証拠: 安定性のメタ分析 Fraley (2002) も、開いたページが空で未確認。
- この計画への含意: 変化を「直後のずれ」と「元へ戻った後に残るずれ」に分けて測る。**優先して読み直すべき1本**。

### [B27] Bühler, J. L. ほか (2024) Life events and personality change: A systematic review and meta-analysis
- 掲載先と状態: European Journal of Personality 38(3), 544–568(査読済み、事前登録メタ分析)
- URL: https://boris.unibe.ch/185539
- 確認: 要旨のみ
- 主な結果: 44研究・89標本・121,187人。出来事による性格変化は確実だがかなり小さい。恋愛より仕事の領域で大きく一貫する。
- 限界・反対の証拠: 変化の機構は未解明と明記。主に観察研究で、選択効果を除きにくい。
- この計画への含意: **一つの出来事で性格が大きく変わる設計は人間のデータに反する**。特性は小さく、行動方針や関係信念は速く動く二層にする。

### [B28] Mayer, R. C., Davis, J. H. & Schoorman, F. D. (1995) An Integrative Model of Organizational Trust
- 掲載先と状態: Academy of Management Review(査読済み、理論)
- URL: https://verdi.cs.ucl.ac.uk/constructDB/publications/mayer-integrative-1995.html
- 確認: 未確認
- 主な結果: (仮)信頼は相手の能力・善意・誠実さと、信頼する側の傾向から生じ、危険を引き受ける行動につながる。
- 限界・反対の証拠: 検証メタ分析 Colquitt et al. (2007)(https://pubmed.ncbi.nlm.nih.gov/17638454/ )も未確認。組織文脈以外への一般化は不明。
- この計画への含意: 信頼を1スカラーでなく能力・善意・誠実の3成分にすれば、「有能だが不誠実な相手に何を任せるか」で選択に差が出るはずで、反証しやすい。

### [B29] Franzen, A. & Mader, S. (2023) The power of social influence: A replication and extension of the Asch experiment
- 掲載先と状態: PLOS ONE(査読済み)
- URL: https://pmc.ncbi.nlm.nih.gov/articles/PMC10686423/
- 確認: 未確認(取得上限。2回試行)
- 主な結果: Asch の同調実験の追試と拡張。誤答率と性格との関係は未確認のため記載しない。
- 限界・反対の証拠: 未確認。
- この計画への含意: 同調は強い状況の例であり、個体差を測る場面では状況の強さを操作し、差が消える条件も含める。

### [B30] Murdoch, E. M. ほか (2023) The effectiveness of self-distanced versus self-immersed reflections among adults
- 掲載先と状態: Stress and Health 39(2), 255–271(査読済み、事前登録メタ分析)
- URL: https://researchers.mq.edu.au/en/publications/the-effectiveness-of-self-distanced-versus-self-immersed-reflecti/
- 確認: 要旨のみ
- 主な結果: 25実験、N=2,397。距離を取った省察は没入型より優位だが小さい(g=0.19 [0.05, 0.33])。
- 限界・反対の証拠: 証拠の質は不確か、バイアスの危険ありと著者が明記。持続的な行動変化の証拠ではない。
- この計画への含意: 省察の「形式」の効果は人間でも小さい。形式だけでなく、参照した出来事の有無を操作する。

### [B31] Dang, J., King, K. M. & Inzlicht, M. (2020) Why Are Self-Report and Behavioral Measures Weakly Correlated? 【計画の中心に関わる】
- 掲載先と状態: Trends in Cognitive Sciences 24(4), 267–269(査読済み)
- URL: https://pmc.ncbi.nlm.nih.gov/articles/PMC7977810
- 確認: 本文
- 主な結果: 自己統制・共感・リスク選好などで、同じ構成概念の自己報告と行動指標の平均相関は約0〜0.20。原因は、行動課題の個人差信頼性の低さと、測っている反応過程の違い。
- 限界・反対の証拠: 短い論考で、新規データはない。
- この計画への含意: **人間でも、質問紙の人格と行動選択はほとんど一致しない**。LLMで両者が高く一致したら、人間らしさでなくプロンプト反復を疑う。

## 認知アーキテクチャ

### [B32] Laird, J. E. (2022) An Analysis and Comparison of ACT-R and Soar
- 掲載先と状態: arXiv:2201.09305(Advances in Cognitive Systems 2021 にも収録とみられる)
- URL: https://arxiv.org/abs/2201.09305v1
- 確認: 未確認(取得上限)
- 主な結果: (仮)ACT-R は反応時間・正答率など人間データへの量的当てはめ、Soar は汎用知能の機能実装に重点を置く。
- 限界・反対の証拠: Soar 開発者による比較。
- この計画への含意: どちらも丸ごと採用せず、基準水準活性(新しさ×頻度)と行き詰まり時の熟慮だけを部品として比較する。

### [B33] Laird, J. E. (2022) Introduction to the Soar Cognitive Architecture
- 掲載先と状態: arXiv:2205.03854(プレプリント)
- URL: https://arxiv.org/abs/2205.03854v1
- 確認: 要旨のみ
- 主な結果: Soar 9.6 の概説。意思決定、行き詰まりと下位状態、チャンク化、強化学習、意味・エピソード記憶、空間視覚推論を扱う。
- 限界・反対の証拠: 開発者による概説で、人間の個人差の検証ではない。
- この計画への含意: 「知識で決まらない時だけ熟慮へ移る」規則は、熟慮の発火条件としてそのまま試せる。

### [B34] ACT-R と Soar のライセンス
- 掲載先と状態: サイト(GitHub)
- URL: https://github.com/asmaloney/ACT-R (第三者による ACT-R 7 のミラー) · https://github.com/SoarGroup/Soar (公式)
- 確認: 本文
- 主な結果: ACT-R は LGPL 2.1、Soar は BSD 2-Clause。
- 限界・反対の証拠: ACT-R は公式サイトでなくミラーでの確認。配布前に公式の表記を確認する。
- この計画への含意: コードを組み込むなら Soar の条件が緩い。活性化の数式だけ自前実装するなら、どちらのコードも不要。

## 争点

### 争点1: 個体差は状態・動機から出るか、ペルソナ文の言い換えにすぎないか
- H1a: 明示的な目標・評価状態が選択を変える。H1b: 固定ペルソナ+記憶で同じ差が出る。
- 反証できる予測: H1a なら、ペルソナ文と記憶を同一にして状態だけ入れ替えると、選択が状態に従って入れ替わる。変わらないか、同量の無関係な文でも同程度に変われば H1a は棄却。
- 識別するデータ: 状態の交換実験、状態シャッフル対照、独立セッション間ICC(B15、B31)。

### 争点2: 情動の動態(慣性)は必要か、平均水準で足りるか
- H2a: 持ち越しと減衰が後続選択に固有の予測力を持つ。H2b: 平均と変動の大きさで足りる(B23 の類推)。
- 反証できる予測: H2a なら、平均を揃えて順序だけ変えた出来事列で選択が変わる。未使用データで平均のみのモデルを上回らなければ H2a は棄却。
- 識別するデータ: 同じ出来事集合を順序だけ変えた系列、時間間隔の操作。

### 争点3: 想起は活性化拡散か、複合手がかり照合か
- H3a: 概念網を伝わる間接想起がある(B07)。H3b: 現在の手がかりとの直接照合で足りる(B08)。
- 反証できる予測: H3a なら、現在状況との直接類似が低く、2段の関連だけでつながる出来事が選択に影響する。直接類似を統制して効果が消えれば H3b。
- 識別するデータ: 直接類似と関連距離を独立に操作した記憶セット。

### 争点4: 省察は出来事に基づく変化を生むか、もっともらしい物語を作るだけか
- H4a: 出来事を引用する省察が信念を更新し、後続選択を変える。H4b: 省察は語りだけを変える(B25 の因果未解明、B30 の小さな効果)。
- 反証できる予測: H4a なら、出来事を反実仮想に差し替えると変化の向きも変わり、無関係な出来事では変わらない。差し替えても同じ向きに変われば H4b。
- 識別するデータ: 真の出来事/差し替え/出来事なし省察/省察なしの4条件で、省察文を見ない判定者が後続選択を採点。

### 争点5: 変化は持続するか、基準へ戻るか
- H5a: 単一の出来事が持続的に変える。H5b: 直後に動いて大半が戻り、残る変化は小さい(B27 の小さな効果と整合)。
- 反証できる予測: H5b なら、直後の差は時間と無関係な出来事を挟むと縮む。長期の差が直後と同等なら H5b は棄却(LLMでは記録が残り続ける実装上の人工物の可能性も調べる)。
- 識別するデータ: 直後・中期・長期の反復測定と、変化記録をプロンプトから外した条件。

### 争点6: 信念更新の非対称は動機によるか、測定の人工物か
- H6a: 望ましい情報を強く取り込む(B18)。H6b: 確率尺度と手続きの人工物(B19、題名のみ確認)。
- 反証できる予測: H6b なら感情価が中立の出来事でも同じ非対称が出る。望ましさを反転しても向きが変わらなければ H6a は棄却。
- 識別するデータ: 情報量を揃え、望ましさ(正・負・中立)だけを操作した更新課題と、ベイズ更新との差。

## 未確認・欠落の一覧
- ページを開けなかった、または書誌以外の内容を読めなかった項目: B02, B03, B07, B12, B16, B19, B20, B21, B22, B26, B28, B29, B32。
- 本文中で触れただけで未読: Kuppens et al. (2010), Fraley (2002), Colquitt et al. (2007), Shah et al. (2016), Andrews & Brewin (2024)。
- 欠落: 手続き記憶の原典、McDaniel & Einstein の多重過程説の原典、遅延説側の原典、Adler et al. (2016) の物語同一性の増分妥当性。
- 主因は WebFetch の共有上限(100回/時)。再開時の優先順: B26(PubMed以外の経路で) → B29 → B19 → Kuppens (2010) → Colquitt (2007) → B32。
