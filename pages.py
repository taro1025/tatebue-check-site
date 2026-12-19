# -*- coding: utf-8 -*-
"""ページの中身。(言語, ファイル, title, description, 本文)。"""
MAIL = "rintaro.sakino@process-craft-ai.com"
EULA = "https://www.apple.com/legal/internet-services/itunes/dev/stdeula/"
APP_STORE = "https://apps.apple.com/jp/app/id6842748142"

JA_INDEX = f"""  <p class="lead">ピーッと裏返った。かすれた。違う音が出た。リコーダーの音が外れたとき、たてぶえチェックは「なぜ外れたか」を言い当てます。</p>
  <p><a class="store" href="{APP_STORE}">App Store でダウンロード</a></p>
  <section><h2>どの穴がすき間か、図で光らせる</h2>
  <p>出た音を聞き分けて、ふさぎ切れていない穴を図の上で示します。息が強すぎて裏返ったときは「そっと吹いて」、弱くてかすれたときは「まっすぐ吹いて」と返します。</p></section>
  <section><h2>学校で習う順に、1音ずつはなまる</h2>
  <p>ソプラノはシ・ラ・ソから、アルトは中学校の順で。3回続けて合えば合格です。</p></section>
  <section><h2>テスト本番の練習</h2>
  <p>曲を止めずに1回だけ通して吹くと、小節ごとの○と△、直す所を3つ返します。楽譜が分からないおうちの方も、横で読めば何を直せばいいか分かります。</p></section>
  <section><h2>テストの曲を自分で入れられる</h2>
  <p>ドレミを並べるだけで、授業で習っている曲を練習に足せます。</p></section>
  <section><h2>音は外に出しません</h2>
  <p>吹いた音はこの iPhone の中で聞き分けるだけです。録音は残さず、どこにも送りません。アカウントも広告もありません。</p></section>
  <section class="price"><h2>料金</h2>
  <p>シ・ラ・ソと練習曲2曲は無料。全部の音と曲、テスト本番の回数制限なし、きょうだいの切り替えは、1回の購入（1,200円）でずっと使えます。サブスクではありません。</p>
  <p>iPhone 専用（iOS 18 以上）。</p></section>
"""

EN_INDEX = f"""  <p class="lead">When a recorder note squeaks, goes breathy or comes out wrong, Tatebue tells you why.</p>
  <p><a class="store" href="{APP_STORE.replace('/jp/', '/us/')}">Download on the App Store</a></p>
  <section><h2>Finds the leaking hole</h2>
  <p>It listens to the note you played and lights up the hole that isn't fully covered. Blowing too hard? It says so.</p></section>
  <section><h2>One note at a time</h2>
  <p>In the order schools teach — B, A, G first. Three in a row and the note is passed.</p></section>
  <section><h2>Test run</h2>
  <p>Play the whole piece once without stopping, then see each bar marked and the three things to fix.</p></section>
  <section><h2>Add your class piece</h2><p>Type in the piece by its note names.</p></section>
  <section><h2>Sound stays on your iPhone</h2><p>No recording, no account, no ads.</p></section>
  <section class="price"><h2>Price</h2>
  <p>B, A, G and two practice pieces are free. Everything else is a one-time purchase. Not a subscription.</p>
  <p>iPhone only (iOS 18 or later).</p></section>
"""

JA_SUPPORT = f"""  <section><h2>お問い合わせ</h2>
  <p>不具合・ご要望・購入については、メールでお知らせください。3営業日以内にお返事します。</p>
  <p><a href="mailto:{MAIL}">{MAIL}</a></p></section>
  <section><h2>よくある質問</h2>
  <h3>音を聞いてくれません</h3>
  <p>設定アプリ →「たてぶえチェック」で、マイクがオンになっているかを確かめてください。リコーダーと iPhone は 30〜50cm ほど離すと、よく聞き取れます。</p>
  <h3>合っているはずなのに「少し高め」「少し低め」と出ます</h3>
  <p>リコーダーは息の強さで音の高さが変わります。同じ強さで、まっすぐ吹くと合いやすくなります。</p>
  <h3>ジャーマン式とバロック式が分かりません</h3>
  <p>リコーダーの裏の下のほうに「G」（ジャーマン式）か「B」（バロック式）と刻んであります。ちがうのはファの指だけです。設定でいつでも変えられます。</p>
  <h3>購入を別の iPhone で使いたい</h3>
  <p>同じ Apple アカウントで、設定 →「購入を復元」を押してください。ファミリー共有にも対応しています。</p>
  <h3>返金したい</h3>
  <p>App Store の購入の返金は Apple が受け付けています。<a href="https://reportaproblem.apple.com/">reportaproblem.apple.com</a> からお申し込みください。</p></section>
"""

