# 相場：お金を入れるテストの大きさ・当たりの基準・増やし方・やめ方・手元に残す月数

`principles/test-then-scale.md` から読む。ここの数字は他社の公開情報で、相談者の基準ではない。使うときは出典と日付を添え、「他社の相場」として伝える。相談者自身の粗利・継続月数・手元資金で計算し直してから判断に使う。

- 調べた日：2026-12-04（出典ページを読んだ日）。数字は出典ページの本文で確かめたもの。出典に数字が無いものは「非公開」「記載なし」と書いた。
- 種類：公式＝各社の公式ページ・規約、調査＝サーベイ・レポート、記事＝ブログ・解説。
- 古くなる数字なので、1 年を過ぎたら出典を読み直す。
- 言葉：LTV＝顧客 1 件から得る粗利の合計。CAC＝顧客 1 件を取るのにかかる獲得費。

## テストの大きさと期間

- Google：実験は最低 4〜6 週間（コンバージョンまでの遅れが長ければもっと）。新しいキャンペーンは最初の 15〜30 件が集まるまで目標を置かず、件数の最大化などでデータを集める（[Experiments FAQs](https://support.google.com/google-ads/answer/13826584?hl=en)、公式・日付不明）。
- Google：学習ステータスは最長 7 日。評価は「2 コンバージョンサイクルか 2 週間の長いほう」が過ぎてから（[学習期間](https://support.google.com/google-ads/answer/13020501)、公式・日付不明）。
- Meta：学習期間を抜けるには、最後の大きな編集から 7 日以内に約 50 件の最適化イベントが目安。週 50 件未満の広告セットは購入単価が約 28% 高い（Meta の 2026-10-21 の発言を [PPC Land](https://ppc.land/meta-says-ad-sets-under-50-weekly-conversions-cost-28-more-per-purchase/) が報道、2026-10-25。Meta のヘルプ本体は読めず、一次情報は未確認）。
- GrowthSpree：B2B SaaS の検証の下限は月約 3,000 ドル（1 テスト 1 日 100〜150 ドル）を 60 日以上。最初の 2 週間は獲得単価が 20〜40% 高いので、20〜30% 上乗せして見込む。必要な日予算＝目標獲得単価×50÷7（[GrowthSpree](https://www.growthspreeofficial.com/blogs/meta-ads-budget-b2b-saas-2026)、記事・代理店、2026-10-18）。
- eChai Ventures（Julian Shapiro・『Traction』を引用）：判断には 1 チャネルあたり数百件のコンバージョンが要る。「週末に 50 ドル」では小さすぎる。予算・仮説・撤退か拡大の判断日はテスト前に決める。十分なテストができない予算なら、そのチャネルはまだ早い（[eChai Ventures](https://echai.ventures/startingup/paid-acquisition/how-much-budget-do-i-need-to-test-a-paid-channel-properly)、記事・日付不明）。

## 当たりの基準

- David Skok：LTV＞CAC×3、かつ回収 12 ヶ月以内なら「アクセルを踏む」。回収が 12 ヶ月を超えると収益性が弱い。優れた会社は 5〜7 ヶ月で回収する（[SaaS Metrics 2.0](https://www.forentrepreneurs.com/saas-metrics-2/)、記事・VC、2013-01-16・更新 2026-06-18）。
- Bessemer：LTV/CAC が 3 倍以上なら獲得に投資、大きく下回るなら実験を続ける。1 倍が黒字化点。回収の目安は SMB 12 ヶ月未満、ミッドマーケット 18 ヶ月未満、エンタープライズ 24 ヶ月未満。ARR 1〜10M ドルの投資先の平均は 15 ヶ月（[Bessemer](https://www.bvp.com/atlas/scaling-to-100-million)、調査、2021-09-21）。
- a16z：LTV:CAC が 2 倍だと長期の営業利益率は粗利の約 16%、3 倍で約 33%、5 倍で約 46%（[a16z](https://a16z.com/why-do-investors-care-so-much-about-ltvcac/)、記事・VC、2023-08-22）。
- GrowthSpree：増やすのは、獲得単価が目標の ±15〜20% に約 7 日とどまってから。かつ LTV:CAC 3:1 以上・回収 12 ヶ月未満のときだけ（[GrowthSpree](https://www.growthspreeofficial.com/blogs/meta-ads-budget-b2b-saas-2026)）。
- ベーシック：広告経由のコンバージョンから商談への転換率は約 15% を KPI の参考として示す（[BtoBマーケ調査2025 広告運用編](https://ferret-one.com/__/download/686ba8bc5e684704d177b11f/)、調査・2025、PDF）。

## 当たった後の増やし方

- Google：日予算を変えても学習期間に戻らず、履歴もリセットされない。目標 CPA などの目標は 1 コンバージョンサイクルの中で何度も変えない（[学習期間](https://support.google.com/google-ads/answer/13020501)、[SMB 向けベストプラクティス](https://support.google.com/google-ads/answer/18864413)、公式・日付不明）。
- Google：1 日の消化は平均日予算の最大 2 倍、月の上限は日予算×30.4（[平均日予算](https://support.google.com/google-ads/answer/6385083?hl=en)、公式・日付不明）。
- Search Ads 360：目標の変更幅に上限はないが、大きく変えるとブレが増える。数回に分けて少しずつ変え、毎回 2〜3 コンバージョン遅延サイクル待つ（[ヘルプ](https://support.google.com/sa360/answer/14507821)、公式・日付不明）。
- Meta：大きな予算・入札の変更は学習期間をやり直させる。どこからが大きいかの数字を Meta は出していない（[PPC Land](https://ppc.land/learning-phase/)、Meta ヘルプの要約、2026-09-23、一次情報は未確認）。
- GrowthSpree：日予算を 3〜7 日ごとに約 20% ずつ上げる。一度に 50〜100% 上げると学習に戻る。Meta の公式ルールではなく代理店の慣行（[GrowthSpree](https://www.growthspreeofficial.com/blogs/meta-ads-budget-b2b-saas-2026)）。
- Jon Loomer：以前は学習のやり直しを避けるため 20%・10%・5% の増額が「安全」とされた。今の Meta はもっと寛容だと述べるが公式の出典はない。予算を倍にしても成果は倍にならず、単価が上がる（[Jon Loomer](https://www.jonloomer.com/qvt/scaling/)、記事・日付不明）。

## やめる条件

- Bessemer：CAC が LTV を上回ったら獲得をやめる。3 倍を大きく下回るなら拡大せず実験を続ける（[Bessemer](https://www.bvp.com/atlas/scaling-to-100-million)）。
- GrowthSpree：LTV:CAC が 2:1 未満はおそらく赤字。予算では悪い数字は直らないので、価格・オファー・狙う相手を先に直す。明示的な停止のしきい値はない（[GrowthSpree](https://www.growthspreeofficial.com/blogs/meta-ads-budget-b2b-saas-2026)）。
- eChai Ventures：撤退か拡大の判断日をテスト前に決めておく（[eChai Ventures](https://echai.ventures/startingup/paid-acquisition/how-much-budget-do-i-need-to-test-a-paid-channel-properly)）。
- Google：判断は「2 コンバージョンサイクルか 2 週間の長いほう」が過ぎてから。それより早い判断はブレを拾う（[学習期間](https://support.google.com/google-ads/answer/13020501)）。

## 広告・営業にかける額の相場

| 出典 | 数字 | 種類・日付 |
| --- | --- | --- |
| [SaaS Capital](https://saas-capital.com/blog-posts/spending-benchmarks-for-private-b2b-saas-companies)（非上場 B2B SaaS 1,000 社超） | 年間継続売上（ARR）に対する中央値：営業 15%、マーケ 8%。ARR 300 万〜500 万ドル帯は営業 12%・マーケ 8%。外部資金を入れた会社は自己資金の会社より営業で約 70%、マーケで約 100% 多く使う | 調査・2026-06-10（調査は 2026 年 3 月まで） |
| [Benchmarkit 2025](https://www.hibob.com/wp-content/uploads/2025-SaaS-Performance-Metrics-Benchmarks.pdf)（583 社） | 営業・マーケ費の売上比の中央値 37%（VC 出資 45%、PE 出資 33%）。新規 ARR 1 ドルを取るのに営業・マーケ費 2.00 ドル（下位 25% は 2.82 ドル） | 調査・2025 年版（2024 年データ、公開日の記載なし） |
| [KeyBanc 2026 調査の SaaStr 要約](https://saastr.com/keybancs-2026-ai-x-software-survey-24-growth-only-6-at-the-rule-of-40-and-43-of-vendors-watching-customers-vibe-code-their-product)（81 社） | 獲得費の回収期間の中央値（計画）は 21→19→17 ヶ月 | 記事（調査の二次紹介）・2026-11-19（調査は 2026 年 7〜9 月） |
| [Business Insider Japan](https://www.businessinsider.jp/article/231364/)（シバタナオキ氏、国内上場 SaaS） | LTV/CAC：ラクス 5.8、チャットワーク・スマレジ 5 以上、freee・ヤプリ 1〜2（3 以上が望ましいとする）。回収：ラクス 12.3 ヶ月、プレイド 24 ヶ月、ヤプリ 65 ヶ月 | 記事・2021-03-17（2021 年 2 月末時点の決算） |
| [ベーシック BtoBマーケ調査2025 広告運用編](https://ferret-one.com/__/download/686ba8bc5e684704d177b11f/)（n=330） | BtoB 企業の年間広告予算：100 万円未満 10.3%、100〜300 万円 13.3%、300〜500 万円 20.6%、500〜1,000 万円 24.2%、1,000 万円以上 23.9%。45.8% が獲得単価の高騰を課題に挙げる | 調査・2025（調査 2025-04-16〜17、PDF） |

## 手元に残す月数（広告をどこで止めるかの線を決めるとき）

| 出典 | 目安 | 種類・日付 |
| --- | --- | --- |
| [J-Net21（中小機構）](https://j-net21.smrj.go.jp/solution/handbook/finance/cash-position.html) | 最低でも月商の 1〜2 ヶ月分、できれば 3 ヶ月分 | 公式（公的機関）・2023-02-22 |
| [マネーフォワード会社設立（税理士 竹端美紀 監修）](https://biz.moneyforward.com/establish/basic/77424/) | 運転資金は 3〜6 ヶ月分、計画上は 6 ヶ月分が望ましい。日本政策金融公庫の融資で得られるのは一般に 2〜3 ヶ月分 | 記事・2025-08-19 |
| [創業手帳（元銀行員への取材）](https://sogyotecho.jp/cash-on-hand/) | 危機に気づいてから融資実行まで 1〜2 ヶ月かかるので、概ね 2 ヶ月しのげる額が目安。「月商 3 ヶ月分」は業種差が大きく一律には危険。月商 0.5 ヶ月で回す例もある | 記事・公開 2020-07-27、更新 2021-05-06 |
| [CRV](https://www.crv.com/content/startup-runway)（米 VC） | 調達直後は 18〜24 ヶ月（今は 24 ヶ月が安全）。次の調達は残り 12〜18 ヶ月で始め、6 ヶ月を切る前に。調達自体に 3〜6 ヶ月かかる | 記事・2026-08-18 |
| [J.P. Morgan](https://jpmorgan.com/commercial-banking/insights/does-your-startup-have-enough-runway-to-survive)（商業銀行部門） | 調達環境が厳しい今は 24〜36 ヶ月（従来は 18〜24 ヶ月）。6 ヶ月未満は投資家から厳しく見られる | 記事・2024-12-03 |
| [Carta](https://carta.com/data/linkedin-startup-runway-18-24-months-not-enough/) | ラウンド間隔の平均はシード→A 2 年超、A→B 844 日、B→C 1,090 日で、1 年で 20〜30% 長くなった。「18〜24 ヶ月で足りるか→たぶん足りない」 | 調査・2023-10-27 |

## 読み方（出典の数字ではなく、出典どうしを並べた推論）

- 当たりを判定できる最小単位は、学習が回る量（Meta 週約 50 件、Google 最初 15〜30 件）と評価期間（2〜6 週間）で決まる。B2B の契約では件数が足りないことが多いので、テストは無料登録・トライアルなど手前のイベントで回す。
- 当たりの基準は出典間でほぼ一致する（LTV/CAC 3 倍以上、回収期間内）。顧客が平均で続く月数が 12 ヶ月より短い会社では、「回収 12 ヶ月」をそのまま使わず、続く月数より短く回収できることを条件にする。
- 増やし方：Google は予算変更で学習に戻らないと公式に書いている。Meta は大きな変更で戻るが幅は非公開。一気に倍にしないのは共通。
- やめ方：判断日と最低件数を先に決める。予算上限・撤退条件への到達、計測不良、申込先の障害では判断日前でも一時停止を優先する。通常時は判断日に基準を満たすかを確認する。
- 売上比は「外部資金なしの小さい会社ほど低く、VC 出資は高い」。VC 出資の 45% は赤字を許して伸ばす前提の数字。
- 手元資金の目安は 2 系統ある。日本の中小企業向けは「月商 1〜3 ヶ月」（融資をすぐ受けられる前提）、VC 出資のスタートアップ向けは「18〜24 ヶ月、今は 24 ヶ月以上」（次の調達まで生き延びる前提）。調達しない会社には後者の論理は当てはまらず、前者は創業期には緩いことがある。「残り 6 ヶ月を切ったら危険」は CRV・J.P. Morgan に共通するので、広告を止める線を固定費の何ヶ月分で置くかを先に決めておく。

## 見つからなかったこと・確かめられなかったこと

- Meta のヘルプ本体（学習期間・大きな編集の定義）は読めなかった。7 日で約 50 件、週 50 件未満で約 28% 高い、は報道経由。
- Meta の公式文書に「予算は◯%ずつ上げる」という数字は見当たらない。+20% は代理店・実務家の慣行。
- Reforge のテスト予算・しきい値は会員限定で読めなかった。国内 VC のテスト→拡大の数値の目安は見つからなかった。
- ARR 100 万ドル未満だけの営業・マーケ比率や回収期間は、Benchmarkit・SaaS Capital の本文に無かった。
- 日本政策金融公庫・中小企業庁が「月商（または固定費）の◯ヶ月分」と明示した公式の数字は見つからなかった（J-Net21 の「月商 1〜3 ヶ月」が最も近い）。
