#!/usr/bin/env python3
# check-links.py の判定を、偽の外のサイト（loopback の HTTP server）に当てて確かめる。
# build.yml の assets の job と、roster push の確かめから呼ぶ。手元でも repo の根で
# `python3 scripts/test-check-links.py`。繋ぐのは 127.0.0.1 だけ（外へは出ない）。
#
# 固めること（CAPTURE-582）:
#   - PR（--check new）は、main に在るリンクを引かない。そのサイトが応えなくても落ちない
#   - PR が足したリンクは、切れていても応えなくても落ちる
#   - 毎日の回（--check all）は、切れたリンクも応えないサイトも赤にする。一覧が無ければ緑にしない
#   - 応えない時は引き直す（転送の後の時間切れ・応えの無い時間切れを「切れている」と読まない）
import importlib.util
import os
import subprocess
import sys
import tempfile
import threading
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "check-links.py")
# check-links.py を import する試験が、scripts/ に __pycache__ を残さないようにする。
sys.dont_write_bytecode = True


class FakeSite(BaseHTTPRequestHandler):
    """/ok は 200、/gone は 404、/hang は応えない、/redir-hang は 301 の後に応えない、
    /busy-twice は 503 を 2 回返してから 200、/busy は 503 のまま。"""

    hits = {}
    release = threading.Event()

    def log_message(self, *args):
        pass

    def answer(self, status, location=None):
        self.send_response(status)
        if location:
            self.send_header("Location", location)
        self.send_header("Content-Length", "0")
        self.end_headers()

    def do_GET(self):
        path = self.path
        FakeSite.hits[path] = FakeSite.hits.get(path, 0) + 1
        if path == "/ok":
            self.answer(200)
        elif path == "/gone":
            self.answer(404)
        elif path == "/hang":
            # 応えないまま、curl が時間切れで切るのを待つ（試験の終わりには放す）。
            FakeSite.release.wait(timeout=20)
        elif path == "/redir-hang":
            self.answer(301, "/hang")
        elif path == "/busy-twice":
            self.answer(503 if FakeSite.hits[path] <= 2 else 200)
        elif path == "/busy":
            self.answer(503)
        else:
            self.answer(500)


