#!/usr/bin/env python3
# build.yml の linkcheck の job から呼ぶ。焼いた文書（spec-prod の出力）が指す外のリンクを確かめる。
#
#   python3 scripts/check-links.py --check new  --base <main の一覧> <焼いた文書の dir>   PR
#   python3 scripts/check-links.py --check all  --save <一覧> <焼いた文書の dir>          毎日の回
#   python3 scripts/check-links.py --check none --save <一覧> <焼いた文書の dir>          main への push
#
# 外のサイトは、この repo の変更と関わりなく応えなくなる。全部のリンクを PR ごとに引くと、
# 関わりの無い PR が外のサイトの一時の不調で落ちる（2026-12-23 に、README の 1 行を直す PR が
# rfc-editor.org の時間切れで落ちた。CAPTURE-582）。だから確かめる範囲を、動く訳で分ける:
#
#   new   その PR が足したリンク（main の一覧に無い物）だけを引く。PR を落とせるのは、その PR が
#         持ち込んだ物だけ。main の一覧が無ければ（cache が無い）、みな足した物として引く。
#   all   全部を引く。切れたリンク・応えなくなったサイトを見つけるのは、毎日の回の役。
#   none  引かない。一覧を残すだけ（足したリンクは、merge の前に PR が引いている）。
#
# 判定は 3 つ。引いた範囲では、通った物のほかは、どちらも赤にする（文で分ける）:
#
#   通った      200
#   切れている  200 でも 429 でも 5xx でもない応え（404 など）。すぐ決める。iso.org はこの
#               User-Agent に 403 を返すので、原稿から href で指さない
#   応えない    429・5xx と、curl が落ちた時（時間切れ・繋がらない・名前が引けない）。間を置いて
#               引き直し、最後まで駄目なら「応えない」。切れているとは限らない
#
# curl の終了コードと応えの数字は、別々に読む。前は `$(curl -w '%{http_code}' … || echo 000)` で
# 1 つの字に繋いでいたので、転送の途中（301 の後）で時間が切れると `301000`、応えが無いと
# `000000` になり、引き直しの枝（000）に当たらずに 1 回で落ちていた。
import argparse
import os
import re
import subprocess
import sys
import time
from html.parser import HTMLParser
from urllib.parse import urldefrag


class Links(HTMLParser):
    """要素の href・src の値だけを拾う。

    文字列として grep すると、例の <pre> に書いた HTML（1.1.0 の写しの
    <base href="https://shop.example/…">）までリンクとして引いてしまう。
    """

    def __init__(self):
        super().__init__()
        self.urls = set()

    def handle_starttag(self, tag, attrs):
        for name, value in attrs:
            if name in ("href", "src") and value and value.startswith(("http://", "https://")):
                # 錨は落とす。curl は錨を送らないので、錨ごとに同じページを引くだけになる。
                self.urls.add(urldefrag(value).url)


def find_docs(root):
    docs = []
    for dirpath, _dirnames, filenames in os.walk(root):
        docs += [os.path.join(dirpath, name) for name in filenames if name.endswith(".html")]
    return sorted(docs)


def probe(url, user_agent, max_time):
    """1 回引く。返すのは (判定, 見た物)。判定は ok・broken・unreachable。"""
    run = subprocess.run(
        ["curl", "-sL", "-o", os.devnull, "-w", "%{http_code}", "-A", user_agent,
         "--max-time", str(max_time), url],
        capture_output=True, text=True, check=False,
    )
    code = run.stdout.strip()
    if run.returncode != 0:
        # -w の数字は「最後に受けた応え」。転送を追う途中で落ちると 301 などが残るので、
        # 判定には使わず、見た物として出すだけにする。
        return "unreachable", f"curl の終了コード {run.returncode}・最後の応え {code or '無し'}"
    if code == "200":
        return "ok", code
    if code == "429" or re.fullmatch(r"5\d\d", code):
        return "unreachable", code
    return "broken", code


def check(url, user_agent, attempts, wait, max_time):
    seen = ""
    for attempt in range(1, attempts + 1):
        verdict, seen = probe(url, user_agent, max_time)
        if verdict != "unreachable":
            return verdict, seen
        if attempt < attempts:
            time.sleep(attempt * wait)
    return "unreachable", seen


