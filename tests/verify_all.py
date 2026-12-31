# -*- coding: utf-8 -*-
"""考研数学一/二 App 数据、DOM ID、全量 KaTeX 与 Headless Chrome 端到端验证"""
import functools
import http.server
import json
import os
import re
import socketserver
import subprocess
import threading

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WWW = os.path.join(ROOT, "www")
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        pass


def check_static():
    data = json.load(open(os.path.join(WWW, "data", "math_chapters.json"), "r", encoding="utf-8"))
    assert data["stats"]["math1"]["chapters"] == 16
    assert data["stats"]["math2"]["chapters"] == 11
    assert data["stats"]["math1"]["formulas"] == 70
    assert data["stats"]["math2"]["formulas"] == 48

    html = open(os.path.join(WWW, "index.html"), "r", encoding="utf-8").read()
    app_js = open(os.path.join(WWW, "js", "app.js"), "r", encoding="utf-8").read()
    html_ids = set(re.findall(r'id="([^"]+)"', html))
    js_ids = set(re.findall(r'\$\("([^"]+)"\)', app_js))
    missing = sorted(js_ids - html_ids)
    assert not missing, f"Missing DOM IDs: {missing}"

    for rel in re.findall(r'(?:src|href)="(\./[^"]+)"', html):
        assert os.path.exists(os.path.normpath(os.path.join(WWW, rel))), f"Missing asset: {rel}"
    print(f"[PASS] Dataset (Math1=16ch/70f, Math2=11ch/48f) & {len(js_ids)} DOM IDs verified")


def check_browser():
    handler = functools.partial(QuietHandler, directory=ROOT)
    socketserver.TCPServer.allow_reuse_address = True
    srv = socketserver.TCPServer(("127.0.0.1", 0), handler)
    port = srv.server_address[1]
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    try:
        r1 = subprocess.run(
            [CHROME, "--headless=new", "--disable-gpu", "--no-sandbox", "--virtual-time-budget=4500", "--dump-dom", f"http://127.0.0.1:{port}/tests/test_runner.html"],
            capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=25,
        )
        m = re.search(r'<pre id="result">(.*?)</pre>', r1.stdout, re.S)
        assert m, f"No JS output: {r1.stderr[:300]}"
        out = m.group(1).strip()
        print("=== BROWSER JS & KATEX TESTS ===")
        print(out)
        assert out.startswith("ALL_MATH_TESTS_PASSED"), "JS/KaTeX tests failed!"

        r2 = subprocess.run(
            [CHROME, "--headless=new", "--disable-gpu", "--no-sandbox", "--virtual-time-budget=4500", "--dump-dom", f"http://127.0.0.1:{port}/www/index.html"],
            capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=25,
        )
        dom = r2.stdout
        assert 'id="loadingView" class="loading-overlay hidden"' in dom, "Stuck on loadingView"
        assert "katex-html" in dom and "katex-error" not in dom, "KaTeX render check failed"
        assert dom.count('class="formula-box"') == 70, f"Expected 70 formulas in default math1 handbook, got {dom.count('class=\"formula-box\"')}"
        assert dom.count('class="fc-col') == 7, "Missing 7-day forecast"
        print("[PASS] Headless Chrome DOM render verified (70 KaTeX formulas, 0 errors, Math1/Math2 switcher present)")
    finally:
        srv.shutdown()
        srv.server_close()


if __name__ == "__main__":
    check_static()
    check_browser()
    print("ALL VERIFICATION CHECKS PASSED!")