class CheckLinks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), FakeSite)
        cls.server.daemon_threads = True
        cls.site = f"http://127.0.0.1:{cls.server.server_address[1]}"
        threading.Thread(target=cls.server.serve_forever, daemon=True).start()

    @classmethod
    def tearDownClass(cls):
        FakeSite.release.set()
        cls.server.shutdown()
        cls.server.server_close()

    def setUp(self):
        FakeSite.hits.clear()
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.built = os.path.join(self.tmp.name, "built")

    def write_doc(self, name, *paths, extra=""):
        """焼いた文書を 1 本書く。paths は偽のサイトの path。"""
        doc = os.path.join(self.built, name, "index.html")
        os.makedirs(os.path.dirname(doc))
        anchors = "".join(f'<a href="{self.site}{p}">x</a>' for p in paths)
        with open(doc, "w", encoding="utf-8") as f:
            f.write(f"<!doctype html><title>t</title>{anchors}{extra}")

    def write_list(self, *paths):
        """リンクの一覧（main の回が残す物）を書く。"""
        path = os.path.join(self.tmp.name, "main-links.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write("".join(f"{self.site}{p}\n" for p in paths))
        return path

    def run_script(self, *args):
        # 待ちは 0 秒・1 回の上限は 1 秒に縮める（判定の行は本番と同じ）。
        run = subprocess.run(
            [sys.executable, SCRIPT, "--repo", "owner/name", "--wait", "0", "--max-time", "1", *args],
            capture_output=True, text=True, check=False,
        )
        return run.returncode, run.stdout + run.stderr

    def run_check(self, *args):
        """焼いた文書の dir を読ませて流す。"""
        return self.run_script(*args, self.built)

    def test_PR_は_main_に在るリンクを引かず_そのサイトが応えなくても落ちない(self):
        self.write_doc("1.0.0", "/ok", "/redir-hang", "/hang", "/gone")
        base = self.write_list("/ok", "/redir-hang", "/hang", "/gone")
        code, out = self.run_check("--check", "new", "--base", base)
        self.assertEqual(code, 0, out)
        self.assertEqual(FakeSite.hits, {}, "main に在るリンクは 1 本も引かない")
        self.assertIn("この PR が足したリンク: 0 本", out)

    def test_PR_が足したリンクが切れていれば落ちる(self):
        self.write_doc("1.0.0", "/ok", "/gone")
        base = self.write_list("/ok")
        code, out = self.run_check("--check", "new", "--base", base)
        self.assertEqual(code, 1, out)
        self.assertIn("/gone -> 404（この PR が足したリンク。切れている）", out)
        self.assertEqual(FakeSite.hits, {"/gone": 1}, "切れているリンクは引き直さない")

    def test_PR_が足したリンクが転送の後に応えなければ_3_回引いてから落ちる(self):
        # 2026-12-23 の落ち方。前の判定は 301 と 000 を繋いだ 301000 を「切れている」と読み、
        # 1 回で落としていた。
        self.write_doc("1.0.0", "/ok", "/redir-hang")
        base = self.write_list("/ok")
        code, out = self.run_check("--check", "new", "--base", base)
        self.assertEqual(code, 3, out)
        self.assertEqual(FakeSite.hits.get("/redir-hang"), 3, out)
        self.assertIn("3 回試して応えない", out)
        self.assertNotIn("切れている）", out)

    def test_PR_で_main_の一覧が無ければ_みな足した物として引く(self):
        self.write_doc("1.0.0", "/ok", "/gone")
        code, out = self.run_check("--check", "new", "--base", os.path.join(self.tmp.name, "無い.txt"))
        self.assertEqual(code, 1, out)
        self.assertIn("main のリンクの一覧が無い", out)
        self.assertEqual(FakeSite.hits, {"/ok": 1, "/gone": 1})

    def test_毎日の回は切れたリンクを赤にする(self):
        self.write_doc("1.0.0", "/ok", "/gone")
        code, out = self.run_check("--check", "all")
        self.assertEqual(code, 1, out)
        self.assertIn("/gone -> 404（毎日の回。切れている）", out)
        self.assertIn("確かめた 2 本: 通った 1・切れている 1・応えない 0", out)

    def test_毎日の回は応えないサイトを_3_回引いてから赤にする(self):
        self.write_doc("1.0.0", "/hang", "/busy")
        code, out = self.run_check("--check", "all")
        self.assertEqual(code, 3, out)
        self.assertEqual(FakeSite.hits, {"/hang": 3, "/busy": 3})
        self.assertIn("確かめた 2 本: 通った 0・切れている 0・応えない 2", out)

    def test_一時の_503_は引き直して通す(self):
        self.write_doc("1.0.0", "/busy-twice")
        code, out = self.run_check("--check", "all")
        self.assertEqual(code, 0, out)
        self.assertEqual(FakeSite.hits, {"/busy-twice": 3})

    def test_全部通れば緑で_一覧を残す(self):
        self.write_doc("1.0.0", "/ok")
        self.write_doc("1.0.0/ja", "/ok", "/busy-twice")
        save = os.path.join(self.tmp.name, "out", "main-links.txt")
        code, out = self.run_check("--check", "all", "--save", save)
        self.assertEqual(code, 0, out)
        self.assertIn("対象: 2 文書", out)
        self.assertIn("リンク 2 本", out)
        with open(save, encoding="utf-8") as f:
            self.assertEqual(f.read(), f"{self.site}/busy-twice\n{self.site}/ok\n")

    def test_main_への_push_は引かずに一覧を残す(self):
        self.write_doc("1.0.0", "/ok", "/gone", "/hang")
        save = os.path.join(self.tmp.name, "main-links.txt")
        code, out = self.run_check("--check", "none", "--save", save)
        self.assertEqual(code, 0, out)
        self.assertEqual(FakeSite.hits, {})
        with open(save, encoding="utf-8") as f:
            self.assertEqual(f.read().splitlines(), [f"{self.site}{p}" for p in ("/gone", "/hang", "/ok")])

    def test_拾うのは要素の_href_と_src_だけで_錨は落とし_定型のリンクは外す(self):
        extra = (
            f'<img src="{self.site}/ok#fig">'
            f'<a href="{self.site}/ok#sec-1">x</a>'
            "<pre>&lt;base href=\"https://shop.example/\"&gt;</pre>"
            '<a href="https://github.com/owner/name/issues/">x</a>'
            '<a href="https://owner.github.io/name/latest/">x</a>'
            '<a href="#local">x</a><a href="../relative/">x</a>'
        )
        self.write_doc("1.0.0", extra=extra)
        save = os.path.join(self.tmp.name, "main-links.txt")
        code, out = self.run_check("--check", "none", "--save", save)
        self.assertEqual(code, 0, out)
        with open(save, encoding="utf-8") as f:
            self.assertEqual(f.read(), f"{self.site}/ok\n")
        self.assertIn("skip https://github.com/owner/name/issues/", out)
        self.assertIn("skip https://owner.github.io/name/latest/", out)
        self.assertNotIn("shop.example", out)

    def test_文書が_1_本も無ければ緑にしない(self):
        os.makedirs(self.built)
        code, out = self.run_check("--check", "all")
        self.assertEqual(code, 2, out)
        self.assertIn("検査対象の HTML が無い", out)

    def test_毎日の回は_main_の一覧を読んで_みな引く(self):
        links = self.write_list("/ok", "/busy-twice")
        code, out = self.run_script("--check", "all", "--links", links)
        self.assertEqual(code, 0, out)
        self.assertEqual(FakeSite.hits, {"/ok": 1, "/busy-twice": 3})
        self.assertIn("確かめた 2 本: 通った 2・切れている 0・応えない 0", out)

    def test_毎日の回は_一覧のリンクが切れていれば赤にする(self):
        links = self.write_list("/ok", "/gone", "/redir-hang")
        code, out = self.run_script("--check", "all", "--links", links)
        self.assertEqual(code, 1, out)
        self.assertEqual(FakeSite.hits, {"/ok": 1, "/gone": 1, "/redir-hang": 3, "/hang": 3})
        self.assertIn("確かめた 3 本: 通った 1・切れている 1・応えない 1", out)

    def test_毎日の回は_一覧が無ければ緑にしない(self):
        code, out = self.run_script("--check", "all", "--links", os.path.join(self.tmp.name, "無い.txt"))
        self.assertEqual(code, 2, out)
        self.assertIn("何も確かめていない", out)

    def test_毎日の回は_一覧が空なら緑にしない(self):
        code, out = self.run_script("--check", "all", "--links", self.write_list())
        self.assertEqual(code, 2, out)
        self.assertIn("何も確かめていない", out)

    def test_読む物は_焼いた文書か一覧の_どちらか_1_つ(self):
        self.write_doc("1.0.0", "/ok")
        code, out = self.run_check("--check", "all", "--links", self.write_list("/ok"))
        self.assertEqual(code, 2, out)
        code, out = self.run_script("--check", "all")
        self.assertEqual(code, 2, out)
        self.assertEqual(FakeSite.hits, {})

    def test_姉妹の仕様の_404_は_揺れでないと分かる文にする(self):
        spec = importlib.util.spec_from_file_location("check_links", SCRIPT)
        check_links = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(check_links)
        sibling = check_links.explain_broken("https://owner.github.io/other-spec/9.9.9/", "404", "owner")
        self.assertIn("指す先 other-spec にこのバージョンが無い", sibling)
        self.assertIn("揺れではない", sibling)
        # 姉妹でない 404 と、姉妹の 404 でない応えは、そのまま。
        self.assertEqual(check_links.explain_broken("https://example.org/x", "404", "owner"),
                         "https://example.org/x -> 404")
        self.assertEqual(check_links.explain_broken("https://owner.github.io/other-spec/", "403", "owner"),
                         "https://owner.github.io/other-spec/ -> 403")


if __name__ == "__main__":
    unittest.main(verbosity=2)