EN_SUPPORT = f"""  <section><h2>Contact</h2>
  <p>For bugs, requests or purchase questions, email us. We reply within three business days.</p>
  <p><a href="mailto:{MAIL}">{MAIL}</a></p></section>
  <section><h2>FAQ</h2>
  <h3>It doesn't hear me</h3>
  <p>Open Settings → Tatebue and make sure Microphone is on. Hold the iPhone about 30–50 cm from the recorder.</p>
  <h3>It says "a little sharp" or "a little flat"</h3>
  <p>A recorder's pitch changes with breath pressure. Blow steadily and straight.</p>
  <h3>German or Baroque?</h3>
  <p>Look near the bottom on the back: "G" is German, "B" is Baroque. Only the F fingering differs. You can change it any time in Settings.</p>
  <h3>Use my purchase on another iPhone</h3>
  <p>Sign in with the same Apple Account and tap Settings → Restore Purchase. Family Sharing is supported.</p>
  <h3>Refunds</h3>
  <p>Apple handles App Store refunds at <a href="https://reportaproblem.apple.com/">reportaproblem.apple.com</a>.</p></section>
"""

JA_PRIVACY = f"""  <section><h2>プライバシーポリシー</h2>
  <p>Process Craft AI（以下「私たち」）は、iPhone アプリ「たてぶえチェック」（以下「本アプリ」）での情報の扱いを次のとおり定めます。</p>
  <h3>集める情報</h3>
  <p>私たちは、本アプリの利用者から個人情報を集めません。本アプリにはアカウント・分析・広告の仕組みがなく、私たちのサーバーへ情報を送ることもありません。</p>
  <h3>マイクの音</h3>
  <p>本アプリは、吹いたリコーダーの音の高さを聞き分けるためにマイクを使います。音はその場で iPhone の中で計算するだけで、録音・保存・送信をしません。</p>
  <h3>iPhone の中に残る情報</h3>
  <p>呼び名（任意）、リコーダーの種類、合格した音、テスト本番の結果、自分で入れた曲は、iPhone の中にだけ保存します。アプリを削除すると消えます。</p>
  <h3>購入</h3>
  <p>購入は Apple の App Store で行われます。支払いの情報を私たちが受け取ることはありません。</p>
  <h3>子どもの利用</h3>
  <p>本アプリは子どもが使うことを想定しています。上のとおり、子どもの情報を集めることはありません。購入の画面の前には、おうちの方の確認を置いています。</p>
  <h3>お問い合わせ</h3>
  <p><a href="mailto:{MAIL}">{MAIL}</a></p>
  <p>制定日: 2026年11月16日</p></section>
"""

EN_PRIVACY = f"""  <section><h2>Privacy Policy</h2>
  <p>This policy explains how Process Craft AI ("we") handles information in the iPhone app Tatebue (the "App").</p>
  <h3>What we collect</h3>
  <p>We do not collect personal information. The App has no accounts, analytics or ads, and sends nothing to our servers.</p>
  <h3>Microphone</h3>
  <p>The App uses the microphone to hear the pitch of the recorder. Sound is processed on the iPhone in real time and is never recorded, stored or sent.</p>
  <h3>Data kept on your iPhone</h3>
  <p>An optional nickname, recorder type, passed notes, test results and pieces you add are stored only on your iPhone and are removed when you delete the App.</p>
  <h3>Purchases</h3>
  <p>Purchases are handled by Apple's App Store. We never receive payment details.</p>
  <h3>Children</h3>
  <p>The App is made to be used by children. As stated above, we collect no information about them. A parent check is shown before any purchase screen.</p>
  <h3>Contact</h3>
  <p><a href="mailto:{MAIL}">{MAIL}</a></p>
  <p>Effective: November 16, 2026</p></section>
"""