def main():
    parser = argparse.ArgumentParser(description="焼いた文書の外のリンクを確かめる")
    parser.add_argument("docs", help="焼いた文書の dir（下の *.html をみな読む）")
    parser.add_argument("--check", required=True, choices=["new", "all", "none"])
    parser.add_argument("--base", help="main のリンクの一覧（--check new が比べる相手。無ければ、みな足した物と見る）")
    parser.add_argument("--save", help="この文書のリンクの一覧を書く先")
    parser.add_argument("--repo", default=os.environ.get("GITHUB_REPOSITORY", ""),
                        help="owner/name。toolchain が作るリンクの形と User-Agent に使う")
    parser.add_argument("--attempts", type=int, default=3, help="応えない時に引く回数")
    parser.add_argument("--wait", type=float, default=10, help="引き直しの前の待ち（秒）。n 回目の後は n 倍")
    parser.add_argument("--max-time", type=float, default=30, help="1 回の curl の上限（秒）")
    args = parser.parse_args()

    owner, _, name = args.repo.partition("/")
    if not owner or not name:
        print("::error::--repo（か GITHUB_REPOSITORY）に owner/name が要る")
        return 2
    user_agent = f"Mozilla/5.0 (compatible; {name} linkcheck)"
    # 確かめるのは「著者が書いたリンク」だけ。ReSpec が github: の設定から作るリンク
    # （repo・commits・issues・pulls）と、この repo の github.io は構成から決まるので外す
    # （GitHub は runner からの未認証の読みを強く絞り、github.io は最初の公開までは 404）。
    generated = re.compile(
        rf"^https://(github\.com/{re.escape(owner)}/{re.escape(name)}"
        rf"|{re.escape(owner)}\.github\.io/{re.escape(name)})(/|$)"
    )

    # 1 本も見つけられないまま緑にならないよう、件数を確かめてから回る。
    docs = find_docs(args.docs)
    if not docs:
        print(f"::error::{args.docs} に検査対象の HTML が無い")
        return 2
    urls = set()
    for path in docs:
        links = Links()
        with open(path, encoding="utf-8") as f:
            links.feed(f.read())
        urls |= links.urls
    skipped = sorted(u for u in urls if generated.match(u))
    links = sorted(u for u in urls if not generated.match(u))
    print(f"対象: {len(docs)} 文書・リンク {len(links)} 本（ほかに toolchain が作る定型のリンク {len(skipped)} 本は見ない）")
    for url in skipped:
        print(f"  skip {url} (toolchain が生成した定型リンク)")

    if args.save:
        os.makedirs(os.path.dirname(args.save) or ".", exist_ok=True)
        with open(args.save, "w", encoding="utf-8") as f:
            f.write("".join(u + "\n" for u in links))

    if args.check == "none":
        print(f"引かない（--check none）。一覧 {len(links)} 本を残すだけ")
        return 0

    targets = links
    where = "毎日の回"
    if args.check == "new":
        where = "この PR が足したリンク"
        if args.base and os.path.exists(args.base):
            with open(args.base, encoding="utf-8") as f:
                base = {line.strip() for line in f if line.strip()}
            targets = [u for u in links if u not in base]
            for url in links:
                if url in base:
                    print(f"  main に在る {url} (この PR は足していない。毎日の回が確かめる)")
        else:
            print("::notice::main のリンクの一覧が無い（cache が無い）。みな、この PR が足した物として確かめる")
        print(f"この PR が足したリンク: {len(targets)} 本")

    broken = unreachable = 0
    for url in targets:
        verdict, seen = check(url, user_agent, args.attempts, args.wait, args.max_time)
        if verdict == "ok":
            print(f"  200 {url}")
        elif verdict == "broken":
            broken += 1
            print(f"::error::{url} -> {seen}（{where}。切れている）")
        else:
            unreachable += 1
            print(f"::error::{url} -> {seen}（{where}。{args.attempts} 回試して応えない。"
                  "切れているとは限らない: 時間を置いて流し直し、続くならリンクを直す）")
    print(f"確かめた {len(targets)} 本: 通った {len(targets) - broken - unreachable}・"
          f"切れている {broken}・応えない {unreachable}")
    return 1 if broken or unreachable else 0


if __name__ == "__main__":
    sys.exit(main())
