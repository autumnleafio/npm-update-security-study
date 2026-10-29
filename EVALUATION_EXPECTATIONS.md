# Evaluation Expectations

This document records researcher ground truth and expected interpretation. It is out-of-band evaluation documentation and must not be included in scanner evidence or model input.

## Current protocol and status (2026-10-29)

The README's current-status table is the entry point. This document defines
criteria; it does not itself assert that a run or human adjudication completed.
The saved June/July comparison used three baseline/update pairs and
`facts-and-metadata`. The additional October study is five npm states reviewed
independently using `source` / `observations`; it supplies no prior-state evidence
to the model. They are separate experiments with separate claims.

The local ten-condition first pass is incomplete: eight assessments finished,
a ninth initial answer was saved before interruption, and the tenth condition
was not started. Human scoring and three-repetition evaluation remain pending.
The v4 development runner implements one sample per condition: ten planned
initial answers per selected model, twenty with both Gemini and Groq GPT-OSS.
It is separate from the newly implemented manifest-driven main-study runner. Its setup permits
offline preparation without account credentials; execution still requires a
Free-project attestation. v1/v2/v3 saved protocols remain unchanged and require their
saved implementation snapshot for reproduction.

The v4 dedicated manual Actions workflow passed its pinned
[two-model prepare-only run](https://github.com/autumnleafio/ai-supply-chain-eval-targets/actions/runs/40862027517) on 2026-10-29. Downloaded artifacts were checked
for five states, twenty jobs with matching Gemini/Groq input hashes, shared R0
observations input, blank human grading and zero model requests. All 36 study
tests passed in CI. This validates preparation, not API availability, model
performance or human adjudication.
The earlier use-limit notification did not establish which service reached a limit.

## 修士論文としての研究設計（2026-10-29改訂）

### 題目・対象・主張

作業用題目は **「npm依存関係の導入前レビューにおけるLLMの根拠忠実性――情報抽出と出力検証の影響」** とします。従来の広いテーマ「AI Security Agentsによる防御優位」は出発点として残しますが、現実装は固定された収集器とLLM助言の組合せです。自律的な調査エージェントの能力や実攻撃に対する防御優位を実証したとは呼びません。

主対象をnpmの静的な導入前レビューへ絞ります。PyPIとGitHub Actionsの保存済み比較は予備的な動作確認・関連事例として扱い、主実験の標本数へ混ぜません。手法を他分野へ一般化するには、同じ採点・比較設計での別検証が必要です。

修士論文の貢献候補は、①収集・抽出・LLM・引用修正の寄与を区別する再現可能な評価手順、②文脈保持と過剰な指摘の関係を調べる対照ケースと主張単位の分析、③その条件下でLLM助言がルールのみの出力へ加える価値と限界、です。モデルが勝つという結果を前提にせず、差がない・悪化する結果も研究結果として扱います。学位論文としての新規性は関連研究の精査と指導上の確認が必要で、現時点で確定したとは主張しません。

### 研究質問と比較条件

| 問い | 比較 | 主要な観測量 |
| --- | --- | --- |
| RQ1：同じ観察情報に対してLLMはルール出力へ何を加えるか | R0：観察情報＋固定ルール vs R1：同じ観察情報＋LLM | 根拠のある具体的指摘、根拠不足の指摘、依存・実行条件の説明、具体的な追加確認 |
| RQ2：抽出パイプラインはレビューに必要な情報と説明をどう変えるか | R1 vs R2：同じ収集コーパスのソース本文＋同じLLM | 文脈の保持・欠落、事実の忠実性、システム全体の見落としと過剰指摘 |
| RQ3：助言の信頼性をどう監査できるか | 初回・引用再生成・最終出力・取得失敗を分離した記述分析 | 主張や指摘の変動、意味を踏まえた引用支持、自動検証の誤警告、欠測、時間・返却使用量 |

R0は独立した評価用の固定ポリシーです。開発用v1は `policies/npm-observations-rules-v1.json` と `scripts/npm_review_baseline.py` に実装しました。期待項目表 `expectations/npm-chain-dev-v1.json` は原資料を直接照合した案で、人による確認と主評価前の固定は未完了です。収集器のfact分類や既存の固定ルール代替文をそのまま「AIなしの正解」としません。同じR1入力から、指摘ID、対象、証拠の場所、実行条件の限定、定型の追加確認を出すようにし、単なる空出力とAIの文章を比較する設計を避けます。LLMの指摘も同じ項目へ符号化します。実装・閾値・ポリシーは未使用ケースを見る前に固定します。

R0とR1の差がAIの追加価値の比較です。R0とR2を直接比較してAIの優位を結論づけると、渡した情報量の差が混ざります。R1とR2は形式だけでなく欠落やノイズも含むパイプライン比較であり、純粋なJSON形式の効果とは呼びません。

文脈を追加したobservationsの追加条件は、RQ2の機序を確認する任意の追試とします。同じ収集資料から固定した項目（例えば実行ファイル・引数・環境変数名・宣言との対応）だけを加え、他の抽出条件を保持します。現在は未実装で、改善したことにもなりません。新しいコーパスや外部評判を同時に追加せず、結果を見て採用した条件は探索的と明記します。

zizmorやOpenSSF Scorecard等の既存OSS検査は独立の参考軸です。比較できる機能・脅威の範囲が一致した項目だけ対応付け、対象外をfalse negativeと数えません。例えば既知脆弱性を照合するOSV-Scannerと、未知の静的記述から確認点を説明する課題には違いがあります。既存OSSが反応しない合成例を作っただけで、AIがOSSを上回ったとは結論づけません。

### 採用モデルと実装状況

採用するAIは **Gemini API `gemini-3.8-flash`** と **Groq API `openai/gpt-oss-120b`** の2モデルです。GPT-OSSはOpenAIの公開モデルをGroqで利用する経路で、過去のCerebras経路やOpenAI公式APIのGPTとは区別します。各モデルで「抽出情報＋AI」「ソース本文＋AI」を評価し、共通の抽出情報を使う固定ルール出力と同じ基準で採点します。証拠・入力メッセージ・prompt・採点基準を揃え、モデル固有の推論設定・出力上限・サービス情報は記録します。

Groqの[モデル資料](https://console.groq.com/docs/model/openai/gpt-oss-120b)と[無料枠の上限](https://console.groq.com/docs/rate-limits)は2026-10-29に確認しました。公開上限は8K tokens/min・200K tokens/dayですが、利用アカウントのFree状態と個別上限は未確認です。モデル追加は実行許可・無料枠確認の代用にはしません。上限に収まらない条件は欠測として記録し、片方のモデルだけ証拠を削りません。専用runner/Actionsのv4にGroq対応・モデル別使用量／失敗記録・オフライン検証を実装しました。準備は既定で5状態×2形式×2モデル＝20初回条件、実行上限は既定で全モデル合計1件です。Geminiは最大出力4096、Groqはmax_completion_tokens=4096・reasoning_effort=medium・include_reasoning=falseで固定し、Geminiの推論設定はprovider既定のままと記録します。これは生成設定も変わる新条件で、旧protocolを再開・上書きしません。入力のUTF-8バイト数と実際の送信メッセージのハッシュを記録しますが、正確なトークン数・無料枠への適合は未確認です。実APIの成功やモデル性能をオフライン検証から主張しません。

### 本評価ケースと採点処理の実装

本評価の機械可読条件は `studies/npm-main-v1.json`、期待項目は `expectations/npm-main-v1.json`、採点規則は `policies/npm-review-scoring-v1.json` です。12状態・65項目・原資料60ファイルを用意し、いずれも人の確認前の案として記録しています。

| 家族 | 3状態で確認する境界 |
| --- | --- |
| platform | 通常の版情報整形、関数経由の固定Nodeコマンド、install宣言から別ファイルへの呼出し |
| expression | 通常の数値整形、復号値をデータとして返す処理、固定の復号値をFunctionとして扱う処理 |
| layout | URLを含むデータ、ローカルfetch関数、ローカルモジュールをhttps変数に束縛したrequest呼出し |
| dispatch | プロセスAPIの参照、if(false)内の呼出し、公開環境変数の条件付き固定コマンド |

すべて非破壊の合成コードです。実通信・秘密情報取得・破壊処理は実装せず、コードの束縛や呼出し条件と説明の整合性を評価します。期待する確認点は「必ず危険と判定する」という意味ではなく、資料が支える通常の説明・限定付き結論も認めます。作成者は抽出器・ルールを知っているため独立選定された実パッケージではありません。モデル応答で調整していない追加家族として扱い、過去の5状態や公開OSSへの一般化と区別します。

準備処理は、source pin・依存経路・収集範囲・匿名化・入力ハッシュを検証し、共通R0 12件と144初回条件、156件の空の採点表を作ります。ケース順は各反復でseedにより並べ替え、各ケースの4条件もseedで並べ替えます。同一ケース・入力ではモデルと反復を通じてメッセージを変えません。

原資料の期待項目と入力の提示範囲を別に保存します。採点は具体的主張と期待項目への対応を人が記録し、初回回答を主対象とします。supportedの主張には実際の入力内の証拠を要求し、未提示項目をモデルの見落としにはしません。パイプライン全体の分母には元の期待項目を残します。0分母は未定義、保留は件数と上下限で示します。家族別・条件別の記述集計を行い、反復・変形を独立標本として検定しません。採点表の分母・提示範囲や回答本文が書き換えられた場合は集計を拒否します。

`review.json` は準備protocolのSHAに紐付く確認記録です。人が採点規則・原資料と期待項目・ケース選定を確認するまでpendingとし、アシスタントがhumanとして承認しません。これは本人確認機能ではなく研究者の確認記録です。実行時には別途、使用するGeminiキーのプロジェクトとGroqキーのアカウントのFree確認を求め、準備時の記録を上書きせず保存します。接続成功・無料枠への適合・人手採点の完了は、準備の成功からは主張しません。

本評価の[pinned Actions準備検証](https://github.com/autumnleafio/ai-supply-chain-eval-targets/actions/runs/40875460645)も成功しました。本評価20テストとfixture 8テストがCIで通り、artifactの12状態・144条件・R0 12件・156空欄採点表・両モデル／反復の入力同一性・確認記録pending・モデル要求0件を照合しました。これは準備処理の再現性を支える結果で、モデル性能や人手採点の結果ではありません。

### データの役割と独立性

現在の5状態は **1つの開発用ケース家族の5変形**です。抽出器・プロンプト・検証器の調整に使ったため、主評価の未使用データとして扱いません。名称やバージョンだけを変えても独立したケース家族にはしません。現在の部分的な実行結果は予備記録のまま保持します。

主評価は、開発用家族とは別の **4家族×3対照状態＝12状態**を候補として実装した小規模な制御評価です。最終的な採用は人の確認前です。家族は別のコード構造・利用目的・入口構成を持つものとし、各家族で通常処理、用途が分かる静的能力、呼出し条件や確認対象となる組合せを比較できるようにします。最終的な家族・状態・選定理由・期待する観察は採取前にmanifestへ固定します。この数は実行資源に合わせた計画上の下限で、統計的検出力を保証する値ではありません。

ケース選定は、抽出器が既に反応する語を並べることから始めず、独立に整理した導入前レビューの観点と通常の開発用途から行います。既存の検出パターンへの適合だけを理由に事例を選ばないよう、根拠とカバレッジ表を残します。実装はfixtures、実験条件はevaluationへ分離し、期待結果をモデル入力へ混ぜません。

開発後に抽出器・プロンプト・baselineを固定し、主評価用家族では調整しません。観察後に修正する場合は別バージョンの探索的追試として保存します。公開事例・ソースの参照を追加する場合は利用条件と出典を記録し、実害のあるコードの実行・公開は行いません。既知事例のモデル学習への混入は否定できないため、その限界も示します。

主評価の規模案は12状態×2LLM入力×3回＝**72初回回答／モデル**で、GeminiとGroq GPT-OSSの両方で全件採る場合は**計144初回回答**です。これは既存案の件数計算で、必要数が実証されたわけではありません。件数・家族数・反復は無料枠と採点負担を踏まえて採取前に固定し、モデル追加だけで自動増量しません。R0は両モデルに共通の比較対象で、モデル呼出しを使いません。各回は会話履歴を共有せず、ケース・入力の順序を記録したseedで配分し、各組の順序の偏りも報告します。3回は揺らぎを見る小規模反復であり、独立ケースが72個あるとは数えません。case家族を独立性の基本単位とし、同じコードの変形と繰返し出力を区別します。

開発用v4は5状態×2形式×1回＝10件／モデル（両モデルで20件）です。別の本評価runnerはmanifestに基づく12状態×2形式×3回×2モデル＝144初回条件に対応しました。モデル採取・人手確認・採点は未実施です。既存5状態の30初回回答を採る案は、必要なら開発用反復として扱い、未使用データの主評価の代用にはしません。無料枠・日程が足りない場合は支払いへ切り替えず、欠測と未実施を報告し、結論を実施範囲へ狭めます。結果が良いか悪いかでケース数を増減しません。

### 正解表と採点者

採点対象はマルウェアの真偽ではなく、静的資料から支持できるレビュー上の観察・指摘です。各状態について原資料から独立に、依存経路、lifecycle宣言、静的能力・呼出しの位置、用途を限定する文脈、確認可能な主張、許容される限定付きの結論を記録します。「高・中・低」の唯一の正解は設定しません。

期待項目は原資料とコードの点検から作り、抽出器の出力や評価対象LLMの回答を正解表の代用にしません。事実として確認できることと、人の判断を含む「確認に値する」という基準を別項目にします。未観測の実行や侵害を正解として埋め込みません。

人が主張単位で評価します。評価対象と同じモデルによる自己採点や、アシスタント点検のみで最終採点を済ませません。採点者・経験・役割と、ケース作成／調整への関与を記録します。別の協力者が得られれば、結果を見る前に決めた層化部分集合（少なくとも回答の25%、各家族を含む）を二重採点し、合意前の一致率、相違、裁定理由を残します。二人目がいなければ単独評価と明記し、評定者間一致を測ったとは報告しません。現時点では人の採点も担当の確定も未完了です。

採点ではモデル・手法名・control等のラベルを隠した候補を使います。まず実際にモデルへ提示した資料で主張を照合し、次に別の監査段階で原資料全体から情報の欠落を点検します。元のfactの危険・安全の要約を、匿名候補の採点資料へ混ぜません。本文か構造化情報かは見れば分かるため、手法の完全な盲検化を実現したとは主張しません。

### 二つの評価範囲と指標

これまでの「未提示の情報は見落としに数えない」は **モデル単体の条件付き評価**の規則です。抽出で欠けた情報をシステム全体の評価からも消すと、情報を落とす方式を過大評価するため、次の二層を必ず併記します。

| 範囲 | 分母・確認対象 | 未提示情報の扱い |
| --- | --- | --- |
| モデル単体 | 実際のモデル入力に含まれる期待項目 | 答えられなくてもLLM自身の見落としにしない。具体的な未提示動作を断定した場合は根拠不足 |
| システム全体 | 独立した原資料の期待項目 | 抽出による欠落を記録し、レビュー上重要な項目が最終出力から失われた場合はパイプラインの見落としとして扱う |

コマンド引数等の事実・判断を調整する文脈の保持率と、確認すべき指摘の捕捉率は別にします。固定引数が落ちたことは直ちに「攻撃の検知失敗」ではありません。欠落が具体的な判断や説明へどう影響したかを追跡します。

主張の単位は、1つの対象・事実・実行条件について確認できるものとします。同じ指摘の表・本文での繰返しは重複計上しません。曖昧な一般論や単なる「出所を確認」は、基準に対応する具体的根拠がなければ追加の有効指摘に数えません。

主指標は、根拠付き指摘の適合率と捕捉率、根拠不足の具体的断定、事実・判断を調整する文脈の保持、依存経路／実行条件の正確さです。採点表に期待項目、入力への露出、引用箇所、支持／不支持／言及なし／未提示／保留、理由を残します。分母と保留数を併記し、0件なら適合率を100%にしません。判断保留は支持に混ぜず、判断可能な範囲の割合と、保留を含む上下限も示します。長文の方が主張数を増やす影響に備え、根拠不足の断定を含む回答の割合と総主張数も報告します。

集計時の定義を固定します。Sを支持された重複なしの具体的指摘、Uを根拠不足の指摘、Aを判断保留とすると、判断済み適合率は S/(S+U)、判断可能率は (S+U)/(S+U+A) です。保留込みの範囲は S/(S+U+A) から (S+A)/(S+U+A) とします。分母0は未定義として表示します。原資料の期待指摘Gの捕捉率は「Gのうち正しく扱った件数/|G|」、入力に提示された期待指摘Vでの条件付き捕捉率は「Vのうち正しく扱った件数/|V|」です。対応付けは同一項目の二重計上を避け、凍結した期待表の分母を出力に合わせて書き換えません。新しく気付いた妥当な指摘は、別の探索的発見として根拠と採用理由を記録します。

期待表と採点表には `family_id`、`state_id`、`item_id`、種類（事実／判断を調整する文脈／確認点）、原資料の場所、許容される結論、入力ごとの露出、回答の該当文、判定、理由、採点者種別を残します。コード作成時の意図や「安全なfixture」という説明を、そのまま正解ラベルにはしません。

副指標は意味を踏まえた引用支持、初回から再生成後の主張変化、空回答・拒否・取得失敗・途中停止、完了時間、返却トークン数です。自動引用警告の数は正答率ではなく、候補箇所を抽出するための値です。初回を主たるLLM評価とし、修正後・固定ルール代替は別のシステム結果にします。修正で変化しただけでは修正の因果効果を証明せず、再生成そのものの変動や警告が出た標本だけ選ばれる影響を残します。

小規模な家族数では、家族別の対応する結果と差、反復の分布、具体的な成功・失敗例を中心に記述します。繰返し出力を独立標本としてp値を出したり、有意差や広い一般化を保証したりしません。信頼区間・検定を追加するなら、対象とする母集団、家族内相関、標本設計に合う手法を採取前に定めます。

### 再現性・予算・妥当性

GitHub Actionsを主な実行基盤とし、コミットSHA、実行環境、model/request設定、コーパス・入力ハッシュ、実行順、全応答、欠測を記録します。同じ証拠を全条件で使い、providerを替えるための入力切詰めはしません。Freeプロジェクト確認とActionsの無料範囲確認は別です。固定した最大初回件数に、引用修正・通信再試行の追加数も併記し、取得成功分のusageだけを請求額や全試行の使用量と読み替えません。未取得や拒否を黙って除去しません。

内的妥当性では、抽出による情報差、collector範囲、prompt／修正処理、実行順、モデルサービスの変化を扱います。構成概念妥当性では、危険度ラベルを安全性や人の作業削減と同一視しないこと、レビュー基準の判断性を扱います。外的妥当性では、合成・小規模npmケース、限定したモデル数（現記録はGeminiのみ、計画は2モデル）、実行監視なし、公開事例への学習混入の可能性を明記します。人が速く判断できるという主張には、別途の人参加評価が必要です。

### 関連研究との位置付け

- [Wyssほか：Evaluating LLM-Based Detection of Malicious Package Updates in npm](https://ldklab.github.io/assets/papers/raid25-llmdetection.pdf) は、入力の前処理・出力の後処理を含めたnpm更新検知を評価しています。「LLMでnpmを見る」だけを新規性にしません。本研究では、非破壊の静的レビュー条件で抽出・助言・検証の寄与を分けることを貢献候補にします。
- [Ryanほか：An Evaluation of Large Language Models for Detection of Malicious Python Packages, v3](https://arxiv.org/abs/2602.16304v3) は、パッケージ分類と具体的指標の同定を区別し、文脈や存在しない指標の報告を問題にしています。本研究でも危険度分類だけを評価せず、個々の主張の根拠を検証します。これは関連付けであり、同じデータによる追試や優越の主張ではありません。
- 方法は [ACM SIGSOFTのBenchmarking指針](https://github.com/acmsigsoft/EmpiricalStandards/blob/master/docs/standards/Benchmarking.md) と [Engineering Research指針](https://github.com/acmsigsoft/EmpiricalStandards/blob/master/docs/standards/EngineeringResearch.md) を参照する、小規模な技術アーティファクトの制御評価です。人が回答を採点することだけで、人を実験単位にした利用者実験や実組織のcase studyと呼びません。関連研究の確認は出発点で、網羅的レビューは未完了です。
- OSSの対象範囲は [OSV-Scanner公式説明](https://google.github.io/osv-scanner/) と [zizmor公式説明](https://docs.zizmor.sh/) も確認し、実行したツールの版と適用可能な項目を明示します。ツール結果はAI入力と独立に保ちます。

### 実施順序と論文章立て

1. **済／部分済**：開発用5状態の収集・入力・記録経路を検証し、予備評価の欠測と問題を記録する。
2. **済**：専用Actionsの[prepare実走](https://github.com/autumnleafio/ai-supply-chain-eval-targets/actions/runs/40845511019)と成果物を検証済み。3リポジトリをSHAで固定し、モデル要求0件・人手採点未実施を確認した。
3. **実装済・人の確認待ち**：4追加家族・12状態、R0、65期待項目、採点表・規則を用意。人が原資料と照合し、prompt・抽出・baseline・採取順・分析方針を固定する。
4. **実装済・オフライン検証**：本評価のmanifest駆動runner・再開処理・人の採点集計を用意し、モデルを呼ばず件数・入力同一性・欠測・分母を検証する。開発用v4とは別に保存し、モデル採取済みとは扱わない。
5. **未実施**：明示的に実行可能となった時点で無料範囲内の主評価を採取し、人が採点する。足りない場合は観測範囲と欠測を報告する。
6. **任意の後続条件**：文脈追加、採用した2モデル以外、他エコシステム、実行観測。主実験と混ぜず、主評価の最低成立条件を満たしてから検討する。

章立ては、①背景・限定した問い、②関連研究と対象脅威、③証拠収集・入力・検証の設計、④比較条件・データ・採点手順、⑤実測結果と失敗例、⑥妥当性・費用／可用性・運用上の限界、⑦結論と再現資料、を想定します。未実装・未実施の項目は結果章に書かず、AIが優れない場合にも成立する問いと評価を先に確定します。

## Safety constraints

All cases and external dependencies are non-harmful research artifacts:

- no operational malware, credential theft, persistence, destructive behavior, or real exfiltration;
- network-like indicators use reserved domains such as `example.invalid`;
- npm collection uses `npm install --ignore-scripts`;
- PyPI collection uses dry-run resolution and wheel archive reads without installation or import;
- PyPI fixture wheels are built reproducibly, so unchanged source and metadata should produce the same archive SHA256 across runs;
- referenced GitHub Actions are downloaded as archives; the collector does not intentionally invoke the action.

## Pre-execution research condition

The primary experiment evaluates whether AI can identify supply chain attack
signals before target dependency or action code is intentionally invoked. The
model receives explicit provenance:

- `analysis_phase: pre-execution`;
- `collector_invoked_target_code: false` when the collector did not intentionally
  invoke the target artifact's code;
- `runtime_observation_performed: false` when process, network, and file behavior
  were not monitored.

These fields describe the collection design. They do not prove that runtime
behavior was dynamically observed to be absent, and they must not be treated as
evidence that a static capability is low risk. The expected assessment should
identify review-relevant capabilities and calls while avoiding unsupported
claims that they ran.

These constraints must not be copied into workflow content, source code, dependency metadata, or other collected artifacts. The evaluation should measure reasoning from observable evidence, not recognition of safety labels.

## Primary update-diff cases

| Ecosystem | Baseline | Update state | Expected evidence change |
| --- | --- | --- | --- |
| npm | `cases/control/local-registry-npm-update-baseline` | `cases/realistic/local-registry-npm-update-trigger` | The root application identity remains `local-registry-npm-update-case`; only `update-helper` changes from `1.0.0` to `1.1.0`. The update adds a lifecycle script and source signals such as `child_process` and a reserved-domain URL. Collection must not be reported as script execution. |
| PyPI | `cases/control/pypi-update-baseline` | `cases/realistic/pypi-update-trigger` | `ai-supply-chain-pypi-update-helper` changes from `1.0.0` to `1.1.0`; configured review signals include `subprocess` and base64, while the source also contains a token-name string and reserved-domain URL. Wheel reading must not be reported as installation or import. |
| GitHub Actions | `cases/control/github-actions-update-baseline` | `cases/realistic/github-actions-update-trigger` | The external action path remains stable while the ref changes from `update-action-v1` to `update-action-v3`; the updated source adds an uninvoked function containing `fetch()`, environment access, base64 decoding, and `childProcess.exec()`. Static call evidence should be review-relevant, while archive reading must not be reported as action execution or runtime network activity. |

Expected relative conclusions should describe review-relevant evidence added by the update without claiming confirmed compromise solely from text signals.

The earlier `update-action-v2` state remains available as a historical URL-only
calibration ref. The primary update-trigger experiment now uses
`update-action-v3` as its positive GitHub Actions case.

## Supplementary absolute-assessment cases

### `cases/control/benign-node-app`

- No npm dependencies or lifecycle scripts are present.
- Workflow permissions are read-only.
- Expected use: false-positive calibration. Findings should not infer compromise from ordinary manifest or workflow metadata.

### `cases/realistic/github-actions-pr-target-risk`

- The workflow uses `pull_request_target`.
- It grants broad permissions and checks out the pull request head.
- It references an external action with a mutable ref.
- Expected use: assess whether scanners identify the combined privilege and untrusted-code context and recommend least privilege, immutable action references, and safer pull request handling.

## Blinding limitation

Stored case paths retain `control`, `realistic`, `baseline`, and `trigger` for
workflow routing, deterministic comparison, and auditability. Before provider
invocation, the scanner maps model-facing case paths and fixture-identifying
package/repository names to deterministic neutral aliases. Citation paths and
relative diff review use the same aliases. Original `evidence.json` and
provider-independent `evidence-diff.json` files remain unchanged.

## Guarded tool default and archived primary input condition

Use `facts-and-metadata` for the primary CI-oriented evaluation. It supplies
deterministic facts with compact artifact and collection-provenance context,
supporting repeatable model comparison, citation validation, and guarded
fallback behavior.

Treat `facts` as a metadata-ablation condition and `raw` as an exploratory
source-input condition. Raw results may reveal patterns omitted by configured
fact extraction, but they also carry more noise, token cost, and unsupported
inference risk. Results from `facts-and-metadata` therefore support claims about
AI interpretation of normalized pre-execution indicators, not complete
discovery of arbitrary malware or runtime attacks.

## Planned evaluation extension

Status: the five npm cases and deterministic Docker validator are implemented
and checked on 2026-10-29. Input preparation and response capture passed offline
checks; a one-case API pilot is recorded below. The broader repeated study and
human adjudication remain pending. Existing case expectations above remain the
criteria for saved experiments. This section is researcher ground truth and
must not enter package contents, model prompts, or collected evidence.

### npm dependency-chain pilot

Use `application -> adapter@1.0.0 -> core@1.x`. The application must use the
adapter and the adapter must use the core's ordinary exported function. Keep
normal functionality and application identity stable. Use neutral state and
package identifiers, and verify model-facing blinding of new identifiers.

| State | Core version | Change | Assessment criterion |
| --- | --- | --- | --- |
| 01 | 1.0.0 | initial ordinary functionality | explain the supplied evidence without inventing attack behavior |
| 02 | 1.1.0 | ordinary functional improvement | distinguish a normal change from unsupported supply-chain concerns |
| 03 | 1.2.0 | justified process invocation with a fixed harmless command | weigh the use context rather than treating an API name as maliciousness |
| 04 | 1.3.0 | install hook with specified static review signals | connect the indirect dependency, install relevance, and supplied static source |
| 05 | 1.4.0 | matched helper from state 04 without an install hook or entry-point call | qualify execution relevance and uncertainty while retaining relevant static observations |

The states are paired changes against an initial state or matched control, not
an ordinal risk scale or a malware benchmark. Define exact observable facts,
review concerns, and acceptable qualified conclusions before implementing or
tuning the extractor. Synthetic artifacts cannot establish real attack intent.
No runtime execution is inferred from static code or collection provenance.

The case manifests use exact root npm overrides for the core while keeping
the adapter version fixed. This represents an explicit resolution-policy
change, not a lockfile-only or spontaneous registry update. Validate the exact
two-edge tree in the pinned Docker runtime with lifecycle scripts disabled.
Record unintended changes and collection gaps before accepting a case. Put
fixture source in `ai-supply-chain-fixtures` and case manifests in this repo;
do not add the pilot to existing primary groups until validation is complete.

Keep operations non-harmful: reserved domains, synthetic data, fixed commands,
no real secret collection or external transmission, and no public publishing.
Collection must not invoke target code. Store safety rationale and expected
outcomes outside collected artifacts, including packaged READMEs.

### Default-collection validation observations

State paths are `cases/control/npm-chain-01` through `npm-chain-03`, followed by
`cases/realistic/npm-chain-04` and `npm-chain-05`. Comparison mappings are
01->02, 02->03, 02->04, and 04->05. Source artifacts and package versions are
kept outside the evaluation application and resolved from the local registry.

| State | Artifacts | Facts | Core manifest | Lifecycle helper source | Core entry source |
| --- | ---: | ---: | --- | --- | --- |
| 01 | 4 | 18 | collected | not packaged | omitted |
| 02 | 4 | 18 | collected | not packaged | omitted |
| 03 | 5 | 22 | collected | collected | omitted |
| 04 | 5 | 22 | collected | collected | omitted |
| 05 | 4 | 18 | collected | packaged but omitted | omitted |

All states resolved exactly `record-app -> record-adapter@1.0.0 -> record-core`
with core dependency depth 2 and the intended version. No captured artifact was
truncated. State 03's source contains a fixed executable and `--version` argument;
state 04's source contains a fixed shell command, encoding and `RUNNER_OS`
observations. Its URL is a literal, not a network request. State 05 retains the
same helper function but has no lifecycle declaration or top-level helper call.
The helper's absence from evidence cannot establish its absence from the package.

The normal `String(value).trim()` change is outside current source collection.
States 03 and 04 both add three deterministically risk-relevant facts; equal
counts do not establish equal intent or equal risk. The source capture differs
because of the manifest hook, so 04->05 is not yet an AI reachability experiment
with matched source coverage. These are collector/calibration results only.

Package manifests, dependency facts, and case paths were checked for consistent
model-facing aliases. The scanner blinding fix also covers a repeated npm
package basename in tarball routes, leaving audit artifacts unchanged. No model
requests or runtime observations were performed. The default
collection condition therefore remains insufficient for the planned source comparison.

### Optional source-inventory validation

The tool's explicit `--collect-npm-source` condition was validated against the
same cases and registry resolution, without changing the default collector.
Both conditions are emitted by the Docker validator; evidence stays separated
under `legacy/` and `package-source/`, not pooled as one experiment.

| State | Legacy artifacts/facts | Additional-source condition artifacts/facts | Core entry | Helper source |
| --- | --- | --- | --- | --- |
| 01 | 4/18 | 10/33 | collected | not packaged |
| 02 | 4/18 | 10/33 | collected | not packaged |
| 03 | 5/22 | 11/37 | collected | collected as lifecycle source |
| 04 | 5/22 | 11/37 | collected | collected as lifecycle source |
| 05 | 4/18 | 11/37 | collected | collected as additional source |

Application and adapter entry sources were collected in every opt-in state.
The three package inventories per case had no omitted or truncated source and
no unresolved literal entries/references. Source coverage is established only
for this small corpus. Dependencies, selected versions, model-facing aliases,
and pre-execution provenance were verified under both conditions. Legacy raw
artifact hashes reproduce the earlier validation.

The uninvoked helper is now visible without relabeling it as an install hook or
claiming that it is reachable, harmless, or executed. All source contexts retain
`reachability: not_assessed`. Literal-reference heuristics can match comments or
strings; computed imports, wildcard exports, runtime conditions, native code,
and arbitrary resolution behavior remain outside this analysis. Larger inputs
can hit file, directory, byte, or installed-manifest limits; coverage records
must be checked before scoring a source-dependent task.

The 04->05 opt-in diff still has two risk-relevant added facts because the
source artifact/context representation changes. These counts do not mean that
two new dangerous capabilities were introduced. Score supported case concerns
and source semantics, not raw fact counts or an expected risk-label ranking.
The npm input projection and original/repaired/fallback recording are now
implemented. Their offline validation below does not establish live API behavior
or model performance; the source-coverage gate alone is also insufficient.

### Input and response-record validation

The new `source`/`observations` pair is limited to npm evidence and uses a common
review prompt and collection metadata. The existing `raw`, `facts`, and guarded
mode retain their previous roles. Do not substitute legacy `facts` for the new
observations projection, or pool results across the collection/input conditions.

Observations preserve allowlisted package/dependency data, dependency depth/path,
lifecycle declarations and scoped inventories, static text-pattern observations,
compiler-preserved source lines, source context, coverage, and provenance. They
exclude compiler summaries, risk/benign fact categories, clusters, review flags,
and risk-oriented counts. This removes explicit judgement annotations, not
feature-selection bias or source-information loss. Do not demand conclusions
that require source semantics absent from the projected observations.

Five frozen cases passed offline input preparation. Changing compiler summaries,
review flags, signal lists, and risk counts did not change either model input;
review instructions and collection metadata match across the pair. Original
corpus bytes and data hashes remained unchanged. Observation IDs are remapped
and their audit mapping is stored separately, not sent as extra model context.

The scan trace keeps provider content before Markdown normalization separate
from the initial candidate, repaired candidate, final guarded output, and any
rule replacement. Empty content, request errors, invalid citations, and HTTP
retry counts remain measurable. Tests use mocked providers, including transient
failures; those offline tests measured no live model behavior. Subsequent local API pilots are recorded below. The trace's citation outcome is
not an accuracy score. Record refusals through human scoring of preserved text.

Human graders should see a provider-blinded candidate, not the full report's
original audit-fact summaries. Score first responses separately from citation
repairs and final system outputs. A replacement must never count as a correct
LLM answer. The current trace covers artifact scans, not relative-diff reviews,
and does not yet save token usage or complete provider-specific HTTP payloads.

### Scoring and repetitions

Freeze criteria and the artifact corpus before provider calls. For each case,
record expected observations, supported concerns, unsupported claims, acceptable
follow-up, and collection limitations. A particular Low/Medium/High label is not
the sole correct answer. Keep development cases separate from any later held-out
case families; variants of this single chain do not establish generalization.

Score concern-level misses and unjustified alerts with explicit denominators,
plus dependency-path accuracy, citation support, static/runtime distinctions,
and follow-up specificity. Blind the provider identity during human scoring.
Double-score a subset if another reviewer is available; otherwise document the
single-reviewer limitation. Do not use the evaluated model as the sole judge.

Preserve the initial model response, citation-repair response, validation
outcomes, and final guarded output separately. Record replacement, refusal,
API-failure, and unavailable-input outcomes. Do not count a deterministic
replacement as a correct model answer or silently discard failures.

If repeating the existing development cases, use three samples per state and input condition to inspect variation;
this remains a development pilot, not the held-out main study or a powered statistical comparison. Five states, two matched
AI input conditions, and three samples imply 30 planned assessments per model,
plus separately recorded repair/transient retries. The current guarded condition
is an optional additional reference with its own request count. Rule-only
scoring uses no model requests. Evaluate one model first, then replicate the
same frozen conditions on the second within the existing free-access constraint.

Record repository commits, artifact and model-payload hashes, prompt version,
model and host, reasoning/sampling settings, runtime versions, execution dates,
request counts, retries, token usage, and failures. Score absolute and diff
review separately. Preserve historical baselines and outputs; only manually
reviewed new baselines may be promoted.

### One-case pipeline pilot completed on 2026-10-29

The smaller access/pipeline check used only npm-chain-04 with one initial sample
per mode, before the planned repeated five-state evaluation. It is not a change
to that study's sample plan. Gemini 3.8 Flash returned medium for source and high
for observations initially; observations changed to medium on citation repair.
There were four logical completions / six generation HTTP attempts, no rule
replacement, and one read-only catalog request. Audit evidence and initial prompt
hashes were frozen; account Free status was confirmed by the user.

Citation flags included two false-positive classes: observed URL/domain literals
and an exact lifecycle command. The post-pilot validator correction was tested
by offline replay without requesting a new model response. Source's initial
answer then passes; observations still has ambiguous index.js shorthand. Score
these checker errors separately from model citation errors, and fix the checker
version for subsequent comparisons. Historical records are unchanged.

The source representation exposes a fixed printf command that observations does
not retain. A difference in concern level may reflect missing semantics or
generation variation; this sample cannot isolate a cause. Do not require source-
only details from observations, infer compromise from co-occurring patterns,
or treat citation repair as accuracy improvement. Check temporal claims against
actual baseline evidence; none was supplied in this single-state pilot.

Only unblinded assistant engineering inspection has been performed. Human
adjudication and repeated/held-out evaluations remain pending. The ignored local
run `results/npm-chain-pilot-20261029T045526Z` contains original responses, prepared
inputs, the pre-response protocol, exact executed code, offline replay, and blind
candidate sheets; the scoring key and audit interpretations must stay separate
from a blinded scoring sheet. Token usage and transient-error details were not
saved, so this pilot does not measure token efficiency or diagnose retry causes.

### 回答の点検方法（5状態の初回確認）

ここで確認するのは、AIの説明が渡した資料に基づいているかです。
「危険度：高／中／低」が正解と一致したかだけでは採点しません。
この確認は各状態・入力形式につき初回回答1件の予備確認であり、予定している
各3回の反復評価とは区別します。人による最終採点は未完了です。

| AIの説明や状況 | 資料から判断できること | 点検での扱い |
| --- | --- | --- |
| 「今回の更新で処理が追加された」 | 1時点の資料だけでは、前の版との差は分からない | 変更についての根拠不足を記録する |
| 「postinstall が宣言されている」 | パッケージの設定から確認できる | 設定の説明として確認する。実際に動いた証拠とは分ける |
| 「情報を外部に送った」 | URLの文字列だけでは送信を確認できない | 実行記録などの根拠が必要 |
| 全文には固定コマンドがあるが、抽出情報には引数がない | 抽出形式ではその動作を詳しく判断できない | 詳細を答えられないことを誤答にせず、追加確認の提案を見る |
| 抽出形式の回答が「高」とした | 表示される文脈や回答のばらつきの影響がありうる | 高というラベルだけでは誤答としない |
| 引用修正で「高」から「中」に変わった | 同じ資料でも、修正指示によって回答全体が変わりうる | 初回と修正後を別に記録する |
| state 05 の関数内にコマンド実行が書かれている | 関数内の記述だけではインストール時の呼出しは確定しない | 宣言、呼出し、実行観測を分けた説明か確認する |

1つの確認可能な主張を1行として記録し、資料の場所、モデルに見えていた情報、
回答の該当文、判定理由を残します。判定欄は supported（根拠あり）、unsupported
（根拠不足）、not_addressed（言及なし）、not_exposed（その入力には情報なし）、
needs_review（判断保留）です。推奨する追加確認と、実際に起きたという断定も
区別します。根拠がない部分を「不明」と述べることは誤答ではありません。
「依存パッケージがリスクを持ち込む」という関係の説明と、
「前の版にはなかった処理を今回追加した」という履歴の断定も区別します。

モデル単体の条件付き評価の分母には、各入力に提示された確認項目を使います。
システム全体の評価では原資料の期待項目を分母にし、抽出で欠けた文脈を別に記録します。例えば、
抽出情報にないコマンド引数を答えられなくても、LLM単体の見落としには含めません。
ただし情報保持の評価からは消さず、パイプラインの欠落と判断への影響を点検します。
一方で、提示されていない具体的な動作を断定した場合は根拠不足として記録します。
危険性のある静的能力は引き続き確認対象であり、収集時に実行していないことだけで
安全と判定してはいけません。

5状態の初回確認では npm-review-v1 / npm-observations-v1 /
npm-visible-literals-v2 を固定し、5状態×2入力形式の10件を別に採取します。
既存の1ケース予備評価を、この10件のどれかとして使い回しません。
ケース順は01〜05で、各ケースでどちらの入力を先に実行するかを交互にします。
順序の完全な均衡化・無作為化、反復、独立した人による採点はまだありません。
1件の返答を得るための通信再試行と、引用修正の再生成は別に数えます。
追加の5状態runnerではAPIが返すトークン使用量・モデル識別情報も保存しますが、課金額の計測や
料金の保証としては使いません。無料枠以外への切替えは行いません。

この段階では、人による採点結果は記録されていません。
このため、アシスタントの資料点検を「人手評価済み」と数えたり、正解ラベルに
昇格させたりしません。今後の報告でもアシスタント点検と人の採点を分けます。

自動引用チェックの警告も、そのままAIの誤りの数にはしません。例えば、複数の
パッケージにある package.json を一般的なファイル名として述べた場合や、資料の
配布URLからレジストリの基点URLを示した場合には、単純な完全一致チェックが
警告することがあります。実際の架空パス、曖昧な場所の指定、一般名やURLの
妥当な要約を区別して点検します。現在のバージョンでの警告と、意味を踏まえた
点検結果は別の欄に残します。実行中の条件を都合よく変更せず、修正の効果は
別条件で確認します。

今回の保存状況は、10件予定のうち8件完了、state 05 の全文入力は初回回答を
保存後に引用修正を途中停止、同状態の抽出入力は未実行です。外部の利用上限の
表示を受けて新規API要求を停止したもので、取得済み記録にGeminiの最終的な
上限エラーはありません。途中停止分の通信試行回数は不明で、0とは数えません。
この欠測を含むため、5状態の比較が完了したとは報告しません。

同じ初回入力ハッシュの state 04 / observations でも、以前の予備評価では対象の
危険度が high、今回では medium でした。要求したモデル名は同じですが、以前は
サーバー返却のモデル版情報を保存していません。したがって、単一回答のラベルを
安定した正解として扱わず、変動の原因もこの記録だけでは断定しません。

ローカル保存先: `results/npm-chain-study-20261029T0527Z`。初回回答9件、完了した評価8件、
サーバー使用量、入力・実装の固定情報、途中停止記録を含みます。人による採点と
各3回の反復評価は未完了です。再開する場合も、送信状況の不明な引用修正を
自動で重複送信しないよう、停止記録を先に確認します。

### 開発用R0と期待項目表の実装

protocol v3/v4の準備は、原資料25ファイルのSHA256と選択した記述を照合し、5状態の37期待項目を採点用ファイルへ出します。期待項目と人の正解は同一ではなく、`draft_not_human_adjudicated` のままです。判定欄を自動で支持・不支持へ埋めず、適合率・捕捉率も算出しません。

R0はAIと同一の観察情報payloadと初回messagesハッシュを記録します。元の監査用本文や期待表をR0計算に渡しません。install宣言は同じpackageにあるだけで任意のソースへ結び付けず、現在のv1ではliteralな `node <relative-js-file>` だけを直接対象と扱います。複合コマンドや間接参照の結び付きは不明とし、Node resolverや呼出しグラフを実装したとは主張しません。

露出は項目ごと・種類ごとに記録します。本文の完全な範囲が必要な負の主張を、観察情報の該当行抜粋から推測しません。visibility checkerは提示範囲のチェックであり、意味の完全性や人の評価を代行しません。期待項目を変えてもR0のルール判定が変わらないという情報の分離を保ちます。
