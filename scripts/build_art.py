"""Builds the animated SVGs in assets/live. Needs: fonttools, pillow, Inter fonts."""
import base64, io, sys
from collections import deque
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from PIL import Image, ImageFilter, ImageEnhance

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets/live"
FD = "/usr/share/fonts/opentype/inter/"
FONTS = {k: TTFont(FD + v) for k, v in {"b": "InterDisplay-SemiBold.otf", "r": "Inter-Regular.otf", "m": "Inter-Medium.otf"}.items()}

def text(s, x, y, size, fill, w="r", anchor="start", extra=""):
    f = FONTS[w]; gs = f.getGlyphSet(); cmap = f.getBestCmap(); k = size / f["head"].unitsPerEm
    names = [cmap[ord(c)] for c in s]
    total = sum(gs[n].width for n in names) * k
    if anchor == "end": x -= total
    if anchor == "middle": x -= total / 2
    out, cx = [], 0
    for n in names:
        p = SVGPathPen(gs, ntos=lambda v: str(int(round(v)))); gs[n].draw(p); d = p.getCommands()
        if d: out.append(f'<path transform="translate({cx:.0f} 0)" d="{d}"/>')
        cx += gs[n].width
    return f'<g transform="translate({x:.1f} {y}) scale({k:.5f} {-k:.5f})" fill="{fill}" {extra}>{"".join(out)}</g>'

T = {
 "dark": dict(card="#161b22", line="#30363d", ink="#f0f6fc", mute="#9198a1", empty="#161b22", well="#0d1117",
              flood=["#0b3a5e", "#0a6a9c", "#0f86b3", "#1899c6"], path="#ffb224", acc="#22c3ee", good="#3fd8f7"),
 "light": dict(card="#ffffff", line="#d1d9e0", ink="#1f2328", mute="#59636e", empty="#ebeef1", well="#f6f8fa",
              flood=["#cdeffb", "#9adff5", "#5cc8ea", "#1ba7d2"], path="#f08c00", acc="#0a86b0", good="#1ba7d2"),
}
def lerp(cols, t):
    t = min(max(t, 0), 1) * (len(cols) - 1); i = min(int(t), len(cols) - 2); f = t - i
    a, b = ([int(c[j:j+2], 16) for j in (1, 3, 5)] for c in (cols[i], cols[i+1]))
    return "#" + "".join(f"{round(p+(q-p)*f):02x}" for p, q in zip(a, b))
def svg(w, h, label, style, body, defs=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {w} {h}" role="img" aria-label="{label}">'
            f'<style>{style}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style><defs>{defs}</defs>{body}</svg>')
def search(walls, W, H, s, g, dfs=False):
    q, prev, order, seen = deque([s]), {s: None}, [], set()
    dist = {s: 0}
    while q:
        c = q.pop() if dfs else q.popleft()
        if c in seen: continue
        seen.add(c); order.append(c)
        if dfs and c == g: break
        for dx, dy in ((0, 1), (1, 0), (0, -1), (-1, 0)):
            n = (c[0]+dx, c[1]+dy)
            if 0 <= n[0] < W and 0 <= n[1] < H and n not in walls and n not in seen and (dfs or n not in prev):
                prev[n] = c; dist[n] = dist[c] + 1; q.append(n)
    p, c = [], g
    while c: p.append(c); c = prev[c]
    return order, dist, p[::-1]

GL = {"A": "01110 10001 10001 11111 10001 10001 10001", "Z": "11111 00001 00010 00100 01000 10000 11111",
      "I": "111 010 010 010 010 010 111", "M": "10001 11011 10101 10101 10001 10001 10001",
      "J": "00111 00010 00010 00010 00010 10010 01100", "O": "01110 10001 10001 10001 10001 10001 01110",
      "N": "10001 11001 10101 10011 10001 10001 10001"}
