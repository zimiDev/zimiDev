"""Generate public GitHub profile metrics and Crimson SVG dashboards.
Only GitHub APIs, with standard-library Python; no third-party tracking services.
"""
import datetime as D
import html
import json
import os
import urllib.error
import urllib.parse
import urllib.request
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets/profile-v5/stats"
STREAK = ROOT / "assets/profile-v4/streak.svg"
USER = "zimiDev"
API = "https://api.github.com"
FONT = '-apple-system,Segoe UI,Noto Sans,Helvetica,Arial,sans-serif'
BG, PANEL, LINE, INK, MUTED, RED, SOFT = "#161012", "#211719", "#4c3033", "#f5eee5", "#cbbabc", "#ed4349", "#ff8988"
QUERY = """query($login:String!){user(login:$login){contributionsCollection{
  totalCommitContributions totalIssueContributions totalPullRequestContributions
  totalPullRequestReviewContributions totalRepositoryContributions
  contributionCalendar{totalContributions weeks{contributionDays{date contributionCount}}}
}}}"""


def request(path, data=None, public=False):
    """Use the workflow token; retry public REST calls anonymously if access is denied."""
    token = os.environ.get("GITHUB_TOKEN")
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "ZimiDev-profile-stats",
               "X-GitHub-Api-Version": "2022-11-28"}
    if token:
        headers["Authorization"] = "Bearer " + token
    if data is not None:
        headers["Content-Type"] = "application/json"
    body = json.dumps(data).encode() if data is not None else None
    for h in ([headers, {k:v for k,v in headers.items() if k != "Authorization"}]
              if public and token else [headers]):
        try:
            with urllib.request.urlopen(urllib.request.Request(API+path, body, h), timeout=30) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if not (public and "Authorization" in h and e.code in (401,403,404)):
                raise
    raise RuntimeError("GitHub API request failed")


def public_search(*terms):
    data = request("/search/issues?" + urllib.parse.urlencode(
        {"q": " ".join((*terms, "is:public")), "per_page": 1}), public=True)
    if data.get("incomplete_results") or not isinstance(data.get("total_count"), int):
        raise RuntimeError("GitHub search returned incomplete counts")
    return data["total_count"]


def collect():
    user = request("/users/" + USER, public=True)
    repos = []
    for page in range(1, 501):
        batch = request(f"/users/{USER}/repos?type=owner&per_page=100&page={page}", public=True)
        if not isinstance(batch, list):
            raise RuntimeError("Expected repository list")
        repos.extend(r for r in batch if r.get("private") is False and r.get("owner",{}).get("login","").lower() == USER.lower())
        if len(batch)<100:
            break
    else:
        raise RuntimeError("Repository pagination limit reached")
    g = request("/graphql", {"query":QUERY,"variables":{"login":USER}})
    if g.get("errors"):
        raise RuntimeError("GitHub GraphQL returned errors")
    c = g["data"]["user"]["contributionsCollection"]
    cal = c["contributionCalendar"]
    days = sorted((D.date.fromisoformat(d["date"]), int(d["contributionCount"])) for w in cal["weeks"] for d in w["contributionDays"])
    if not days or len({d for d,n in days}) != len(days) or sum(n for d,n in days)!=cal["totalContributions"]:
        raise RuntimeError("Invalid or incomplete contribution calendar")
    languages = Counter()
    original = [r for r in repos if not r.get("fork")]
    # Bytes are GitHub Linguist's code-language totals, not a measure of skill.
    for r in original:
        owner, name = r["full_name"].split("/",1)
        data = request("/repos/"+urllib.parse.quote(owner,safe="")+"/"+urllib.parse.quote(name,safe="")+"/languages",public=True)
        if not isinstance(data,dict) or any(not isinstance(v,int) or v<0 for v in data.values()):
            raise RuntimeError("Invalid language data")
        languages.update(data)
    counts = {
        "public repos": len(repos), "original repos": len(original),
        "forked repos": sum(bool(r.get("fork")) for r in repos),
        "archived repos": sum(bool(r.get("archived")) for r in repos),
        "stars received": sum(r["stargazers_count"] for r in repos),
        "forks received": sum(r["forks_count"] for r in repos),
        "followers": user["followers"], "following": user["following"],
        "public gists": user["public_gists"],
        "public PRs": public_search("is:pr", f"author:{USER}"),
        "merged PRs": public_search("is:pr", "is:merged", f"author:{USER}"),
        "open PRs": public_search("is:pr", "is:open", f"author:{USER}"),
        "public issues": public_search("is:issue", f"author:{USER}"),
        "closed issues": public_search("is:issue", "is:closed", f"author:{USER}"),
        "PRs reviewed": public_search("is:pr", f"reviewed-by:{USER}"),
    }
    contributions = {
        "commits": c["totalCommitContributions"], "PRs": c["totalPullRequestContributions"],
        "issues": c["totalIssueContributions"], "PR reviews": c["totalPullRequestReviewContributions"],
        "repositories created": c["totalRepositoryContributions"],
    }
    top = [(r["name"],r["stargazers_count"],r["forks_count"]) for r in sorted(repos,key=lambda r:(-r["stargazers_count"],r["name"].lower()))[:5]]
    return counts,cal["totalContributions"],days,contributions,languages,top


