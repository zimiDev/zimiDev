"""Offline responsive QA for the authored README, using the runner's Chrome.

This validates the README's layout, picture breakpoint, links and assets; it
does not emulate or reproduce GitHub's proprietary outer profile interface.
"""
import html
import http.server
import json
import re
import shutil
import subprocess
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
        print("Responsive README not published yet; layout check will run when it is pushed.")
        return
    chrome=next((p for n in ("google-chrome","google-chrome-stable","chromium","chromium-browser") if (p:=shutil.which(n))),None)
    if not chrome:raise RuntimeError("Chrome is required for responsive layout QA")
    body=re.sub(r"<(h[23])>(.*?)</\1>",heading,body)
    fixture='''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><style>
*{box-sizing:border-box}body{margin:0;padding:16px;background:#0d1117;color:#e6edf3;font:16px/1.5 system-ui,Arial,sans-serif}main{width:100%;max-width:896px;margin:auto;padding:24px;border:1px solid #30363d;border-radius:8px;overflow-wrap:anywhere}img{max-width:100%;height:auto;vertical-align:middle}h1,h2{line-height:1.25;border-bottom:1px solid #30363d;padding-bottom:.3em}p{margin:0 0 16px}summary{cursor:pointer}details{margin-bottom:16px}a>img{margin:2px 0}@media(max-width:767px){body{padding:8px}main{padding:12px}h1{font-size:24px}h2{font-size:21px}}</style><main>'''+body+"</main></html>"
    harness='''<!doctype html><meta charset="utf-8"><pre id="result">pending</pre><script>
const widths=[320,360,390,412,768,1024,1366],results=[];
async function run(f,w){try{const d=f.contentDocument;const im=d.querySelector('picture img');
await Promise.all([...d.images].map(i=>i.decode().catch(()=>{})));
const details=d.querySelector('details');details.querySelector('summary').click();const opened=details.open;details.querySelector('summary').click();
const m={width:w,selected:im.currentSrc.split('/').pop(),loaded:[...d.images].every(i=>i.complete&&i.naturalWidth>0),overflow:d.documentElement.scrollWidth>f.contentWindow.innerWidth||d.querySelector('main').scrollWidth>d.querySelector('main').clientWidth,brokenAnchors:[...d.querySelectorAll('a[href^="#"]')].filter(a=>!d.querySelector(a.getAttribute('href'))).map(a=>a.getAttribute('href')),details:opened&&!details.open};
m.pass=m.selected===(w<=767?'dashboard-mobile.svg':'dashboard.svg')&&m.loaded&&!m.overflow&&!m.brokenAnchors.length&&m.details;results.push(m);
}catch(e){results.push({width:w,pass:false,error:String(e)})}document.querySelector('#result').textContent=JSON.stringify(results)}
for(const w of widths){const f=document.createElement('iframe');f.width=w;f.height=900;f.onload=()=>run(f,w);f.src='fixture.html';document.body.append(f)}
</script>'''
    class QuietServer(http.server.SimpleHTTPRequestHandler):
        def log_message(self,*args): pass
    with tempfile.TemporaryDirectory() as t:
        root=Path(t);(root/"fixture.html").write_text(fixture);(root/"index.html").write_text(harness)
        (root/"assets").symlink_to(ROOT/"assets",target_is_directory=True)
        from functools import partial
        with http.server.ThreadingHTTPServer(("127.0.0.1",0),partial(QuietServer,directory=t)) as server:
            thread=threading.Thread(target=server.serve_forever,daemon=True);thread.start()
            try:
                r=subprocess.run([chrome,"--headless","--no-sandbox","--disable-dev-shm-usage","--disable-gpu","--no-first-run",
                                  "--virtual-time-budget=12000","--dump-dom",f"http://127.0.0.1:{server.server_port}/"],capture_output=True,text=True,timeout=55,check=True)
            finally:server.shutdown()
        match=re.search(r'<pre id="result">(.*?)</pre>',r.stdout,re.S)
        if not match:raise RuntimeError("Responsive test did not return results")
        results=json.loads(html.unescape(match.group(1)))
        for result in sorted(results,key=lambda x:x["width"]):print(json.dumps(result))
        if sorted(r["width"] for r in results)!=WIDTHS or not all(r["pass"] for r in results):
            raise RuntimeError("Responsive QA failed")
        print("All seven viewport checks passed.")

if __name__=="__main__":main()