def hero(t):
    W, H, P, S = 53, 13, 22.6, 18.6
    word = "AZIMJON"; cols = sum(len(GL[c].split()[0]) + 1 for c in word) - 1
    x0, walls = (W - cols) // 2, set()
    for c in word:
        rows = GL[c].split()
        walls |= {(x0+i, 3+j) for j, r in enumerate(rows) for i, v in enumerate(r) if v == "1"}
        x0 += len(rows[0]) + 1
    s, g = (1, 6), (W-2, 6)
    order, dist, path = search(walls, W, H, s, g)
    cell = lambda c, i=0: f"M{c[0]*P+2+i:.1f} {c[1]*P+2+i:.1f}h{S-2*i:.1f}v{S-2*i:.1f}h-{S-2*i:.1f}z"
    allc = [(x, y) for x in range(W) for y in range(H)]
    rj = 'stroke-width="3" stroke-linejoin="round"'
    b = f'<path fill="{t["empty"]}" stroke="{t["empty"]}" {rj} d="{"".join(cell(c,1.5) for c in allc if c not in walls)}"/>'
    m = max(dist.values()); by = {}
    for c in order: by.setdefault(dist[c], []).append(c)
    for d, cs in by.items():
        col = lerp(t["flood"], d / m)
        b += f'<path class="f" style="animation-delay:{.4+d*.075:.2f}s" fill="{col}" stroke="{col}" {rj} d="{"".join(cell(c,1.5) for c in cs)}"/>'
    t0 = .6 + m * .075
    for i, c in enumerate(path):
        b += f'<path class="p" style="animation-delay:{t0+i*.025:.2f}s" fill="{t["path"]}" stroke="{t["path"]}" {rj} d="{cell(c,1.5)}"/>'
    b += f'<path fill="{t["ink"]}" stroke="{t["ink"]}" {rj} d="{"".join(cell(c,1.5) for c in walls)}"/>'
    for c in (s, g):
        b += f'<circle cx="{c[0]*P+2+S/2:.1f}" cy="{c[1]*P+2+S/2:.1f}" r="8" fill="{t["path"]}"/><circle cx="{c[0]*P+2+S/2:.1f}" cy="{c[1]*P+2+S/2:.1f}" r="3" fill="{t["well"]}"/>'
    b += text("Azimjon Yusupov", 2, 352, 40, t["ink"], "b") + text("Software and AI engineer, Tashkent", 2, 388, 23, t["mute"])
    b += text("Breadth-first search around my name", 1196, 352, 19, t["mute"], "m", "end")
    b += text(f"{len(order)} cells visited, shortest path {len(path)-1}", 1196, 386, 19, t["mute"], "r", "end")
    print("hero", len(order), len(path)-1, m)
    st = ("@keyframes f{0%{opacity:0}4%,72%{opacity:1}80%,100%{opacity:0}}@keyframes p{0%{opacity:0}2%,30%{opacity:1}36%,100%{opacity:0}}"
          ".f{animation:f 15s linear infinite backwards}.p{animation:p 15s linear infinite backwards}")
    return svg(1200, 400, "Azimjon Yusupov, software and AI engineer, Tashkent. A breadth-first search floods a grid around the name Azimjon and finds the shortest path.", st, b)

VH = 262
def card(t, title, desc, visual, style, alt, defs=""):
    defs += f'<clipPath id="v"><rect x="1" y="1" width="598" height="{VH}"/></clipPath><clipPath id="c"><rect x="1" y="1" width="598" height="398" rx="14"/></clipPath>'
    b = (f'<g clip-path="url(#c)"><rect width="600" height="400" fill="{t["card"]}"/><rect width="600" height="{VH}" fill="{t["well"]}"/><g clip-path="url(#v)">{visual}</g></g>'
         f'<path d="M1 {VH}H599" stroke="{t["line"]}" stroke-width="1.5"/><rect x="1" y="1" width="598" height="398" rx="14" fill="none" stroke="{t["line"]}" stroke-width="1.5"/>')
    b += text(title, 26, 315, 36, t["ink"], "b")
    b += text(desc, 26, 360, 23, t["mute"])
    return svg(600, 400, alt, style, b, defs)

def jpg(im, q):
    o = io.BytesIO(); im.save(o, "JPEG", quality=q); return "data:image/jpeg;base64," + base64.b64encode(o.getvalue()).decode()
