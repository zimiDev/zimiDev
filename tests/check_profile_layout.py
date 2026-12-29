"""Offline responsive QA for the authored README, using the runner's Chrome.

This validates the README's layout, picture breakpoint, links and assets; it
does not emulate or reproduce GitHub's proprietary outer profile interface.
"""
import html
import http.server
import json
import re
import shutil
import tempfile
import threading
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
README=ROOT/"README.md"
WIDTHS=[320,360,390,412,768,1024,1366]


def heading(match):
    tag,content=match.groups()
    slug=re.sub(r"[^a-z0-9 -]","",html.unescape(re.sub("<[^>]*>","",content)).lower()).replace(" ","-")
    return f'<{tag} id="{slug}">{content}</{tag}>'


def main():
    body=README.read_text()
    if "dashboard-mobile.svg" not in body:
        raise RuntimeError("Responsive dashboard is missing from README")
    chrome=next((p for n in ("google-chrome","google-chrome-stable","chromium","chromium-browser") if (p:=shutil.which(n))),None)
    if not chrome:raise RuntimeError("Chrome is required for responsive layout QA")
    body=re.sub(r"<(h[23])>(.*?)</\1>",heading,body)
    fixture='''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><style>
*{box-sizing:border-box}body{margin:0;padding:16px;background:#0d1117;color:#e6edf3;font:16px/1.5 system-ui,Arial,sans-serif}main{width:100%;max-width:896px;margin:auto;padding:24px;border:1px solid #30363d;border-radius:8px;overflow-wrap:anywhere}img{max-width:100%;height:auto;vertical-align:middle}h1,h2{line-height:1.25;border-bottom:1px solid #30363d;padding-bottom:.3em}p{margin:0 0 16px}summary{cursor:pointer}details{margin-bottom:16px}a>img{margin:2px 0}@media(max-width:767px){body{padding:8px}main{padding:12px}h1{font-size:24px}h2{font-size:21px}}</style><main>'''+body+"</main></html>"
    # Each viewport is a real top-level browser page, not a concurrently loaded
    # iframe. Await navigation, then image decoding with a real-time deadline.
    check_js = """async (width) => {
      const im = document.querySelector('picture img');
      const images = [...document.images];
      let timer;
      try {
        await Promise.race([
          Promise.all(images.map(i => i.decode().catch(() => {}))),
          new Promise((_, reject) => {
            timer = setTimeout(() => reject(new Error('Image readiness exceeded 20 seconds')), 20000);
          }),
        ]);
      } finally {
        clearTimeout(timer);
      }
      const details = document.querySelector('details');
      details.querySelector('summary').click();
      const opened = details.open;
      details.querySelector('summary').click();
      const main = document.querySelector('main');
      const m = {
        width,
        actualWidth: window.innerWidth,
        selected: im.currentSrc.split('/').pop(),
        loaded: images.every(i => i.complete && i.naturalWidth > 0),
        overflow: document.documentElement.scrollWidth > window.innerWidth ||
          main.scrollWidth > main.clientWidth,
        brokenAnchors: [...document.querySelectorAll('a[href^="#"]')]
          .filter(a => !document.querySelector(a.getAttribute('href')))
          .map(a => a.getAttribute('href')),
        details: opened && !details.open
      };
      m.pass = m.actualWidth === width &&
        m.selected === (width <= 767 ? 'dashboard-mobile.svg' : 'dashboard.svg') &&
        m.loaded && !m.overflow && !m.brokenAnchors.length && m.details;
      return m;
    }"""
    class QuietServer(http.server.SimpleHTTPRequestHandler):
        def log_message(self,*args): pass
    with tempfile.TemporaryDirectory() as t:
        root=Path(t);(root/"fixture.html").write_text(fixture)
        (root/"assets").symlink_to(ROOT/"assets",target_is_directory=True)
        from functools import partial
        with http.server.ThreadingHTTPServer(("127.0.0.1",0),partial(QuietServer,directory=t)) as server:
            thread=threading.Thread(target=server.serve_forever,daemon=True);thread.start()
            try:
                from playwright.sync_api import sync_playwright
                results = []
                with sync_playwright() as pw:
                    browser = pw.chromium.launch(
                        executable_path=chrome,
                        args=["--no-sandbox","--disable-dev-shm-usage","--disable-gpu","--no-first-run"],
                        timeout=30000,
                    )
                    try:
                        for width in WIDTHS:
                            page = browser.new_page(viewport={"width": width, "height": 900})
                            try:
                                page.goto(f"http://127.0.0.1:{server.server_port}/fixture.html",
                                          wait_until="load", timeout=30000)
                                results.append(page.evaluate(check_js, width))
                            except Exception as exc:
                                results.append({"width": width, "pass": False, "error": str(exc)})
                            finally:
                                page.close()
                    finally:
                        browser.close()
            finally:
                server.shutdown()
        for result in sorted(results,key=lambda x:x["width"]):print(json.dumps(result))
        if sorted(r["width"] for r in results)!=WIDTHS or not all(r["pass"] for r in results):
            raise RuntimeError("Responsive QA failed")
        print("All seven viewport checks passed.")

if __name__=="__main__":main()
