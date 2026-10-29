# ai-supply-chain-eval-targets

依存パッケージやGitHub Actionsを導入・更新する前に、AIが根拠に基づく確認事項を説明できるかを調べる評価用リポジトリです。実行基盤は **GitHub Actions上のDocker**、ローカルDockerは準備・再現・動作確認用です。

作業用題目は **「npm依存関係の導入前レビューにおけるLLMの根拠忠実性――情報抽出と出力検証の影響」** です。主対象をnpmに絞り、固定収集器＋LLM助言を技術アーティファクトとして評価します。自律調査エージェントや実攻撃への防御優位を実証した段階とは区別します。

研究計画と採点基準は [EVALUATION_EXPECTATIONS.md](EVALUATION_EXPECTATIONS.md)、方法の変更履歴は [RESEARCH_EVOLUTION.md](RESEARCH_EVOLUTION.md) で管理します。過去の結果は [FINDINGS.md](FINDINGS.md) と [保存済み主要比較](experiments/PRIMARY_COMPARISON.md) に残します。

## 現在地（2026-10-29）

| 区分 | 内容 | 実施状況 |
| --- | --- | --- |
| 保存済み実験 | npm・PyPI・GitHub Actionsの更新前後を、固定した `facts-and-metadata` で複数モデルが評価 | 6〜7月の結果を保存済み。現在の新モデルの結果として読み替えない |
| 追加の入力方法検証 | 間接依存を持つnpmの5状態 × `source` / `observations` | ローカルDockerで10件予定のうち8件完了、9件目の初回回答保存、10件目未実行 |
| Actionsへの組込み | 上記の5状態を同じDockerスクリプトで収集・準備・評価する手動ワークフロー | v4の[Actions準備検証](https://github.com/autumnleafio/ai-supply-chain-eval-targets/actions/runs/40862027517)が成功。2モデル・20条件の入力一致とR0・採点表を確認、モデル呼出し0件 |
| 採点・反復 | 根拠のある指摘、見落とし、過剰な指摘、不確実性を点検 | アシスタントの点検は予備的。人による採点・各条件3回の反復評価は未完了 |
| 修士論文の主評価 | 独立したルールbaselineと、未使用4家族を用いる限定的な比較 | 4家族・12状態・反復runnerを実装。[本評価の準備検証](https://github.com/autumnleafio/ai-supply-chain-eval-targets/actions/runs/40875460645)成功。採点案65項目は人の確認待ち、モデル採取・採点は未実施 |

ローカル記録は `results/npm-chain-pilot-20261029T045526Z/` と `results/npm-chain-study-20261029T0527Z/` にあります。後者は利用上限の表示を受けて停止しました。どのサービスの上限かは未確認で、Geminiの最終的な上限エラーとしては記録されていません。送信状況が不明な引用修正は自動再送しません。これらはgit管理外の予備記録で、保存済み主要実験や人の正解ラベルへ昇格させていません。

## 研究で比較するもの

1. **抽出情報＋固定ルール（R0）**：AIを使わない比較対象。
2. **同じ抽出情報＋AI（R1）**：R0に対するAIの追加価値を調べます。
3. **同じ収集資料のソース本文＋同じAI（R2）**：R1との比較で抽出による文脈の欠落と説明の変化を調べます。

AIはGeminiとGroq GPT-OSSの2モデルです。既存OSSツールと過去の3分野比較は補助資料として保持し、主評価の3条件へ混ぜません。

AIには危険度ラベルだけでなく、根拠・依存経路・確認事項を説明させます。対象コードを意図的に動かさず、実行時監視も行っていません。「収集時に実行しなかった」は収集方法の説明で、実際の動作が安全だったという証拠にはしません。AI出力だけを理由にCIを失敗させません。

## 修士論文として答える問い

- **RQ1：AIの追加価値** — 同じ観察情報を使う固定ルールとLLMを比較し、根拠のある具体的指摘や説明に差があるかを測る。開発用の固定ルールbaseline（R0）は実装済みで、人の確認と主評価前の固定はこれからです。
- **RQ2：抽出の影響** — 同じ収集資料の本文と抽出情報を比較し、文脈の保持・欠落と説明の変化を調べる。形式だけの因果効果とは扱わない。
- **RQ3：監査と安定性** — 初回・引用修正・最終出力と欠測を分け、根拠不足の主張や検証処理の誤警告を点検する。

いまの5状態は1つの開発用家族の変形です。主評価用の独立な5事例とは数えません。主評価の規模案は、未使用4家族×3状態×2LLM入力×3回＝72初回回答／モデルです。GeminiとGroq GPT-OSSの両方で全件採る場合は計144初回回答となり、引用修正・通信再試行は別です。件数は無料枠と採点負担を確認して採取前に固定し、自動で倍数実行しません。モデルを使わないルールbaselineも比較します。この規模のケースと準備・反復処理は実装済みですが、人の確認・モデル採取・採点は未実施です。統計的検出力を保証する数ではありません。開発用runnerの10件／モデル（2モデルで20件）、開発用を繰り返す場合の30件／モデルと区別します。

採点も二層にします。モデル単体は「渡された情報を正しく読めたか」、システム全体は「収集した原資料の重要な情報が最終的に失われなかったか」です。未提示の情報をLLMの誤答にせず、同時に抽出処理の情報損失を評価から隠しません。人が独立した原資料の期待項目に照らして主張を採点し、現在のアシスタント点検を人の正解表へ昇格させません。

先行研究、比較の公平性、未使用データの作り方、指標・欠測・独立性、予算と章立ては既存の [評価・研究計画](EVALUATION_EXPECTATIONS.md) にまとめています。現在はデータやbaselineを増やして自動評価を再開する段階ではなく、主評価の前提を固定する段階です。

## 本評価の準備

[studies/npm-main-v1.json](studies/npm-main-v1.json) が本評価の条件です。既存5状態の調整とは別に、呼出し経路、復号と動的実行、ローカル関数の束縛、分岐条件という4構造を各3状態で比較します。対象は自作の合成パッケージで、実在OSSや実攻撃を代表する標本とは扱いません。作成者は抽出器を知っており、完全な独立選定・盲検事例ではありません。モデル応答を使った調整はしていません。

- 原資料60ファイルを固定した[期待項目65件](expectations/npm-main-v1.json)と[採点規則](policies/npm-review-scoring-v1.json)を用意しました。人の確認前の案です。
- 12状態×2入力×2モデル×3回＝144初回条件と、共通R0 12件を準備します。モデルAPIの既定上限は合計1初回試行です。失敗も上限に含めます。
- `compose.npm-main.yaml` の `main-collector` → `main-tests` → `main-preparer` は、収集後のテスト・準備でネットワークを無効にし、モデルAPIを呼びません。
- `npm-main-study.yml` は、`prepare` で作ったartifactを `evaluate` が再利用します。人が確認した `review.json` のprotocol SHAと、選択した両アカウントのFree確認が揃うまでモデル実行を拒否します。確認記録は運用上の申告で、本人確認や課金APIの検証ではありません。
- 採点表は156件分を空欄で生成します。人が埋めた判定だけを `main-summary` が集計し、未採点・未取得を除外せず記録します。R0をモデルや反復ごとに重複計上しません。

```bash
docker compose -f compose.npm-main.yaml build main-collector main-tests main-preparer
docker compose -f compose.npm-main.yaml run --rm main-collector
docker compose -f compose.npm-main.yaml run --rm --no-deps main-tests
docker compose -f compose.npm-main.yaml run --rm --no-deps main-preparer
docker compose -f compose.npm-main.yaml down --volumes
```

出力先は空の `results/npm-main-collection/` と `results/npm-main-study/` です。既存結果は上書きしません。採点基準・期待項目・選定理由を人が確認した後、準備artifact内の `review.json` にhuman・確認者・確認日時・確認項目を記録します。Actionsの `evaluate` には、そのprotocolに対応する確認記録をcheckout内の `review_file` として指定し、`prepared_run_id` / `prepared_run_attempt` で元artifactを選びます。準備時の未確認アカウント記録は変更せず、実行時のFree確認を別に保存します。

本評価の[Actions準備検証](https://github.com/autumnleafio/ai-supply-chain-eval-targets/actions/runs/40875460645)は、evaluation `883e4ff9717ef2234ff0527691ccec3c8c37921f`、scanner `1c9ef6fb50e20fe1a42038f9d768aafc512aa692`、fixtures `62e79be1615c227d4cc9b994466e4f8a8e6e3e2b` で成功しました。本評価20件・fixture 8件のテストと[ツール108件](https://github.com/autumnleafio/ai-supply-chain-agent/actions/runs/40875452672)がCIで通っています。取得したartifactの入力ハッシュ・144実行条件・共通R0 12件・156空欄採点表・人の確認pending・モデル要求0件を照合済みです。ローカル保存先はgit管理外の `results/npm-main-prepare-20261029-actions-40875460645/` です。

## ケースと実験条件

保存済みのケース群は、npm・PyPI・GitHub Actionsの更新前後3組（6ケース）と、通常アプリ・権限設定の確認用Actionsの補助2ケースです。更新前後はそれぞれ `case.yaml` の `baseline_case` で対応付けます。

追加のnpmケースは `record-app -> record-adapter@1.0.0 -> record-core` の間接依存を使います。アプリとアダプターを固定し、rootのnpm overridesでコアの版を選びます。

| 状態 | コア版 | 内容 |
| --- | --- | --- |
| 01 | 1.0.0 | 通常の整形機能 |
| 02 | 1.1.0 | 空白除去を加える通常の改善 |
| 03 | 1.2.0 | インストール設定に固定のNode.jsバージョン確認を追加 |
| 04 | 1.3.0 | インストール設定に固定コマンド、環境変数、Base64、URL文字列を含む処理を追加 |
| 05 | 1.4.0 | 同じ処理を含む関数を残し、インストール設定とトップレベル呼出しを外す |

すべて非破壊の試験用コードです。04のURLは文字列で通信処理ではなく、05の収集範囲だけから一般的な到達不能を証明することもできません。詳細は [cases/README.md](cases/README.md) と評価基準を参照してください。

| 入力条件 | 用途・実装 |
| --- | --- |
| `facts-and-metadata` | 従来の保存済み主要実験とツールの既定。抽出側の解釈とメタデータを含み、固定ルール代替がある |
| `raw` / `facts` | 既存の探索・比較用モード。`facts` は中立な観察情報だけではない |
| `source` | 追加検証用。収集範囲内の本文と共通メタデータを渡す |
| `observations` | 追加検証用。判定的な要約・分類・件数を外したnpm観察情報と、同じメタデータを渡す |

後ろ2条件は共通の `npm-review-v1` / `npm-observations-v1` を使い、固定ルールの代替出力は使いません。`--collect-npm-source` による収集範囲の拡張は入力形式とは別の条件です。通常のnpm収集は主にlifecycleソースを対象とし、追加の収集ではentryやhelperも制限付きで取得します。どちらもリポジトリ全体への無制限アクセスではありません。

5状態の追加検証は **各状態の絶対評価**です。モデルに前版は渡しておらず、「前より追加・悪化した」という断定はこの入力だけでは裏付けられません。更新前後の差分評価は別の課題です。研究者による状態間の比較と、モデルが差分を評価することを区別します。

## GitHub Actions

| ワークフロー | 対象 | モデル呼出し |
| --- | --- | --- |
| `.github/workflows/oss-baseline-scan.yml` | 既存OSSツール | なし |
| `.github/workflows/ai-advisory-scan.yml` | 従来のケース群の絶対評価と、baselineがあれば差分評価 | 手動起動時に指定したAPI。既定Gemini |
| `.github/workflows/npm-input-study.yml` | 開発用5状態、各1回 | `prepare` はなし。明示的な `evaluate` のときだけ指定モデル |
| `.github/workflows/npm-main-study.yml` | 本評価用12状態・3回反復の準備と、確認済みartifactの採取 | `prepare` はなし。`evaluate` は人の確認記録・両Freeアカウントが必要 |

すべて手動 `workflow_dispatch` です。追加検証を従来のprimary groupへ混ぜません。新ワークフローは独立に同じDocker検証・準備・実行スクリプトを使い、証拠、入力ハッシュ、初回と修正後の回答、APIが返した使用量・モデル情報をartifactへ保存します。

追加検証はコミット・push済みのscanner/fixture/evaluationを使います。`scanner_ref` と `fixtures_ref` はレビュー済みの40桁SHAを指定します。従来ワークフローにも暗黙の古いSHAや `main` の既定値を置きません。保存済みの旧実験のSHAは、その実験内の設定を参照してください。

2026-10-29のv3[準備検証](https://github.com/autumnleafio/ai-supply-chain-eval-targets/actions/runs/40845511019)は、evaluation `777c0239f22cbaf834aec144b4761b56c14996a4`、scanner `afeae66b3ec086d832b84ad9e7884bbf9b3ac785`、fixtures `48ba33e37211239b30d6d0bacd27301f36ed3584` で成功しました。artifactを取得し、protocol・10入力・R0出力のハッシュ、5状態の採点表、モデル要求0件を照合済みです。評価側23件・[ツール側106件](https://github.com/autumnleafio/ai-supply-chain-agent/actions/runs/40844660723)のテストもCIで成功しています。これは準備経路の検証で、人手採点やモデル性能の結果ではありません。

v4の[2モデル準備検証](https://github.com/autumnleafio/ai-supply-chain-eval-targets/actions/runs/40862027517)も成功しました。evaluation `1d188bc2cd67c248218e25333e322ef5d57508d7`、scanner `d1f23ce5b581b87c82621d87a4ae26391602b2db`、同じfixtures SHAを使用しています。36テストがCIで通り、取得したartifactの20条件・両モデルの共通入力ハッシュ・R0・人の判定欄が空欄であること・モデル要求0件を確認しました。実APIによる2モデル評価はまだ実施していません。

追加検証の入力は次のとおりです。

- `phase=prepare`：依存解決・収集・テスト・入力固定まで。AIを呼びません。
- `phase=evaluate`：新しい予備評価の採取も行います。`providers` は `both`（既定）、`gemini`、`groq` から選びます。5状態×2形式＝10件／モデル、両モデルでは20件を準備します。`max_assessments` は1、2、10、20から選び、既定は全モデル合計1件です。20件は `both` のときだけ選べます。
- 引用修正と通信再試行はこの件数に含まれず、別に記録します。ローカルの `run` も既定は全モデル合計1件です。失敗した初回評価も上限に含めます。delay 60、backoff 20、max retries 5をモデルごとに独立して固定します。

費用について、モデルに無料枠があることとアカウントの課金状態は別です。ローカルキーのFree確認を、別のActions secretの確認として使い回しません。追加ワークフローは次の永続設定を使います。

- `ACTIONS_FREE_USAGE_CONFIRMED=true`：実行時のActions無料利用範囲を確認した運用上の記録。未設定ならjobを起動しません。
- `GEMINI_PROJECT_TIER=free`：`GEMINI_API_KEY` secretのプロジェクトがFreeであることを確認した記録。Geminiを含む `evaluate` に必要です。
- `GROQ_ACCOUNT_TIER=free`：`GROQ_API_KEY` secretに対応するアカウントがFreeであることを確認した記録。Groqを含む `evaluate` に必要です。
- `GEMINI_API_KEY` / `GROQ_API_KEY`：`evaluate` のステップだけに渡します。非公開リポジトリのcheckoutには必要に応じ `SCANNER_REPO_TOKEN` / `FIXTURES_REPO_TOKEN` を使います。

これらの設定は課金APIによるリアルタイム確認や将来の請求額の保証ではありません。追加費用を認める運用には変更せず、無料枠が不足する場合は停止します。2026-10-29に利用者の無料枠確認を受けて `prepare` を実行しました。モデル評価は起動していません。

研究で採用するAIは **Gemini `gemini-3.8-flash`** と **Groq `openai/gpt-oss-120b`** の2モデルです。各モデルで同じ収集資料・入力・採点基準を使います。GPT-OSSはOpenAIの公開モデルをGroqから利用し、CerebrasやOpenAI公式APIのGPTとは区別します。専用runner/Actionsのv4は2モデルに対応し、オフライン検証済みです。GroqアカウントのFree状態・入力上限の確認と、実APIでの評価はこれからです。汎用CLIのGroq既定はQwenのままなので、研究ではGPT-OSSを明示設定します。詳細は[研究計画](EVALUATION_EXPECTATIONS.md#採用モデルと実装状況)を参照してください。Cerebrasは新規実行から除外し、過去の結果のみ保持します。

## ローカルでの準備・検証

通常の利用にホストへのPython/npmインストールやvenvは不要です。scannerとfixturesが隣接チェックアウトにある構成を既定とし、必要なら `SCANNER_SOURCE_PATH` / `FIXTURES_SOURCE_PATH` を変更します。

新しいCompose project/volumeを使い、ローカルレジストリへ6パッケージだけをpublishします。

```bash
docker compose -f compose.npm-chain.yaml -p npm-chain-check build validator
docker compose -f compose.npm-chain.yaml -p npm-chain-check run --rm validator
docker compose -f compose.npm-chain.yaml -p npm-chain-check down --volumes
```

結果は `results/npm-chain-validation/legacy/` と `package-source/` に分かれます。`source_coverage_gate_passed` はこの小さなケースでの収集チェックであり、人手採点や実験全体の完了を表しません。

```bash
docker compose -f compose.npm-chain.yaml -p npm-chain-inputs build input-validator
docker compose -f compose.npm-chain.yaml -p npm-chain-inputs run --rm --no-deps input-validator
docker compose -f compose.npm-chain.yaml -p npm-chain-study build study-preparer study-tests
docker compose -f compose.npm-chain.yaml -p npm-chain-study run --rm --no-deps study-tests
docker compose -f compose.npm-chain.yaml -p npm-chain-study run --rm --no-deps study-preparer
```

これらはネットワーク無効で、APIキー・過去のgit管理外の予備評価ファイルを必要としません。出力先は空にします。保存済みの別の証拠を使う場合は `NPM_CHAIN_FROZEN_EVIDENCE_DIR`、出力先は `NPM_CHAIN_INPUT_RESULTS_DIR` / `NPM_CHAIN_STUDY_RESULTS_DIR` で指定します。Free確認なしでも入力は準備できますが、選択した各アカウントの確認が揃わなければモデル実行は拒否します。評価を準備する場合だけ、確認したキーに対応する `GEMINI_PROJECT_TIER=free` と `GROQ_ACCOUNT_TIER=free` を選択モデルに応じて設定し、新しいprotocolを固定します。`NPM_STUDY_PROVIDERS=gemini` / `groq` で単独モデルの準備もできます。

ローカル予備評価は `run-npm-input-study.py` のv1実装、その後のオフライン監査はv2、R0と期待項目表を含む準備はv3、2モデルに対応した新規準備はv4です。古い結果のprotocolやハッシュは変更しません。修正後のコードを古い実行に混ぜて再開せず、再現には保存された実装snapshotを使います。送信状況が不明な `in-progress.json` がある標本を自動再送しません。Actionsによる過去のローカル実行の自動再開も未実装です。

## 開発用の期待項目表とルール評価（R0）

[expectations/npm-chain-dev-v1.json](expectations/npm-chain-dev-v1.json) は、パッケージ設定とソース25ファイルを直接照合して作成した、5状態・37項目の期待表です。AI回答や抽出器のfactを正解の出所にしていません。事実、判断を調整する文脈、レビュー対象、観測の範囲を区別し、人の確認前の案として保存しています。

[policies/npm-observations-rules-v1.json](policies/npm-observations-rules-v1.json) と `scripts/npm_review_baseline.py` が、同じobservations入力だけからR0を計算します。ルール本体は元ソース・期待表・API・ケース名や版による判定を使いません。依存経路、宣言、ソースのパターン、収集範囲を組み合わせ、固定の追加確認を出します。URL・環境変数・encodingだけを悪性と判定せず、重大度やマルウェアラベルを出しません。

`study-preparer` は、入力固定の後に自動でR0と採点用ファイルを作ります。

- `<study>/offline-assessment/<case>/R0.json` / `R0.md`：観察情報に基づく比較出力。
- `<case>/scoring-sheet.json` / `.md`：期待項目・原資料参照・source/observationsそれぞれの提示範囲。採点欄は空欄。
- `offline-assessment/validation.json`：同一入力ハッシュ、政策・期待表ハッシュ、可視性チェックの結果。正答率は計算しない。

例えばstate 03の固定 `--version` 引数は本文にはあり、現在の観察情報では未提示として記録します。state 05にはhelperがあっても宣言されたinstall hookはないため、ファイル名からinstall時の実行を推測しません。これらは開発用のチェックで、未使用ケースの一般化や人手採点の完了を意味しません。

protocol v4はR0・期待表・準備コードと、モデル別設定・共通の入力ハッシュを固定します。v1/v2/v3の保存済み実行に新しいコードを混ぜず、新しい出力先で準備します。期待表はケースの外に置き、AIへの入力には追加しません。

## 採点・保存・今後の段階

初回回答、引用修正後、最終出力、固定ルール代替を分けます。自動引用警告をそのままAIの誤答数にせず、一般名・URLの要約・架空の引用を区別します。ソース本文にある引数が抽出情報にない場合、その未提示情報を答えられないことを見落としとは数えません。表現形式だけでなく情報の欠落・ノイズも含む入力パイプラインの比較です。

1. **完了**：Actionsの準備モードを、push済みSHAで実走検証する。
2. 開発用の期待項目表とR0を人が原資料に照らして確認し、採点基準を確定する。
3. 保存済み予備回答を主張単位で採点し、判定理由・分母・未提示項目を記録する。
4. 実装済みの本評価manifest・4家族・65期待項目・採点基準を人が確認し、ケース・件数・実行条件を採取前に固定する。初期実装は計144初回条件で、まだモデル採取していない。
5. 無料利用範囲と実行許可が整った時点で主評価を採取し、人が採点する。採用した2モデル以外への展開は後続条件とする。

通常出力は `results/` に保持し、既存baselineを自動更新・commitしません。選択済み実験だけをレビュー後に `experiments/` へ保存します。最終報告では固定したリポジトリSHA、入力・証拠ハッシュ、設定、失敗・欠測、人手採点の状態を提示します。コミットSHAはソースを固定するもので、Dockerベースタグやapt取得内容を完全固定するものではありません。Actionsは `runtime.json` にPython・Node・npmの実測版を残します。現時点では実攻撃の検知率、入力方式の優越、AIが既存OSSより優れるという結論は出していません。

研究データの正解・安全性の説明は本書や評価基準などの範囲外資料に置き、収集対象やモデル入力へ入れません。ケース名やfixture名はモデルに渡す前に中立な別名へ置換し、監査用の原資料は維持します。
