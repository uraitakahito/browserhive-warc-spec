# browserhive-warc-spec

[BrowserHive](https://github.com/uraitakahito/browserhive) が書き出す WARC ファイルの仕様
（BrowserHive WARC Profile）。[WARC 1.1](https://iipc.github.io/warc-specifications/specifications/warc-format/warc-1.1/)
の上に、BrowserHive がどのレコードをどの形で書くかを定める。
この仕様に適合する WARC ファイルを **BrowserHive WARC** と呼ぶ（1.4.0 から仕様の Conformance で定義）。
BrowserHive WARC はどれも WARC 1.1 のファイルでもある。ただ 1 つの例外は、http(s) の URL の
`WARC-Target-URI` が、ブラウザの送った字のまま RFC 3986 の認めない字を持ちうること（1.10.0 から仕様の
Conformance と節「Characters of the target URI」に書く）。

| 仕様 | バージョン | 日本語訳 |
|---|---|---|
| [BrowserHive WARC Profile](https://uraitakahito.github.io/browserhive-warc-spec/1.14.0/) | **1.14.0** | [あり](https://uraitakahito.github.io/browserhive-warc-spec/1.14.0/ja/) |
| [BrowserHive WARC Profile](https://uraitakahito.github.io/browserhive-warc-spec/1.13.0/) | 1.13.0 | [あり](https://uraitakahito.github.io/browserhive-warc-spec/1.13.0/ja/) |
| [BrowserHive WARC Profile](https://uraitakahito.github.io/browserhive-warc-spec/1.12.0/) | 1.12.0 | [あり](https://uraitakahito.github.io/browserhive-warc-spec/1.12.0/ja/) |
| [BrowserHive WARC Profile](https://uraitakahito.github.io/browserhive-warc-spec/1.11.0/) | 1.11.0 | [あり](https://uraitakahito.github.io/browserhive-warc-spec/1.11.0/ja/) |
| [BrowserHive WARC Profile](https://uraitakahito.github.io/browserhive-warc-spec/1.10.0/) | 1.10.0 | [あり](https://uraitakahito.github.io/browserhive-warc-spec/1.10.0/ja/) |
| [BrowserHive WARC Profile](https://uraitakahito.github.io/browserhive-warc-spec/1.9.0/) | 1.9.0 | [あり](https://uraitakahito.github.io/browserhive-warc-spec/1.9.0/ja/) |
| [BrowserHive WARC Profile](https://uraitakahito.github.io/browserhive-warc-spec/1.8.0/) | 1.8.0 | [あり](https://uraitakahito.github.io/browserhive-warc-spec/1.8.0/ja/) |
| [BrowserHive WARC Profile](https://uraitakahito.github.io/browserhive-warc-spec/1.7.0/) | 1.7.0 | [あり](https://uraitakahito.github.io/browserhive-warc-spec/1.7.0/ja/) |
| [BrowserHive WARC Profile](https://uraitakahito.github.io/browserhive-warc-spec/1.6.0/) | 1.6.0 | [あり](https://uraitakahito.github.io/browserhive-warc-spec/1.6.0/ja/) |
| [BrowserHive WARC Profile](https://uraitakahito.github.io/browserhive-warc-spec/1.5.0/) | 1.5.0 | [あり](https://uraitakahito.github.io/browserhive-warc-spec/1.5.0/ja/) |
| [BrowserHive WARC Profile](https://uraitakahito.github.io/browserhive-warc-spec/1.4.0/) | 1.4.0 | [あり](https://uraitakahito.github.io/browserhive-warc-spec/1.4.0/ja/) |
| [BrowserHive WARC Profile](https://uraitakahito.github.io/browserhive-warc-spec/1.3.0/) | 1.3.0 | [あり](https://uraitakahito.github.io/browserhive-warc-spec/1.3.0/ja/) |
| [BrowserHive WARC Profile](https://uraitakahito.github.io/browserhive-warc-spec/1.2.0/) | 1.2.0 | [あり](https://uraitakahito.github.io/browserhive-warc-spec/1.2.0/ja/) |
| [BrowserHive WARC Profile](https://uraitakahito.github.io/browserhive-warc-spec/1.1.0/) | 1.1.0 | [あり](https://uraitakahito.github.io/browserhive-warc-spec/1.1.0/ja/) |
| [BrowserHive WARC Profile](https://uraitakahito.github.io/browserhive-warc-spec/1.0.0/) | 1.0.0 | [あり](https://uraitakahito.github.io/browserhive-warc-spec/1.0.0/ja/) |

各バージョンは**後方互換ではない**。BrowserHive は最新バージョンしか出力しないが、古いバージョンの文書は
それぞれの URL に残す —— 既存の WARC ファイルの warcinfo の `conformsTo` がそこを指しており、
消すと「何に適合していたか」を辿れなくなるため。バージョンごとに何が変わったかは[変更履歴](CHANGELOG.md)。

バージョンを固定せず参照するなら
[`latest/`](https://uraitakahito.github.io/browserhive-warc-spec/latest/)
（[日本語](https://uraitakahito.github.io/browserhive-warc-spec/latest/ja/)）。
その時点で最新バージョンの写しで、各バージョンの文書がヘッダの「最新バージョン」としてここを指す。
転送ではないので、新しいバージョンを出すときは、そのバージョンの `index.html` と `ja/index.html` で上書きする。

正典は英語版。訳は非公式で、食い違った場合は英語版が優先する。

WACZ パッケージとしての決まり（`datapackage.json`・索引・`archive/` の名前と並び）は
[browserhive-specs](https://github.com/uraitakahito/browserhive-specs) の BrowserHive WACZ Profile に在る。
WACZ Profile 1.16.0 から、`archive/` の WARC ファイルはこの仕様のバージョンに適合し、warcinfo でそのバージョンを名乗る。

WARC 1.1 の本文は写さない。WARC 1.1 の正典は ISO 28500:2017 で、IIPC のページにもライセンスが無い。
この仕様は WARC 1.1 を節の名前と URL で指す。

## 作り方

原稿は [ReSpec](https://respec.org/docs/)。GitHub Pages が `main` の根をそのまま配り、ReSpec は
読者のブラウザで走る。ReSpec は w3.org から読まず、`assets/js/respec-w3c.js` に同梱している
（`respec-drift` の workflow が週 1 回、上流と比べる）。

CI（`.github/workflows/build.yml`）は公開の経路に居らず、検査だけをする:

- 各バージョンを `w3c/spec-prod` で焼けること（markup の検査を含む）
- 同梱の ReSpec が各原稿から解決すること
- 最新バージョン（`latest/`）の節が、原稿に id を持つこと
- 例の WARC レコードの `Content-Length` が、本文のバイト数と合うこと
- 日本語訳の冒頭のバージョンが、置き場のバージョンと合うこと
- PR が足した外のリンクが 200 を返すこと（PR を落とすのは、その PR が足したリンクだけ。外のサイトは
  この repo の変更と関わりなく応えなくなるので、全部のリンクは毎日の回 `.github/workflows/linkwatch.yml`
  が引き、切れた物・応えないサイトを赤にする。判定は `scripts/check-links.py`）
- そのリンクの判定が、偽のサイトに当てた試験（`scripts/test-check-links.py`）を通ること

ローカルで見るには `1.14.0/index.html` をブラウザで開く。
