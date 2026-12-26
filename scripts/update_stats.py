"""Draws the streak card and activity graph from GitHub's contribution calendar. Standard library only."""
import datetime as D, json, os, urllib.request
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets/profile-v2"
FONT = 'font-family="-apple-system,Segoe UI,Noto Sans,Helvetica,Arial,sans-serif"'
QUERY = 'query{user(login:"zimiDev"){contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{date contributionCount}}}}}}'

def fetch():
    req = urllib.request.Request("https://api.github.com/graphql", json.dumps({"query": QUERY}).encode(),
                                 {"Authorization": "Bearer " + os.environ["GITHUB_TOKEN"], "User-Agent": "zimiDev-profile"})
    with urllib.request.urlopen(req, timeout=30) as r:
        cal = json.load(r)["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    days = [(D.date.fromisoformat(d["date"]), d["contributionCount"]) for w in cal["weeks"] for d in w["contributionDays"]]
    return cal["totalContributions"], sorted(days)

def fmt(d): return f"{d:%b} {d.day}"
def span(run): return f"{fmt(run[0])} to {fmt(run[-1])}" if run else "no active streak"

def streaks(days):
    runs, cur = [], []
    for d, n in days:
        if n: cur.append(d)
        elif cur: runs.append(cur); cur = []
    if cur: runs.append(cur)
    best = max(runs, key=len, default=[])
    # Today may still be empty, so a run that ended yesterday is current.
    live = runs[-1] if runs and (days[-1][0] - runs[-1][-1]).days <= 1 else []
    return live, best

def streak_svg(total, days):
    live, best = streaks(days)
    col = lambda x, n, l, s: (f'<text x="{x}" y="72" text-anchor="middle" font-size="34" font-weight="600" fill="#f0f6fc">{n}</text>'
        f'<text x="{x}" y="112" text-anchor="middle" font-size="14" fill="#c9d1d9">{l}</text><text x="{x}" y="136" text-anchor="middle" font-size="12" fill="#8b949e">{s}</text>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 560 168" {FONT}><rect width="560" height="168" rx="8" fill="#161b22"/><path d="M187 28V140M373 28V140" stroke="#30363d"/>'
        + col(93, total, "Contributions", "last year") + col(280, len(live), "Current streak", span(live)) + col(466, len(best), "Longest streak", span(best))
        + '<circle cx="280" cy="60" r="34" fill="none" stroke="#f0f6fc" stroke-width="3" stroke-dasharray="3 4"/></svg>')

def activity_svg(days):
    w = days[-31:]; step = max(1, -(-max(n for _, n in w) // 5)); top = step * 5
    X = lambda i: 60 + i * 25; Y = lambda n: 250 - n / top * 180
    g = "".join(f'<path d="M60 {Y(k)}H810" stroke="#30363d" stroke-dasharray="2 4"/><text x="48" y="{Y(k)+4}" text-anchor="end" font-size="12" fill="#8b949e">{k}</text>' for k in range(0, top + 1, step))
    g += "".join(f'<text x="{X(i)}" y="276" text-anchor="middle" font-size="12" fill="#8b949e">{fmt(d)}</text>' for i, (d, _) in enumerate(w) if i % 5 == 0)
    p = [f"{X(i)} {Y(n):.1f}" for i, (_, n) in enumerate(w)]
    g += f'<path d="M60 250L{"L".join(p)}L{X(len(w)-1)} 250Z" fill="#f0f6fc" fill-opacity=".07"/><path d="M{"L".join(p)}" fill="none" stroke="#f0f6fc" stroke-width="2.5" stroke-linejoin="round"/>'
    g += "".join(f'<rect x="{X(i)-3}" y="{Y(n)-3:.1f}" width="6" height="6" fill="#f0f6fc"/>' for i, (_, n) in enumerate(w))
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 846 296" {FONT}><rect width="846" height="296" rx="8" fill="#161b22"/><text x="423" y="38" text-anchor="middle" font-size="15" font-weight="600" fill="#f0f6fc">Contributions in the last 31 days</text>{g}</svg>'

def write(total, days):
    (OUT / "streak.svg").write_text(streak_svg(total, days))
    (OUT / "activity.svg").write_text(activity_svg(days))

if __name__ == "__main__":
    write(*fetch())