JA_TERMS = f"""  <section><h2>利用規約</h2>
  <p>この規約は、Process Craft AI が提供する iPhone アプリ「たてぶえチェック」（以下「本アプリ」）の利用条件を定めます。本アプリを使うことで、この規約と <a href="{EULA}">Apple の標準使用許諾契約（EULA）</a> に同意したものとみなします。</p>
  <h3>購入</h3>
  <p>「全部入り」は1回だけの買い切りです。自動で更新・請求されることはありません。購入は同じ Apple アカウントの端末で復元でき、ファミリー共有に対応します。</p>
  <h3>判定について</h3>
  <p>本アプリの判定は、音の高さと響きから推定したものです。周りの音・リコーダーの状態・端末によって外れることがあります。学校の成績や評価を保証するものではありません。</p>
  <h3>収録曲</h3>
  <p>収録曲は、書き下ろしの練習曲と、作曲者の分からない民謡または著作権の保護期間が終わった曲の旋律です。</p>
  <h3>禁止事項</h3>
  <p>本アプリの複製・改変・再配布、仕組みの解析、法令に反する使い方を禁じます。</p>
  <h3>免責</h3>
  <p>本アプリの利用で生じた損害について、私たちに故意または重大な過失がある場合を除き、責任を負いません。</p>
  <h3>変更</h3>
  <p>この規約は必要に応じて変更し、このページでお知らせします。</p>
  <h3>お問い合わせ</h3>
  <p><a href="mailto:{MAIL}">{MAIL}</a></p>
  <p>制定日: 2026年11月16日</p></section>
"""

EN_TERMS = f"""  <section><h2>Terms of Use</h2>
  <p>These terms govern the iPhone app Tatebue (the "App") provided by Process Craft AI. By using the App you agree to these terms and to <a href="{EULA}">Apple's Standard License Agreement (EULA)</a>.</p>
  <h3>Purchase</h3>
  <p>The full version is a one-time purchase. Nothing renews or is charged again. It can be restored on devices using the same Apple Account and supports Family Sharing.</p>
  <h3>About the feedback</h3>
  <p>The App's feedback is estimated from pitch and tone. Background noise, the instrument's condition or the device may cause errors. It does not guarantee any school grade.</p>
  <h3>Included pieces</h3>
  <p>Included pieces are original practice pieces and melodies of traditional songs or works whose copyright has expired.</p>
  <h3>Prohibited</h3>
  <p>Copying, modifying, redistributing or reverse engineering the App, and any unlawful use.</p>
  <h3>Disclaimer</h3>
  <p>We are not liable for damages arising from use of the App, except in cases of intent or gross negligence.</p>
  <h3>Changes</h3>
  <p>We may update these terms and will post changes on this page.</p>
  <h3>Contact</h3>
  <p><a href="mailto:{MAIL}">{MAIL}</a></p>
  <p>Effective: November 16, 2026</p></section>
"""

PAGES = [
    ("ja", "index.html", "たてぶえチェック｜リコーダーのテスト練習", "吹いたリコーダーの音から、どの穴がすき間か・息が強すぎたかまで言い当てる iPhone アプリ。学校で習う順に1音ずつ合格し、テスト本番の練習で直す所を3つ返します。", JA_INDEX),
    ("ja", "support.html", "たてぶえチェック｜サポート", "たてぶえチェックのよくある質問とお問い合わせ先。", JA_SUPPORT),
    ("ja", "privacy.html", "たてぶえチェック｜プライバシーポリシー", "たてぶえチェックは個人情報を集めません。マイクの音は iPhone の中で聞き分けるだけで、録音は残さず、どこにも送りません。", JA_PRIVACY),
    ("ja", "terms.html", "たてぶえチェック｜利用規約", "たてぶえチェックの利用規約。", JA_TERMS),
    ("en", "index.html", "Tatebue | Recorder Test Prep", "Tatebue listens to your recorder and tells you which hole is leaking or whether you blew too hard. Pass notes one by one and do a full test run.", EN_INDEX),
    ("en", "support.html", "Tatebue | Support", "FAQ and contact for Tatebue.", EN_SUPPORT),
    ("en", "privacy.html", "Tatebue | Privacy Policy", "Tatebue collects no personal information. Sound is analyzed on your iPhone and never recorded or sent.", EN_PRIVACY),
    ("en", "terms.html", "Tatebue | Terms of Use", "Terms of Use for Tatebue.", EN_TERMS),
]