def yolo(t):
    im = Image.open(ROOT / "assets/readme/yolo.jpg").convert("RGB")
    h = round(900 * im.height / im.width); im = im.resize((900, h), Image.LANCZOS)
    g = ImageEnhance.Brightness(im.convert("L").convert("RGB").resize((300, h // 3)).filter(ImageFilter.GaussianBlur(5))).enhance(.55)
    a = f'x="0" y="0" width="600" height="{VH}" preserveAspectRatio="xMidYMid slice"'
    v = f'<image {a} href="{jpg(g,60)}"/><g clip-path="url(#s)"><image {a} href="{jpg(im,80)}"/></g><rect class="l" x="597" y="0" width="3" height="{VH}" fill="{T["dark"]["good"]}"/>'
    st = ("@keyframes s{0%,6%{transform:scaleX(0)}38%,94%{transform:scaleX(1)}100%{transform:scaleX(0)}}@keyframes l{0%,6%{transform:translateX(-597px);opacity:1}38%{transform:translateX(0);opacity:1}40%,100%{transform:translateX(0);opacity:0}}"
          ".s{animation:s 9s ease-in-out infinite}.l{opacity:0;animation:l 9s ease-in-out infinite}")
    return card(t, "YOLO Webcam", "Object detection inside your browser", v, st, "YOLO Webcam: object detection inside your browser", f'<clipPath id="s"><rect class="s" width="600" height="{VH}"/></clipPath>')
def soci(t):
    N = {"Mayor": (300, 128, 25), "Student union": (112, 74, 18), "Cafe owner": (486, 70, 18), "Green group": (470, 192, 18), "Residents": (126, 196, 18)}
    E = [("Student union", "Mayor"), ("Mayor", "Cafe owner"), ("Green group", "Mayor"), ("Residents", "Mayor"), ("Student union", "Residents"), ("Cafe owner", "Green group"), ("Mayor", "Student union"), ("Mayor", "Green group")]
    C = {"Mayor": t["ink"], "Student union": t["path"], "Cafe owner": t["path"], "Green group": t["good"], "Residents": t["path"]}
    v, st = "", ""
    for a, b in E: v += f'<path d="M{N[a][0]} {N[a][1]}L{N[b][0]} {N[b][1]}" stroke="{t["line"]}" stroke-width="2"/>'
    for i, (a, b) in enumerate(E):
        dx, dy = N[b][0]-N[a][0], N[b][1]-N[a][1]
        st += f"@keyframes e{i}{{0%{{transform:none;opacity:0}}3%{{opacity:1}}15%{{transform:translate({dx}px,{dy}px);opacity:1}}17%,100%{{transform:translate({dx}px,{dy}px);opacity:0}}}}.e{i}{{opacity:0;animation:e{i} 7.2s ease-in-out {i*.9:.1f}s infinite}}"
        v += f'<circle class="e{i}" cx="{N[a][0]}" cy="{N[a][1]}" r="6" fill="{C[a]}"/>'
    for n, (x, y, r) in N.items():
        v += f'<circle cx="{x}" cy="{y}" r="{r+6}" fill="{t["well"]}"/><circle cx="{x}" cy="{y}" r="{r}" fill="{C[n]}"/>' + text(n, x, y-r-14 if y < 100 else y+r+28, 20, t["ink"], "m", "middle")
    return card(t, "SociMorrow", "AI agents debate your document", v, st, "SociMorrow: AI agents debate your document on simulated social networks")
def bfs(t):
    M = ["S..#....", ".#.#.##.", ".#...#..", ".####.#.", "......#G"]
    walls = {(x, y) for y, r in enumerate(M) for x, c in enumerate(r) if c == "#"}
    v, P, S = "", 30, 26
    for name, ox, dfs in (("BFS", 42, 0), ("DFS", 322, 1)):
        order, dist, path = search(walls, 8, 5, (0, 0), (7, 4), dfs)
        if not dfs: order = order[:order.index((7, 4))+1]
        v += text(name, ox, 48, 24, t["ink"], "b") + text(f"{len(order)} visited", ox+236, 48, 19, t["mute"], "r", "end")
        r = lambda c, f, k="", d=0: f'<rect x="{ox+c[0]*P}" y="{72+c[1]*P}" width="{S}" height="{S}" rx="5" fill="{f}"' + (f' class="{k}" style="animation-delay:{d:.2f}s"' if k else "") + "/>"
        for y in range(5):
            for x in range(8): v += r((x, y), t["ink"] if (x, y) in walls else t["line"])
        for i, c in enumerate(order): v += r(c, lerp(t["flood"][1:], i/len(order)), "f", .3+i*.14)
        for i, c in enumerate(path): v += r(c, t["path"], "p", .6+len(order)*.14+i*.05)
        print(name, len(order), len(path)-1)
    st = "@keyframes f{0%{opacity:0}2%,78%{opacity:1}84%,100%{opacity:0}}@keyframes p{0%{opacity:0}2%,34%{opacity:1}40%,100%{opacity:0}}.f{animation:f 11s linear infinite backwards}.p{animation:p 11s linear infinite backwards}"
    return card(t, "BFS & DFS Lab", "Two searches, one maze, step by step", v, st, "BFS and DFS Lab: two searches solve one maze step by step")
def bird(t):
    v = text("60/60", 44, 138, 76, t["ink"], "b") + text("held-out test images", 48, 178, 21, t["mute"])
    for k, (lab, col) in enumerate((("bird", t["good"]), ("forest", t["path"]))):
        y0 = 46 + k*100
        v += text(lab, 322, y0+6, 20, t["mute"], "m")
        for i in range(30):
            v += f'<rect class="d" style="animation-delay:{.3+(i+k*30)*.05:.2f}s" x="{322+(i%10)*24}" y="{y0+16+(i//10)*20}" width="19" height="15" rx="4" fill="{col}"/>'
    st = "@keyframes d{0%{opacity:.12}2%,70%{opacity:1}78%,100%{opacity:.12}}.d{animation:d 10s linear infinite backwards}"
    return card(t, "Bird vs Forest", "ResNet-18, with its failures documented", v, st, "Bird vs Forest: ResNet-18 classifier, 60 of 60 held-out test images correct, failures documented")

for n, fn in dict(hero=hero, yolo=yolo, socimorrow=soci, bfs=bfs, bird=bird).items():
    for m, t in T.items(): (OUT / f"{n}-{m}.svg").write_text(fn(t).replace("BFS & DFS", "BFS &amp; DFS"))