def escape(x): return html.escape(str(x),quote=True)
def tx(x,y,value,size=15,fill=INK,weight=500,anchor="start"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{weight}" fill="{fill}">{escape(value)}</text>'
def rect(x,y,w,h,fill=PANEL,stroke="none",rx=7):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}"/>'
def svg(title,w,h,body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" font-family="{FONT}">'
            f'<title>{escape(title)}</title>{rect(0,0,w,h,BG,LINE,12)}{body}</svg>\n')
def heading(title,sub=""):
    return tx(22,34,title,22,INK,700) + (tx(22,55,sub,12,MUTED) if sub else "")
def fmt(n): return f"{n:,}"
def stats_grid(title,sub,items):
    body=heading(title,sub)
    cols=3
    for i,(label,num) in enumerate(items):
        x=22+(i%cols)*173; y=74+(i//cols)*76
        body+=rect(x,y,164,66,PANEL,LINE,7)+tx(x+10,y+33,fmt(num),25,SOFT,750)+tx(x+10,y+54,label,11,MUTED)
    h=82+((len(items)+cols-1)//cols)*76
    return svg(title,560,h,body)
def streaks(days):
    runs=[]; cur=[]
    for d,n in days:
        if n>0:
            if cur and (d-cur[-1]).days != 1:
                runs.append(cur); cur=[]
            cur.append(d)
        elif cur:
            runs.append(cur); cur=[]
    if cur: runs.append(cur)
    best=max(runs,key=len,default=[])
    today=days[-1][0]
    live=runs[-1] if runs and (today-runs[-1][-1]).days<=1 else []
    return live,best
def activity(total,days,contrib):
    live,best=streaks(days)
    items=[("contributions",total),("active days",sum(n>0 for _,n in days)),("current streak",len(live)),("longest streak",len(best)),("commits",contrib["commits"]),("PRs",contrib["PRs"]),("issues",contrib["issues"]),("PR reviews",contrib["PR reviews"]),("repos created",contrib["repositories created"])]
    return stats_grid("Activity & streaks", "GitHub contribution calendar · trailing 12 months",items)
def heatmap(days):
    # Sunday-based weekly columns; retain the exact days from GitHub.
    end=days[-1][0]; start=days[0][0]-D.timedelta(days=(days[0][0].weekday()+1)%7)
    span=(end-start).days//7+1; cell=min(9,510//span); gap=1
    palette=["#302326","#57242a","#982c35","#da4149","#ff8988"]
    max_n=max(n for _,n in days)
    def level(n): return 0 if n==0 else min(4,1+int(3*n/max(1,max_n)))
    body=heading("Contribution graph",f"{days[0][0]:%d %b %Y} — {end:%d %b %Y}")
    month=None
    for d,n in days:
        delta=(d-start).days; col,row=divmod(delta,7)
        x=22+col*cell; y=86+row*cell
        if d.month!=month and (row==0 or month is None):
            body+=tx(x,77,d.strftime("%b"),9,MUTED); month=d.month
        body+=rect(x,y,cell-gap,cell-gap,palette[level(n)],rx=1.4)
    body+=tx(22,172,"Less",11,MUTED)
    for i,c in enumerate(palette): body+=rect(62+i*13,161,10,10,c,rx=2)
    body+=tx(135,172,"More",11,MUTED)
    return svg("Contribution graph",560,188,body)
def monthly(days):
    counts=Counter()
    for d,n in days: counts[d.strftime("%Y-%m")]+=n
    items=sorted(counts.items()); mx=max(counts.values(),default=1) or 1
    body=heading("Monthly activity","Contribution counts; first and current months may be partial")
    w=510/len(items)
    for i,(month,n) in enumerate(items):
        x=24+i*w; h=145*n/mx
        body+=rect(x,220-h,max(15,w-9),h,RED,rx=2)+tx(x+(w-9)/2,214-h,fmt(n),10,INK,600,"middle")+tx(x+(w-9)/2,238,month[5:],10,MUTED,500,"middle")
    return svg("Monthly contribution activity",560,253,body)
def languages_svg(langs):
    total=sum(langs.values()); items=langs.most_common(7)
    if len(langs)>7: items.append(("Other",total-sum(v for _,v in items)))
    colors=["#ff8988","#ef555b","#b93642","#8c4252","#d88b74","#c1a4a0","#84505c","#644450"]
    body=heading("Top languages","Public owned non-fork repositories · GitHub Linguist bytes")
    if total:
        x=22
        for i,(name,n) in enumerate(items):
            w=516*n/total
            body+=rect(x,74,w,15,colors[i],rx=0); x+=w
        for i,(name,n) in enumerate(items):
            y=117+i*29
            body+=rect(22,y-11,9,9,colors[i],rx=2)+tx(39,y,name,13,INK,600)+tx(535,y,f"{n/total:.1%}",13,MUTED,600,"end")
    else:
        body+=tx(22,100,"No language bytes reported",14,MUTED)
    return svg("Public repository languages",560,max(142,125+len(items)*29),body)
def top_repos(top):
    body=heading("Most-starred repositories","Public owned repos · stars and forks")
    for i,(name,stars,forks) in enumerate(top):
        y=82+44*i
        label=name if len(name)<38 else name[:35]+"…"
        body+=rect(22,y-14,516,39,PANEL,LINE,5)+tx(33,y+10,label,14,INK,600)+tx(526,y+10,f"★ {stars}   Forks {forks}",12,SOFT,600,"end")
    return svg("Top repositories",560,90+44*len(top),body)
def streak_svg(total,days):
    live,best=streaks(days)
    return stats_grid("Contribution streak", "Trailing 12 months · days", [("contributions",total),("current streak",len(live)),("longest streak",len(best))])


def dashboard(counts, total, days, contrib, langs, top, date):
    """A compact single canvas; detailed metrics remain available in the README."""
    w, h = 720, 620
    live, best = streaks(days)
    defs = '<defs><linearGradient id="surface" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#211518"/><stop offset="1" stop-color="#110e10"/></linearGradient><linearGradient id="bar" x1="0" y1="1" x2="0" y2="0"><stop stop-color="#78252e"/><stop offset="1" stop-color="#f25a62"/></linearGradient></defs>'
    body = defs + rect(1,1,w-2,h-2,"url(#surface)",LINE,13)
    body += rect(20,24,4,32,RED,rx=2)
    body += tx(34,39,"Engineering activity",23,INK,750)
    body += tx(34,57,"Activity: past year · public repo and PR totals",13,MUTED)
    body += tx(700,38,date+" UTC",12,MUTED,500,"end")
    kpis = [("Contributions",total),("Commits",contrib["commits"]),("Public repos",counts.get("public repos",0)),("Merged PRs",counts.get("merged PRs",0))]
    for i,(label,n) in enumerate(kpis):
        x=20+i*172
        body+=rect(x,73,164,76,"#2a1b20",LINE,8)+rect(x+12,84,19,3,RED,rx=1.5)
        body+=tx(x+12,116,fmt(n),28,INK,750)+tx(x+12,136,label,14,MUTED)
    quick = [("Stars",counts.get("stars received",0)),("Followers",counts.get("followers",0)),("Current streak",len(live)),("Best streak",len(best))]
    body+=rect(20,159,680,59,"#1d1518",LINE,8)
    for i,(label,n) in enumerate(quick):
        x=20+i*170
        if i: body+=rect(x,171,1,35,LINE,rx=0)
        body+=tx(x+12,185,fmt(n)+("d" if i>=2 else ""),20,SOFT,700)+tx(x+12,204,label,13,MUTED)
    # Contribution calendar, cells sized from the actual calendar span.
    body+=rect(20,230,680,151,PANEL,LINE,8)
    body+=tx(34,253,"Contribution calendar",17,INK,700)
    body+=tx(686,253,f"{sum(n>0 for _,n in days)} active days",13,MUTED,500,"end")
    start=days[0][0]-D.timedelta(days=(days[0][0].weekday()+1)%7)
    span=(days[-1][0]-start).days//7+1
    step=min(12,652/span)
    palette=["#38262c","#64262f","#9b303d","#d44750","#ff8b88"]
    maximum=max(n for _,n in days)
    # Avoid colliding labels for the first partial week/month.
    month=days[0][0].month if days[0][0].day>20 else None
    for d,n in days:
        col,row=divmod((d-start).days,7); x=34+col*step; y=280+row*step
        if d.month!=month and (row==0 or month is None):
            body+=tx(x,273,d.strftime("%b"),11,MUTED); month=d.month
        level=0 if n==0 else min(4,1+int(3*n/max(1,maximum)))
        body+=rect(x,y,step-2,step-2,palette[level],rx=2)
    # Two aligned visualizations within one dashboard.
    body+=rect(20,392,340,204,PANEL,LINE,8)+rect(372,392,328,204,PANEL,LINE,8)
    body+=tx(34,417,"Monthly contributions",17,INK,700)+tx(386,417,"Language distribution",17,INK,700)
    monthly_counts=Counter()
    for d,n in days: monthly_counts[d.strftime("%Y-%m")]+=n
    items=sorted(monthly_counts.items()); peak=max(monthly_counts.values(),default=1) or 1
    step=310/len(items); baseline=565
    for y in (445,485,525,565):
        body+=rect(34,y,310,0.6,LINE,rx=0)
    for i,(m,n) in enumerate(items):
        x=35+i*step; bh=107*n/peak
        body+=rect(x,baseline-bh,max(3,step-5),max(0.8,bh),"url(#bar)" if n else LINE,rx=2)
        if i%2==0 or i==len(items)-1: body+=tx(x+(step-5)/2,582,m[-2:],10,MUTED,500,"middle")
    body+=tx(344,440,"Peak "+fmt(max(monthly_counts.values(),default=0)),12,MUTED,500,"end")
    lang_total=sum(langs.values())
    top_langs=langs.most_common(5)
    if len(langs)>5: top_langs.append(("Other",lang_total-sum(n for _,n in top_langs)))
    colors=["#fa8586","#e94d57","#a63849","#a97077","#d18f77","#77505a"]
    if lang_total:
        x=386
        for i,(label,n) in enumerate(top_langs):
            sw=300*n/lang_total
            body+=rect(x,433,sw,10,colors[i],rx=0); x+=sw
        for i,(label,n) in enumerate(top_langs):
            y=464+23*i
            body+=rect(386,y-10,9,9,colors[i],rx=2)
            body+=tx(402,y,label[:24],14,INK,500)+tx(686,y,f"{n/lang_total:.1%}",14,MUTED,600,"end")
    else:
        body+=tx(386,464,"No language bytes reported",14,MUTED)
    body+=tx(20,612,"GitHub API · updated every 6 hours",11,MUTED)
    body+=tx(700,612,"Repository language bytes",11,MUTED,500,"end")
    return svg("ZimiDev engineering activity dashboard",w,h,body)


def mobile_dashboard(counts,total,days,contrib,langs,top,date):
    """Mobile layout: readable two-column KPIs and full-width charts."""
    w,h=360,772
    live,best=streaks(days)
    body=rect(1,1,w-2,h-2,"#181114",LINE,12)
    body+=rect(12,15,3,27,RED,rx=1.5)+tx(22,31,"Engineering activity",19,INK,750)
    body+=tx(22,47,date+" UTC · GitHub API",11,MUTED)
    kpis=[("Contributions",total),("Commits",contrib["commits"]),("Public repos",counts.get("public repos",0)),("Merged PRs",counts.get("merged PRs",0))]
    for i,(label,n) in enumerate(kpis):
        x=12+(i%2)*172; y=60+(i//2)*72
        body+=rect(x,y,164,64,"#2a1b20",LINE,8)+tx(x+10,y+30,fmt(n),26,INK,750)+tx(x+10,y+51,label,15,MUTED)
    body+=rect(12,204,336,91,PANEL,LINE,8)
    quick=[("Stars",counts.get("stars received",0)),("Followers",counts.get("followers",0)),("Current streak",len(live)),("Best streak",len(best))]
    for i,(label,n) in enumerate(quick):
        x=24+(i%2)*168;y=226+(i//2)*39
        body+=tx(x,y,fmt(n)+("d" if i>=2 else ""),19,SOFT,700)+tx(x,y+17,label,13,MUTED)
    body+=rect(12,305,336,113,PANEL,LINE,8)
    body+=tx(24,329,"Contribution calendar",16,INK,700)
    body+=tx(336,329,str(sum(n>0 for _,n in days))+" active days",11,MUTED,500,"end")
    start=days[0][0]-D.timedelta(days=(days[0][0].weekday()+1)%7)
    span=(days[-1][0]-start).days//7+1; step=312/span
    palette=["#38262c","#64262f","#9b303d","#d44750","#ff8b88"]
    maximum=max(n for _,n in days)
    month=days[0][0].month if days[0][0].day>20 else None
    last_label=-10
    for d,n in days:
        col,row=divmod((d-start).days,7); x=24+col*step; y=358+row*step
        if month!=d.month and (row==0 or month is None) and col-last_label>=8:
            body+=tx(x,350,d.strftime("%b"),11,MUTED);month=d.month;last_label=col
        level=0 if n==0 else min(4,1+int(3*n/max(1,maximum)))
        body+=rect(x,y,step-1,step-1,palette[level],rx=1)
    body+=rect(12,428,336,145,PANEL,LINE,8)
    body+=tx(24,452,"Monthly contributions",16,INK,700)
    counts_by_month=Counter()
    for d,n in days: counts_by_month[d.strftime("%Y-%m")]+=n
    items=sorted(counts_by_month.items()); peak=max(counts_by_month.values(),default=0)
    baseline=548; step=312/len(items)
    body+=tx(336,453,"Peak "+fmt(peak),11,MUTED,500,"end")
    for y in (475,510,548):body+=rect(24,y,312,0.6,LINE,rx=0)
    for i,(m,n) in enumerate(items):
        x=24+i*step; bh=73*n/max(1,peak)
        body+=rect(x,baseline-bh,max(3,step-4),max(0.8,bh),RED if n else LINE,rx=2)
        if i%2==0 or i==len(items)-1:body+=tx(x+(step-4)/2,563,m[-2:],11,MUTED,500,"middle")
    body+=rect(12,583,336,165,PANEL,LINE,8)
    body+=tx(24,606,"Language distribution",16,INK,700)
    lang_total=sum(langs.values()); items=langs.most_common(5)
    if len(langs)>5:items.append(("Other",lang_total-sum(n for _,n in items)))
    colors=["#fa8586","#e94d57","#a63849","#a97077","#d18f77","#77505a"]
    if lang_total:
        for i,(label,n) in enumerate(items):
            y=626+i*20
            body+=rect(24,y-10,8,8,colors[i],rx=2)+tx(38,y,label[:23],14,INK,500)+tx(336,y,f"{n/lang_total:.1%}",14,MUTED,600,"end")
    else:body+=tx(24,632,"No language bytes reported",14,MUTED)
    body+=tx(12,763,"Activity: past year · repo totals: public",11,MUTED)
    return svg("ZimiDev engineering activity — mobile dashboard",w,h,body)


def metrics_markdown(data,date):
    """Accessible text equivalent of every chart; no image-only statistics."""
    counts,total,days,contrib,langs,top=data
    live,best=streaks(days)
    out=["# GitHub statistics","",f"Updated {date} UTC · automatically refreshed every six hours.","",
         "## Public repository and search totals",""]
    out += [f"- **{k.capitalize()}:** {fmt(v)}" for k,v in counts.items()]
    out += ["","## Contribution activity (trailing 12 months)","",
            f"- **Contributions:** {fmt(total)}",f"- **Active days:** {sum(n>0 for _,n in days)}",
            f"- **Current streak:** {len(live)} days",f"- **Longest streak:** {len(best)} days"]
    out += [f"- **{k.capitalize()}:** {fmt(v)}" for k,v in contrib.items()]
    out += ["","## Monthly contributions","","The first and last months may be partial.",""]
    months=Counter()
    for d,n in days:months[d.strftime("%Y-%m")]+=n
    out += [f"- {m}: **{fmt(n)}**" for m,n in sorted(months.items())]
    out += ["","## Languages","","GitHub Linguist bytes in public, owned, non-fork repositories (not a proficiency score).",""]
    lang_total=sum(langs.values())
    if lang_total:
        out += [f"- {html.escape(name)}: **{n/lang_total:.1%}** ({fmt(n)} bytes)" for name,n in langs.most_common()]
    else:out += ["No language bytes reported."]
    out += ["","## Top repositories","","Ranked by stars received; ties ordered by name.",""]
    out += [f"- [{html.escape(name)}](https://github.com/{USER}/{urllib.parse.quote(name,safe='')}): {fmt(stars)} stars · {fmt(forks)} forks" for name,stars,forks in top]
    out += ["","[Back to profile](https://github.com/"+USER+")",""]
    return "\n".join(out)


def render(data):
    counts,total,days,contrib,langs,top=data
    date=D.datetime.now(D.timezone.utc).strftime("%d %b %Y")
    return {
        "dashboard.svg":dashboard(counts,total,days,contrib,langs,top,date),
        "dashboard-mobile.svg":mobile_dashboard(counts,total,days,contrib,langs,top,date),
        "overview.svg":stats_grid("GitHub overview",f"Public GitHub data · {date} UTC",list(counts.items())),
        "activity.svg":activity(total,days,contrib),
        "contributions.svg":heatmap(days),
        "monthly.svg":monthly(days),
        "languages.svg":languages_svg(langs),
        "top-repositories.svg":top_repos(top),
    }


def main():
    # Collect and render everything before writing; preserve last successful snapshot on API failure.
    data=collect()
    cards=render(data)
    streak=streak_svg(data[1],data[2])
    OUT.mkdir(parents=True,exist_ok=True)
    for name,value in cards.items(): (OUT/name).write_text(value,encoding="utf-8")
    (OUT / "metrics.md").write_text(metrics_markdown(data,D.datetime.now(D.timezone.utc).strftime("%d %b %Y")),encoding="utf-8")
    STREAK.write_text(streak,encoding="utf-8")
    print(f"Rendered {len(cards)} Crimson cards and streak snapshot.")

if __name__=="__main__":
    main()
