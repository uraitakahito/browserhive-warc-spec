# 変更履歴

BrowserHive WARC Profile のバージョンごとの変更。

**各バージョンは後方互換ではない。** BrowserHive は最新バージョンしか出力しないが、古いバージョンの文書は
それぞれの URL に残す —— 既存の WARC ファイルの warcinfo の `conformsTo` がそこを指しており、
消すと「何に適合していたか」を辿れなくなるため。

| バージョン | 日付 | 一言で |
|---|---|---|
| [1.14.0](https://uraitakahito.github.io/browserhive-warc-spec/1.14.0/) | 2026-12-27 | `not-recorded` の説明を、どの部分の交信を記録するかを WACZ Profile に任せる書き方にし、例を service worker の script に替える。決まりは 1.13.0 と同じ |
| [1.13.0](https://uraitakahito.github.io/browserhive-warc-spec/1.13.0/) | 2026-12-26 | unfinished request のレコードの `reason` に `not-recorded` を足す（producer がレスポンスのヘッダ部を見たのに、交信を記録しないブラウザの部分へ届いたリクエスト）。欄 `target`・`count` を足す |
| [1.12.0](https://uraitakahito.github.io/browserhive-warc-spec/1.12.0/) | 2026-12-26 | 追うのを止めたリクエストに、unfinished request のレコードを `reason: evicted` で書かなければならないとする（1.11.0 は書かなくてよかった）。`status` の無い `evicted` のレコードは、ページがレスポンスを受けなかったとは言わない |
| [1.11.0](https://uraitakahito.github.io/browserhive-warc-spec/1.11.0/) | 2026-12-26 | `response` レコードを書かなかったリクエストの記録（unfinished request のレコード）を定める。`status` は、ページが応答の見出しを受けたときに限って在る。`endUnobservable`・`bodyOmitted` を足す |
| [1.10.0](https://uraitakahito.github.io/browserhive-warc-spec/1.10.0/) | 2026-12-25 | http(s) の URL の `WARC-Target-URI` は、ブラウザが知らせた字のまま書く（RFC 3986 の認めない字も）。WARC 1.1 の求めから外れるただ 1 つの例外として、Conformance に書く |
| [1.9.0](https://uraitakahito.github.io/browserhive-warc-spec/1.9.0/) | 2026-12-21 | `WARC-Block-Digest`・`WARC-Payload-Digest` の値を `sha256:` と小文字の 16 進 64 字に決める（1.8.0 までは埋めない base32） |
| [1.8.0](https://uraitakahito.github.io/browserhive-warc-spec/1.8.0/) | 2026-11-28 | 写しとスクリーンショットの時点 `after-behaviors` を `after-capture-scripts` に改め、語 capture scripts を定義する。決まりはほかに 1.7.0 と同じ |
| [1.7.0](https://uraitakahito.github.io/browserhive-warc-spec/1.7.0/) | 2026-11-28 | `http-message-length` を `request` レコードにも掛け、本文のある `request` は長さを持つ。本文を得られなかった `request` は `WARC-Truncated: unspecified` を持ち、長さを外す |
| [1.6.0](https://uraitakahito.github.io/browserhive-warc-spec/1.6.0/) | 2026-11-28 | `response` レコードの HTTP の `Content-Length` は持つ payload の長さを言い、`Transfer-Encoding` を持たない（本文を送らないレスポンスも）。送る本文を持たないレスポンスに `205` を足す |
| [1.5.0](https://uraitakahito.github.io/browserhive-warc-spec/1.5.0/) | 2026-11-15 | フレームの写し（同じ origin の子フレームの文書の写し）を `urn:browserhive:frame-snapshot:` の `resource` と `metadata` の組で足し、親の写しの枠が `data-browserhive-snapshot` で名指す |
| [1.4.0](https://uraitakahito.github.io/browserhive-warc-spec/1.4.0/) | 2026-11-14 | 適合するファイルの呼び名「BrowserHive WARC」を定義し、ファイル名から適合を推さないことを書く。決まりは 1.3.0 と同じ |
| [1.3.0](https://uraitakahito.github.io/browserhive-warc-spec/1.3.0/) | 2026-11-14 | スクリーンショット（取り込みの時点ごとの viewport の画像）を `resource` と `metadata` の組で足す |
| [1.2.0](https://uraitakahito.github.io/browserhive-warc-spec/1.2.0/) | 2026-11-07 | 隠すシークレットの値を、`request`・`response` のレコードの中で `***` に置き換える |
| [1.1.0](https://uraitakahito.github.io/browserhive-warc-spec/1.1.0/) | 2026-11-02 | 写し（取り込みの時点ごとの文書の DOM）を `resource` と `metadata` の組で足す |
| [1.0.0](https://uraitakahito.github.io/browserhive-warc-spec/1.0.0/) | 2026-11-01 | 最初の版。BrowserHive WACZ Profile 1.15.0 から WARC のレコードの決まりを移す |

---

## 公開した版の注の訂正（2026-12-21）

版を出した後に、規範でない冒頭の注（sotd）の誤りを直した。`conformsTo` の意味と、どの版の決まりも変わらない（CAPTURE-367）。

- **1.8.0:** 「BrowserHive WACZ Profile 1.28.0 がこの版を求める」を 1.30.0 に直した。1.8.0 を指すのは WACZ Profile 1.30.0 で、
  1.28.0・1.29.0 は 1.7.0 を指す
- **1.6.0:** 同じく 1.28.0 と書いていたのを、この版を求める WACZ Profile の版は無い（1.28.0 は 1.5.0 から 1.7.0 へ移った）と直した。
  下の 1.7.0 の「1.6.0 について」のとおり

---

## 1.14.0

`not-recorded` の説明を、BrowserHive WACZ Profile がどの部分の交信を記録するかに依らない書き方にした（CAPTURE-598）。
WACZ Profile 1.38.0 は shared worker の交信を、その次の版は service worker の交信も記録の範囲に入れる。1.13.0 の説明は
「多くは service worker や shared worker など」と書いていたので、それらを記録する版の後では合わなくなる。

- **決まりは 1.13.0 と同じ。** `reason`・欄・MUST NOT は変えていない。版を上げたのは、この repo に patch の版が無く、
  版の形を揃えるため
- `not-recorded` の説明: ブラウザが残りを報せたとすれば、producer が交信を記録しない部分（どの部分かは WACZ Profile が述べる）か、
  聞き始めるのが遅れた部分。記録を止める直前にページへ渡したレスポンスのこともある
- 例を、聞き始めるのが遅れた service worker の script（`count` の無い 1 件）に替えた
- `endUnobservable` の注の「この版から」を「1.13.0 から」にした
- 冒頭の注の、この版を求める WACZ Profile の版を 1.38.0 にした

---

## 1.13.0

producer が交信を記録しないブラウザの部分（service worker・shared worker など）へ届いたリクエストの記録を定めた（CAPTURE-420）。
BrowserHive は、ページ・別サイトの iframe・dedicated worker の交信を記録し、残りの部分のリクエストは、レスポンスの
ヘッダ部を見たことだけを記録する。

- `reason` の値に `not-recorded` を足した: producer がリクエストを通し、レスポンスのヘッダ部が届いたのを見たが、
  交信のほかを何も記録しなかった（多くは、ブラウザが残りを交信を記録しない部分へ報せたもの。聞き始めるのが遅れた部分や、
  止める直前にページへ渡したレスポンスのこともある）。記録を止めるときに書く。ほかのレコードを書いたリクエストと、
  本文を読むためにまだレスポンスを留めていたリクエスト（ページは何も受けていない）と、方針が交信の何も（`no-archive`）か
  本文を（`url-policy`・`content-type`）残さないと決めていたリクエストには書かない（MUST NOT）
- `not-recorded` の `status` は必須で、producer が見たヘッダ部のステータスコード（ページか、記録する部分が受けたとブラウザが
  報せたかに関わらない）
- 欄 `target`（リクエストを出したブラウザの部分: `page`・`iframe`・`worker`（dedicated worker）・`service_worker`・
  `shared_worker`。`not-recorded` では必須）と `count`（`not-recorded` で、同じ URL・`target`・メソッド・`status` の
  リクエストをまとめた数。1 以上の整数で、無ければ 1。ほかの `reason` には書かず、読み手は無視する）を足した
- `not-recorded` のレコードは、ヘッダ部が届いた本文をファイルが持たないことを言う。BrowserHive WACZ Profile 1.36.0 は、
  その URL を、ほかの unfinished request のレコードと分けて `completeness.unrecordedUrls` に載せる
- `endUnobservable` の注に、この版からはヘッダ部を見たリクエストが `not-recorded` になることを足した
- 冒頭の注の、この版を求める WACZ Profile の版を 1.36.0 にした
- 前の版に適合するファイルは、記録しなかったリクエストの記録を持たない（1.12.0 まで、BrowserHive は service worker・
  shared worker の中のリクエストについて何も書かなかった）

---

## 1.12.0

producer がメモリを抑えるために追うのを止めた（追い出した）リクエストの記録を定めた（CAPTURE-594）。
1.11.0 は、追うのを止めたリクエストに unfinished request のレコードを書かなくてよい（MAY）としていた。

- 追うのを止めたときは、方針で差し止めたリクエストを除いて、そのときに unfinished request のレコードを `reason: evicted` で書かなければならない（MUST）。
  その後にブラウザがそのリクエストについて何を報せても、ほかのレコード（`response` レコード・2 つ目の unfinished request の
  レコード）を書かない。その後に報された転送は、転送先の URL の新しい段として追う
- `reason` の値に `evicted` を足した
- `evicted` の `status` は、追うのを止める前に、ページがレスポンスの見出しを受けたとブラウザが報せていたときに限って在る
- `evicted` のレコードは、`status` の有無に関わらず、ファイルがその交信の何も持たないことを言う。`status` が無くても、
  ページがレスポンスを受けなかったとは言わない（追うのを止めた後に受けたかもしれない）。BrowserHive WACZ Profile 1.35.0 は、
  その URL を、ほかの unfinished request のレコードと分けて `completeness.evictedUrls` に載せる
- 冒頭の注の、この版を求める WACZ Profile の版を 1.35.0 にした
- 前の版に適合するファイルは、追うのを止めたリクエストの記録を持たないことがある（1.11.0 まで、BrowserHive は追い出した
  リクエストについて何も書かなかった）

---

## 1.11.0

`response` レコードを書かなかったリクエストの記録を、新しい節「Records of unfinished requests」
（`#records-of-unfinished-requests`）に定めた。BrowserHive は前の版からこの `metadata` レコード（`incomplete: true`）を
書いていたが、どの仕様にも定めが無かった（CAPTURE-417）。

- 欄は `incomplete`（`true`）・`reason`・`method`（要る）・`status`・`endUnobservable`・`bodyOmitted`。ほかの欄
  （`requestId`・`resourceType`・`errorText`・`canceled`・`blockedReason`）は書いてよいが、読み手は頼らない
- `reason` は `loadingFailed`・`loadingFinished-without-response`・`stop-while-pending`・`stop-while-fetching-body`。
  読み手は、知らない値を未完了の理由の 1 つとして読む（値を後の版で足せるように）
- 本文が `incomplete` を持つ `metadata` レコードが、この記録。本文は `action`・`truncated`・`window`・`snapshot`・`screenshot` を
  持たない。写しとスクリーンショットの `metadata` は `incomplete` を持たず、読み手はそれらをこの記録と数えない
- 転送されたリクエストは、送られた URL ごとに 1 つのリクエストと読む。producer は、メモリを抑えるために追うのを止めた
  リクエストには、この記録を書かなくてよい（MAY）
- `status` は、ページがそのリクエストへのレスポンスの見出しを受けたとブラウザが報せたときに在り、そのときに限って在る
  （producer の部分が先に見出しを読んでも数えない）。`status` を持ち、
  送る本文を持つレスポンスのレコードは、ページが受け始めた本文をファイルが持たないことを言う。BrowserHive WACZ Profile 1.34.0 は、
  その URL を `completeness.interruptedUrls` に載せる
- `endUnobservable` は、リクエストの終わりが producer の聞いていないブラウザの部分（別サイトの iframe・worker）へ報されるときに書く。
  このレコードは、リクエストが終わらなかったとは言わない
- `bodyOmitted`（`url-policy`・`content-type`）は、方針が本文を残さないと既に決めていたときに書く
- 方針で差し止めたリクエスト（withheld request のレコードを持つ物）には書かない
- 冒頭の注の、この版を求める WACZ Profile の版を 1.34.0 にした
- 前の版に適合するファイルの未完了の記録は、`stop-while-pending` に `status` を持たず、`loadingFinished-without-response` に
  `method` を持たず、`endUnobservable`・`bodyOmitted` も持たない

---

## 1.10.0

`WARC-Target-URI` の字の決まりを、新しい節「Characters of the target URI」（`#target-uri-characters`）に足した。
`http`・`https` の URL を、URI の全部としても、写しやスクリーンショットの URI の終わりとしても書くとき、ブラウザが
そのまま残した字を percent-encoding せず、percent-encoding された octet を字に戻さない（MUST NOT）。残す字は、
どれもブラウザが知らせたとおりに書く。`data:` の URL など、ほかの URI は RFC 3986 の形で書く（MUST）。Chromium は、query の `|` `{` `}` `^` `` ` `` `[` `]` `\` と半端な `%`、path の `[` `]`
と半端な `%` をそのまま送るので、そうした URL の `WARC-Target-URI` は RFC 3986 の形にならない。

- 1.9.0 までの Conformance は「WARC 1.1 の要求を取り除かず、緩めない」「外れるのは勧めと記述からだけ」と書いていたが、
  BrowserHive は 1.9.0 までも同じ字で書いていた。1.10.0 は、これを WARC 1.1 の求めから外れるただ 1 つの例外として
  Conformance に書き、節がその範囲を限る。導入の「WARC 1.1 の求めは何も変えない」と、隠すシークレットの節の
  「`WARC-Target-URI` は URI のまま」も、この例外を指すように直した
- percent-encoding しない訳は、節の注に書いた。アーカイブを配る読み手は、ページが求める URL の字で記録を引くので、
  percent-encoding すると引き当てが外れ、時刻を見ない緩い引き当てで別の取り込みの応答を配る読み手がある。
  `|` と `%7C` の別々のリクエストも 1 つの URI に重なる
- 参考文献に RFC 3986 を足した
- 冒頭の注の、この版を求める WACZ Profile の版を 1.33.0 にした
- レコードの中身は 1.9.0 と同じ（BrowserHive が書く字は変わらない）

---

## 1.9.0

`WARC-Block-Digest` と `WARC-Payload-Digest` の値の書き方を決めた（節「Digests」・`#digests`）。値は `sha256:` に、
SHA-256 の digest を小文字の 16 進数字 64 字で書いた物を続ける（MUST）。1.8.0 までは決めておらず、BrowserHive は
埋めない base32（52 字）で書いていた。その値は warcio（1.8.2 の `check`）と jwarc（0.37.0 の `validate`）が、どの
レコードでも不合格にする。`=` で埋めると jwarc が欄の値を不正とする（WARC 1.1 の token に `=` は入らない）。
16 進ならどちらも合格する（CAPTURE-367）。

- 例のレコードの digest を 16 進に書き直した（同じ digest の書き方を替えただけで、本文は変えない）
- 冒頭の注の、この版を求める WACZ Profile の版を 1.31.0 にした
- 1.8.0 までの版に適合するファイルは、埋めない base32 のまま。読み手は `conformsTo` の版か、値の長さ
  （16 進は 64 字、base32 は 52 字）で読み分ける。ほかの決まりは 1.8.0 と同じ

---

## 1.8.0

取り込みを頼む側が送り、producer がページで走らせるコードを **capture scripts** と呼び、写し（snapshot）と
スクリーンショットの時点の名 `after-behaviors` を `after-capture-scripts` に改めた。「behaviors」の時点は、
ページ自身の JavaScript のことと読まれやすかった（CAPTURE-506）。

- 写しとスクリーンショットの時点: `after-load` と `after-capture-scripts`。レコードの `WARC-Target-URI`
  （`urn:browserhive:snapshot:after-capture-scripts:…`・`urn:browserhive:screenshot:after-capture-scripts:…`）と、
  `metadata` レコードの `snapshot`・`screenshot` の欄も同じ名で書く
- 語 capture scripts を定義した。behavior の語は残し、capture scripts のうちページが読み込まれた後に走るものを言う
- 1.7.0 までの版に適合するファイルは、古い名 `after-behaviors` のまま。どの名で読むかは、warcinfo の `conformsTo`
  が名乗る版で決める。ほかの決まりは 1.7.0 と同じ

---

## 1.7.0

1.6.0 で `response` に掛けた HTTP メッセージの長さの決まりを、`request` レコードにも掛けた。ページがファイルや `Blob` を
本文にして送った要求は、producer が本文をバイト列として得られず、レコードの payload は 0 バイトなのに、ブラウザが送った
`Content-Length: 2048` などが残り、欠けたことも言っていなかった（CAPTURE-366。調べは t-rzgw）。

- **`http-message-length`:** `request` レコードの HTTP の `Content-Length` も、あるなら持つ payload のバイト数を言う（MUST）。
  payload が空でない `request` レコードは `Content-Length` を持つ（MUST。長さも `Transfer-Encoding` も無い HTTP/1.1 の
  リクエストは本文を持たないと読まれるため。レスポンスは逆に終わりまで読まれる）。`Transfer-Encoding` を持たない（MUST NOT）。
  本文を得られなかった `request` の長さは、`0` と言わず外す（SHOULD）。例の抜粋（`Blob` の POST）。
- **`request-payloads`:** 本文をバイト列として得られず本文なしで記録した `request` レコードは `WARC-Truncated: unspecified`
  を持つ（MUST）。レスポンスと違い、本文を残さなかった記録（metadata）は無い。値を含むので落とした本文は今までどおり
  `WARC-Truncated: secret`。
- **1.6.0 について:** 1.6.0 は公開したが、どの BrowserHive WACZ Profile も BrowserHive も名乗らないまま、この版に替わった
  （BrowserHive WACZ Profile 1.28.0 と BrowserHive 32.1.0 は 1.7.0 を名乗る）。1.6.0 の文書は、ほかの版と同じく残す。

## 1.6.0

`response` レコードの HTTP メッセージが、レコードの持たない本文を言わないようにした。いままでは、
送る本文を持たないレスポンス（リダイレクト・`304`・`HEAD` への答えなど）のレコードに、サーバが
送った `Content-Length` や `Transfer-Encoding: chunked` が残ってよく、レコードだけを読む読み手
（jwarc など）が、無い本文を読もうとして「HTTP の見出しが不正」と落とした（CAPTURE-366）。

- **HTTP メッセージの長さ（新しい節 `http-message-length`）:** `response` レコードの HTTP の
  `Content-Length` は、あるなら、レコードが持つ payload のバイト数を言う（MUST）。`response`
  レコードの HTTP メッセージは `Transfer-Encoding` を持たない（MUST NOT）。送る本文を持たない
  レスポンスにも当たる。`HEAD` への答えと `304` の `Content-Length` は、HTTP では `GET` の本文の
  大きさを言うが、レコードだけを読む読み手はそれを payload の長さと取るので、`0` と言う代わりに
  外すことを勧める（SHOULD。`0` も MUST には適合する。訳は注）。例の抜粋は 302。
- **送る本文を持たないレスポンス:** `records-of-bodies-not-kept` の並びに `205` を足した
  （BrowserHive は 205 も本文を持たないと扱っていた）。
- **変えていない物:** `redacted-records` の「値を置き換えた記録と本文を落とした記録の HTTP の
  `Content-Length` は持つバイトを言う」は、`request` レコードにも掛かるので、そのまま残す。
  `request` レコードの HTTP の長さは、この版でも決めない。
- **ほか:** warcinfo の例の `software` を `browserhive/32.1.0` に（同じ長さの字なので
  `Content-Length` は 203 のまま）。sotd の注の WACZ Profile を 1.28.0 に（字だけで、リンクは
  張らない。BrowserHive WACZ Profile 1.28.0 は、この版の公開の後に出る）。

## 1.5.0

写しを、主フレームの文書から、同じ origin の子フレームの文書まで広げた。いままでの写しは主フレームの
文書だけで、枠の中は、取り込みがその URL について記録した文書（サーバが送ったままで、ページの
スクリプトが後で変えたものは入っていない）を読み手が出すしかなかった。

- **フレームの写し（新しい節 `frame-snapshots`）:** 時点の写しを撮るとき、主フレームから読める
  （同じ origin の）`frame`・`iframe` の文書のうち、URL が `http`・`https` の物を、要素の順に
  （親が先・深さ優先）1 から番号を付けて写す。別 origin の枠と、`about:blank`・`about:srcdoc`・
  `data:` の文書は写さず、中へも入らない。番号は時点ごとに付け直す。取り込みの方針が伏せる文書の
  枠と、その下の枠は写さない（どの方針かは WACZ Profile が言う）。写しの決まり（`base` 要素・
  スクリプトを持たない・パスワードの値・シークレットの置き換え）はそのまま当たる。
- **レコード（新しい節 `frame-snapshot-records`）:** `resource` の `WARC-Target-URI` は
  `urn:browserhive:frame-snapshot:<時点>:<番号>:<子の文書の URL>`。主の写しの
  `urn:browserhive:snapshot:` と頭を分けたのは、いまの読み手がその後ろを文書の URL と読むため。
  `metadata` の本文は主の写しの欄に `frame` と `parent`（主フレームは `0`）を足す。
  `document-record` は、子の文書を届けたレコードが 1 つに決まるときだけ書く。
- **親から子を名指す（新しい節 `frame-snapshot-references`）:** 写した子の枠の要素は、親の写しの中で
  `src` を元のまま残し、`data-browserhive-snapshot` に子の URI を持つ（MUST）。写さなかった枠と
  ほかの要素は持たない（MUST NOT）。頁が元から付けていた同じ名前の属性は写しで外す。属性を知らない
  読み手は、いままでどおり枠に記録した元の文書を出す。知る読み手は子の写しを出してよい（MAY）。
- **作り方（informative）:** 子の文書も同じ 1 回の走査で写し、親の中の枠に頁が前もって知りえない
  仮の印を置き、方針と大きさで決めた後に URI へ置き換える手順を書いた。
- **ほか:** Introduction・Records and files・Security and privacy considerations と、スクリーンショットの
  `metadata` の「数えない」にフレームの写しを足した。warcinfo の例の `software` を
  `browserhive/31.2.0` に（同じ長さの字なので `Content-Length` は 203 のまま）。
- **WACZ Profile への参照:** 版を固定せず `latest/` のまま（BrowserHive WACZ Profile 1.27.0 は、この版の公開の後に出る）。

## 1.4.0

この仕様に適合する WARC ファイルを指す呼び名を定め、BrowserHive の WARC ファイルの名前が変わる
（BrowserHive WACZ Profile 1.25.0 が、パッケージの中の名前を `data-NNN.browserhive.warc.gz` にする）
のに合わせて、名前と適合の関係を書いた。ファイルに求める決まりは 1.3.0 と同じで、変わるのは
warcinfo の `conformsTo` が名指す版だけ。

- **呼び名（Conformance）:** この仕様のいずれかの版に適合する WARC ファイルを `BrowserHive WARC` ファイルと呼ぶ。
  それ以外の WARC ファイルが何を持つかについて、この仕様は何も求めない。
- **Conformance の文の直し:** 1.3.0 は「要求を取り除かず、緩めない」の直後に「redacted record は
  WARC 1.1 の言うことから外れる」と書き、2 つが食い違って読めた。外れるのは WARC 1.1 が勧める・述べる
  こと（request・response の block が持つもの・`WARC-Target-URI` が元の URI であること）からで、
  求めることからではなく、そのレコードを定める節がそう述べる、と書き直した（例に payload の content-coding と redacted record）。
- **適合はファイルの名前から推さない（warcinfo）:** 「`conformsTo` 以外から推してはならない」に、
  ファイルの名前を挙げた。名前の印（`data-000.browserhive.warc.gz`）は手がかりで、名乗りではない。
- **例:** warcinfo の例の `WARC-Filename` を `data-000.browserhive.warc.gz` に、`software` を
  `browserhive/31.0.0` に（見出しと同じ長さの字なので `Content-Length` は 203 のまま）。
- **WACZ Profile への参照:** 版を固定せず `latest/` のまま（WACZ Profile 1.25.0 は、この版の公開の後に出る）。

## 1.3.0

取り込みの時点（読み込んで落ち着いた後・behavior の後）で、ブラウザが取り込みのページを
viewport の中にどう表示していたかを、画像にして WARC に残せるようにした。形は写し（1.1.0）と同じ、
`resource` と `metadata` の組。

- **スクリーンショット（screenshot）:** 画像を block に持つ `resource` レコード（`Content-Type: image/webp`・
  `WARC-Block-Digest` と `WARC-Payload-Digest`）と、それを `WARC-Refers-To` で指す `metadata`
  レコード（本文の欄 `screenshot`・`document-uri`・`document-record`・`viewport`・`device-pixel-ratio`・
  `image-size`）。2 つは同じファイルに書き、同じ `WARC-Date`（取った瞬間）を持ち、`WARC-Concurrent-To` は
  付けない。時点ごとに高々 1 つ。
- **組の一貫性:** `screenshot` の値は `WARC-Target-URI` の中の時点と同じで、`WARC-Target-URI` の中の
  URL は `document-uri` から fragment を除いたもの。`WARC-Target-URI` が `urn:browserhive:screenshot:` で
  始まる `resource` には、それを `WARC-Refers-To` で名指すこの `metadata` が、ちょうど 1 つ在る。
- **欄の書式:** `viewport` と `image-size` は `count "x" count`（幅・小文字の x・高さ。`count` は
  `nonzero *DIGIT` = 1 以上で、先頭に 0 を付けない）。`device-pixel-ratio` は
  `( nonzero *DIGIT [ "." *DIGIT nonzero ] ) | ( "0" "." *DIGIT nonzero )`（0 より大きく、指数を
  使わず、省ける 0 を書かない。整数は小数部を持たない）。`nonzero` は 1 から 9 の数字。
- **時点:** `after-load`・`after-behaviors`（写しの時点と同じ名前）。
- **スクリーンショットの URI:** `WARC-Target-URI` は
  `urn:browserhive:screenshot:<時点>:<文書の URL（fragment を除く）>`。シークレットの値は、写しの URI と
  同じく置き換えた形。オリジンが文書の URL に対して返したものと取り違えられないように、また、同じ文書の
  スクリーンショットどうしと写しを URI で分けられるように、合成した URI に置く。
- **画像:** WebP。viewport を写し、その先（scroll して初めて見えるところ）は写さない —— viewport の先を
  写そうとすると、取り込みのページが、画像のためだけに配置や取得をすることになる。画像の大きさは定めない:
  `image-size` は block の画像自身が持つ幅と高さを述べ、画像の pixel 1 つが CSS pixel 1 つに当たるとは
  限らない。`device-pixel-ratio` は、そのページがどの密度の画面に向けて描かれていたかを述べ、画像の倍率では
  ない（倍率は `image-size` と `viewport` の比）。
- **画像が写す状態:** 画像は、producer がスクリーンショットを取り始めたときに取り込みのページが持っていた
  viewport の大きさ・device pixel ratio・scroll の位置で、そのページを写す。画像のためにそのどれかを
  変えると、元に戻すとしても、そのページに何かをさせ、それが後に続くレコードに残るため。
- **読み手への決まり:** スクリーンショットの `metadata` を、withheld request・body not kept・window not
  opened のレコードや、写しの `metadata` として数えない。画像をオリジンが送ったものと取らない。
  `screenshot` の値は閉じた集合ではないが、この版に適合するファイルが持つのは 2 つの時点だけ。知らない値を
  持つ `metadata` が述べる画像を、ある時点のスクリーンショットとして扱わない。
- **withheld request の `no-archive`（記述の訂正）:** `action` の説明から「オリジンは答えた」を外した。
  レコードが言うのは、producer がリクエストを通し、この記録のほかには交信の何も残さなかったことで、
  レスポンスが在ったことではない。
- **直した節:** Records and files（スクリーンショットの 2 つのレコードも同じファイル）・Introduction・
  Security（スクリーンショットは、ファイルがレスポンスを持っているかどうかに関わらず、取り込みのページが
  描いたものの中身を写す。画像の中の値は置き換えられない）。
- **この仕様が定めないこと:** どの取り込みがスクリーンショットを残さないかは、ファイルを収めるパッケージの
  決まり（BrowserHive WACZ Profile）。

## 1.2.0

隠すシークレットの値を、`request` と `response` のレコードの中で `***` に置き換えるようにした。
置き換えはレコードの数も型も変えない。文字でない本文を落とすときだけ、body not kept のレコードが増える。

- **シークレットと隠すシークレット:** シークレットの定義を、写しの節から新しい節 `redacted-records`
  へ移した。隠すシークレットは、取り込みを求めた側が残すことを求めなかったシークレットで、値は
  少なくとも 8 文字（UTF-16 の code unit で数える）。それより短い値を、残すことを求めずに渡す要求は、producer が断る。
- **redacted のレコード:** 認識できた出現（値そのままのほか、URL・form・JSON・HTML・base64 の綴りと、
  `Authorization`・`Proxy-Authorization` の欄の Basic 認証の認証情報、base64 の `data:` URL のデータの全体）を、`WARC-Target-URI`・
  リクエスト行・HTTP のヘッダの欄の値・文字の本文の中で `***` に置き換える。ファイルのほかのどこにも
  出現を書かない。`WARC-Target-URI` は URI のままにし、置き換えると scheme が無くなるときは元の scheme
  とコロンを前に書く。それでも URI にならないときは scheme とコロンと `***` だけを書く。
- **`BrowserHive-Redacted`:** redacted のレコードが自分で名乗る欄。形は
  `BrowserHive-Redacted: target-uri=1, headers=1, payload=2` で、置き換えが 1 つ以上ある part だけを
  書く。ほかの型のレコードは持たず、この欄の無い `request`・`response` は値を置き換えていない。
- **digest と長さ:** redacted のレコードと本文を落としたレコードの `Content-Length`・
  `WARC-Block-Digest`・`WARC-Payload-Digest`（HTTP の `Content-Length` も）は、レコードが持っている
  バイト列を述べる。置き換える前のバイト列や落とした本文の digest は書かない（持っているバイト列と
  合わせると、値の候補を試せてしまう）。
- **文字でない本文:** 中を置き換えず、本文なしで記録して `WARC-Truncated: secret` を書く。`response` は
  body not kept のレコードの `truncated: secret` も持つ。文字の本文は `text/*`・JSON・XML・JavaScript・
  `application/x-www-form-urlencoded`。
- **Cookie:** 隠すシークレットの値を載せた要求への応答が返した `Set-Cookie` の値（8 文字以上）は、
  その応答が届いた瞬間から、隠すシークレットの値として扱う。
- **追わないもの:** 値から作ったもの（ハッシュ・暗号文）と、応答の本文で新しく発行された資格（JSON の
  token）は出現ではない。この仕様は、それらが無いことを主張しない。
- **直した節:** Conformance と Introduction（redacted のレコードが WARC 1.1 の勧告から外れ、
  `WARC-Target-URI` も値を置き換えた形になること）・Payloads（redacted のレコードを除く）・
  Records of bodies not kept（`truncated` に `secret`）・Security。Exchanges は変えない。
- **metadata の URL:** body not kept・withheld request・window not opened のレコードの
  `WARC-Target-URI` は、隠すシークレットの値を置き換えた形。これらのレコードは `BrowserHive-Redacted` を
  持たないので、読み手はそこの `***` と URL の中の同じ字とを区別できない。
- **写しの URL（1.1.0 の記述の訂正）:** 写しの `document-uri`・`WARC-Target-URI`・`base` の `href` は、
  シークレットの値を置き換えた形。BrowserHive は 1.1.0 からこの形で書いていて、1.1.0 の文
  （"as the browser held it"）が実物と違っていた。`secrets-replaced` は写しの中の置き換えだけを数える。
- **写しの中のシークレット:** 隠すものかどうかに関わらず、そのままの形と HTML の escape の形を持たない
  と明記した。隠すシークレットは、ほかの綴りも持たない。

## 1.1.0

取り込みの 2 つの時点（読み込んで落ち着いた後と、behavior の後）で、ページの文書を写して
WARC に残せるようにした。replay の読み手は、写しを手持ちのページと同じように一覧に載せて配る。

- **写し（snapshot）:** 写しを block に持つ `resource` レコード（`Content-Type: text/html; charset=utf-8`・
  `WARC-Block-Digest` と `WARC-Payload-Digest`）と、それを `WARC-Refers-To` で指す `metadata`
  レコード（本文の欄 `snapshot`・`document-uri`・`document-record`・`secrets-replaced`）。
  2 つは同じファイルに書き、`WARC-Concurrent-To` は付けない。時点ごとに高々 1 つ。
- **写しの URI:** `WARC-Target-URI` は `urn:browserhive:snapshot:<時点>:<文書の URL（fragment を除く）>`。
  WARC 1.1 は `resource` の http・https の target URI を、その URI に対して返されたもののために
  とっておき、収集のほかの成果物には合成した URI を用意している（§6.4）。写しはサーバが返した
  ものではないので、合成した URI に置く。文書の URL のままだと、読み手は写しをサーバの返した
  ものと取り、replay は同じ秒の応答と取り違える。
- **写しの中身:** head の最初の要素は、文書の base URL を持つ `base`（写しは自分の URI で
  配られるので、相対 URL をページの中と同じに解決させる）。どの名前空間の `script` 要素も、
  `on` で始まる属性も、`srcdoc` も持たず、URL の属性に `javascript:void(0)` のほかの
  `javascript:` を持たない。パスワードの欄は `value` を持たない。シークレットの値は、
  そのままの形でも HTML の escape の形でも持たない。
- **読み手への決まり:** 写しの `metadata` を、withheld request・body not kept・window not opened
  のレコードとして数えない。写しをオリジンが送ったものと取らない。
- **作り方の注記（informative）:** isolated world で読む・欄の値を属性に・shadow root を
  `template` に・canvas を画像に・フレームの `src` はそのまま・doctype はもとのまま。

## 1.0.0

最初の版。これまで [BrowserHive WACZ Profile](https://uraitakahito.github.io/browserhive-specs/wacz-profile/1.15.0/)
の中に在った WARC のレコードの決まりを移し、WARC ファイルが自分で名乗れるようにした。

- **移した決まり:** payload（wire を渡ったバイト列のまま）・body not kept のレコード・
  withheld request のレコード・window not opened のレコード（WACZ Profile の windows の節の後半）・
  各ファイルの先頭の warcinfo・1 つのレコードは 2 本にまたがらない・1 交信は同じ本・
  response の payload は HTTP/1.1 の形。
- **設定の名前を使わない:** `truncated` の値と `action` の値を、producer の上限と方針の言葉で
  定める。どの設定（`maxResponseBytes`・`urlPolicies` など）がそれにあたるかは WACZ Profile 1.16.0 が言う。
- **新しく定めたこと:**
  - warcinfo の `conformsTo` で、この仕様の版を 1 つだけ名乗る（`format` は `WARC File Format 1.1`）。
  - 交信の定義（`WARC-Concurrent-To` で互いを名指す request と response、それに本文を持たない
    応答の記録）。
  - 1 交信のレコードは同じ `WARC-Date` を持ち、それはブラウザがリクエストを始めた時刻
    （WARC 1.1 の「取り込みが始まった瞬間・1 つの出来事は同じ日時」に合わせる。BrowserHive は
    v22.0.1 からこの形で書く）。
- **WACZ Profile に残したもの:** `archive/` の名前と連番・切り替え・索引・どの設定がどの記録を
  作るか・ウィンドウを開かせないこと。
