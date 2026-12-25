"""Draws the Activity section of the profile README from live GitHub data.

Standard library only. Needs GITHUB_TOKEN and USERNAME.
Run with --sample to draw made-up data locally.
"""
import datetime as dt
import json
import math
import os
import random
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "..", "assets", "activity")
FONTS = open(os.path.join(HERE, "fonts.css")).read()
CYAN, VIOLET, PINK, GREEN = "#22d3ee", "#a78bfa", "#f472b6", "#4ade80"
OUTLINE = 'stroke="#0d0e16" stroke-width="5" stroke-linejoin="round" paint-order="stroke"'
TEXT, SOFT, MUTED = "#e8eaf6", "#c5c9e0", "#9aa0bd"


# ---------- data
def query(q, **v):
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        json.dumps({"query": q, "variables": v}).encode(),
        {"Authorization": "bearer " + os.environ["GITHUB_TOKEN"], "User-Agent": "profile-activity"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        body = json.load(r)
    if body.get("errors"):
        sys.exit(f"GitHub API error: {body['errors']}")
    return body["data"]["user"]


def fetch(login):
    created = dt.date.fromisoformat(query("query($u:String!){user(login:$u){createdAt}}", u=login)["createdAt"][:10])
    today = dt.datetime.now(dt.timezone.utc).date()
    days = {}
    for year in range(created.year, today.year + 1):
        cal = query(
            """query($u:String!,$a:DateTime!,$b:DateTime!){user(login:$u){contributionsCollection(from:$a,to:$b){
            contributionCalendar{weeks{contributionDays{date contributionCount}}}}}}""",
            u=login, a=f"{year}-01-01T00:00:00Z", b=f"{year}-12-31T23:59:59Z",
        )["contributionsCollection"]["contributionCalendar"]
        for w in cal["weeks"]:
            for d in w["contributionDays"]:
                day = dt.date.fromisoformat(d["date"])
                if day.year == year and day <= today:
                    days[day] = d["contributionCount"]
    langs, repos, after = {}, 0, None
    while True:
        page = query(
            """query($u:String!,$c:String){user(login:$u){repositories(first:100,after:$c,ownerAffiliations:OWNER,isFork:false,privacy:PUBLIC){
            totalCount pageInfo{hasNextPage endCursor} nodes{languages(first:20){edges{size node{name color}}}}}}}""",
            u=login, c=after,
        )["repositories"]
        repos = page["totalCount"]
        for n in page["nodes"]:
            for e in n["languages"]["edges"]:
                k = e["node"]["name"]
                langs[k] = (langs.get(k, (0, 0))[0] + e["size"], e["node"]["color"] or MUTED)
        if not page["pageInfo"]["hasNextPage"]:
            return days, langs, repos, today
        after = page["pageInfo"]["endCursor"]


def sample():
    random.seed(3)
    today = dt.date.today()
    days = {today - dt.timedelta(i): max(0, int(random.gauss(5 - i / 90, 3))) for i in range(500)}
    days[today - dt.timedelta(30)] = 48
    langs = {"JavaScript": (580, "#f1e05a"), "Python": (220, "#3572A5"), "TypeScript": (170, "#3178c6"),
             "C++": (60, "#f34b7d"), "CSS": (40, "#663399"), "HTML": (20, "#e34c26")}
    return days, langs, 31, today


# ---------- drawing
def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;")


def text(x, y, s, size=16, fill=TEXT, font="D", weight=500, anchor="start", extra=""):
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-family="{font},sans-serif" font-size="{size}" font-weight="{weight}" '
            f'fill="{fill}" text-anchor="{anchor}" {extra}>{esc(s)}</text>')


def rgb(h):
    return [int(h[i:i + 2], 16) for i in (1, 3, 5)]


def mix(a, b, t):
    return "#" + "".join(f"{round(p + (q - p) * t):02x}" for p, q in zip(rgb(a), rgb(b)))


def ramp(t):
    return mix(CYAN, VIOLET, t * 2) if t < .5 else mix(VIOLET, PINK, t * 2 - 1)


def frame(w, h, title, body, css=""):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{esc(title)}"><title>{esc(title)}</title><style>{FONTS}
@keyframes pulse{{50%{{opacity:.25}}}}.pulse{{animation:pulse 2s ease-in-out infinite}}
@keyframes rise{{from{{transform:scaleY(0)}}to{{transform:none}}}}.rise{{transform-box:fill-box;transform-origin:bottom;animation:rise .9s cubic-bezier(.2,.8,.2,1) both}}
@keyframes wide{{from{{transform:scaleX(0)}}to{{transform:none}}}}.wide{{transform-box:fill-box;transform-origin:left;animation:wide 1s cubic-bezier(.2,.8,.2,1) both}}
{css}@media(prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style><defs>
<linearGradient id="ln" x1="0" y1="0" x2="1" y2="1"><stop stop-color="{CYAN}" stop-opacity=".7"/><stop offset=".5" stop-color="{VIOLET}" stop-opacity=".3"/><stop offset="1" stop-color="{PINK}" stop-opacity=".7"/></linearGradient>
<linearGradient id="au"><stop stop-color="{CYAN}"/><stop offset=".5" stop-color="{VIOLET}"/><stop offset="1" stop-color="{PINK}"/></linearGradient>
<linearGradient id="fall" x1="0" x2="0" y1="0" y2="1"><stop stop-color="{VIOLET}" stop-opacity=".55"/><stop offset="1" stop-color="{VIOLET}" stop-opacity="0"/></linearGradient>
<pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1" fill="#fff" opacity=".05"/></pattern></defs>
<rect x=".75" y=".75" width="{w - 1.5}" height="{h - 1.5}" rx="20" fill="#0d0e16"/><rect x=".75" y=".75" width="{w - 1.5}" height="{h - 1.5}" rx="20" fill="url(#dots)" stroke="url(#ln)" stroke-width="1.5"/>{body}</svg>'''


def heading(s, colour):
    return f'<rect x="24" y="24" width="5" height="22" rx="2.5" fill="{colour}"/>' + text(40, 42, s, 20, weight=700)


def nice(d):
    return f"{d.day} {d:%b %Y}"


def city(days, today, weeks, w, h, x0, y0, wk, dy, tallest, total, chips):
    """Isometric skyline: one building per day, taller and pinker means busier."""
    start = today - dt.timedelta((today.weekday() + 1) % 7 + 7 * (weeks - 1))
    shown = [start + dt.timedelta(i) for i in range((today - start).days + 1)]
    peak = max(days.get(d, 0) for d in shown) or 1
    best = max(shown, key=lambda d: days.get(d, 0))
    random.seed(11)
    b = "".join(f'<circle class="{"pulse" if i % 3 == 0 else ""}" '
                f'style="animation-delay:{random.random() * 2:.1f}s" cx="{random.uniform(24, w - 24):.0f}" '
                f'cy="{random.uniform(80, h * .5):.0f}" r="{random.choice([.8, 1.1, 1.5])}" fill="#fff" opacity=".45"/>' for i in range(34))
    b += heading("Contribution city", CYAN)
    if weeks < 52:
        b += text(40, 66, f"last {weeks} weeks", 14.5, MUTED)
    label, month = "", None
    P = lambda a, c: (x0 + a * wk[0] + c * dy[0], y0 + a * wk[1] + c * dy[1])
    pts = lambda q: " ".join(f"{x:.1f},{y:.1f}" for x, y in q)
    for i, day in enumerate(shown):
        a, c = divmod(i, 7)
        n = days.get(day, 0)
        t = math.sqrt(n / peak)
        z = 2 + t * tallest if n else 2
        col = ramp(t) if n else "#23273c"
        g = .1  # street between buildings
        A, B, C, D = P(a + g, c + g), P(a + 1 - g, c + g), P(a + 1 - g, c + 1 - g), P(a + g, c + 1 - g)
        up = lambda p: (p[0], p[1] - z)
        shape = (f'<polygon points="{pts([D, C, up(C), up(D)])}" fill="{mix(col, "#0d0e16", .38)}"/>'
                 f'<polygon points="{pts([C, B, up(B), up(C)])}" fill="{mix(col, "#0d0e16", .6)}"/>'
                 f'<polygon points="{pts([up(A), up(B), up(C), up(D)])}" fill="{col}"/>')
        if z > 34:
            for k in range(int((z - 14) // 12)):
                wx, wy = (D[0] + C[0]) / 2, (D[1] + C[1]) / 2 - 10 - k * 12
                shape += f'<rect class="{"pulse" if (i + k) % 4 == 0 else ""}" style="animation-delay:{(i * 7 + k) % 20 / 10}s" x="{wx - 2:.1f}" y="{wy:.1f}" width="4" height="5" fill="#fff3c4" opacity=".85"/>'
        b += f'<g class="rise" style="animation-delay:{a * .018:.2f}s">{shape}</g>' if n else shape
        if c == 0 and day.month != month:
            month = day.month
            q = P(a, 7)
            crowded = a == 0 and (day + dt.timedelta(21)).month != month  # next month's label is too close
            if a < weeks - 1 and not crowded:
                label += text(q[0] + 2, q[1] + 18, f"{day:%b}", 13, MUTED, "M")
    b += label
    ai, ci = divmod((best - start).days, 7)
    bx, by = P(ai + .5, ci + .5)
    top = by - tallest - 2
    side = "end" if bx > w * .55 else "start"
    off = -12 if side == "end" else 12
    b += (f'<circle class="pulse" cx="{bx:.1f}" cy="{top - 10:.1f}" r="4" fill="{PINK}"/>'
          + text(bx + off, top - 6, f"busiest day: {days.get(best, 0)}, {best.day} {best:%b}", 14, PINK, "M", anchor=side, extra=OUTLINE))
    b += text(w - 24, 47, f"{total:,}", 34, "url(#au)", weight=700, anchor="end") + text(w - 24, 69, "contributions, past year", 14.5, MUTED, anchor="end")
    for i, (value, name) in enumerate(chips):
        x = 24 + i * 150
        b += text(x, h - 44, value, 24, [CYAN, VIOLET, PINK][i % 3], weight=700) + text(x, h - 23, name, 14.5, MUTED)
    return frame(w, h, f"Contribution city: {total:,} contributions in the past year, busiest day {days.get(best, 0)} on {nice(best)}", b)


def streaks(days, today):
    order = sorted(days)
    runs, run = [], []
    for d in order:
        run = run + [d] if days[d] else []
        if run:
            runs.append(run)
    longest = max(runs, key=len, default=[])
    end = today if days.get(today) else today - dt.timedelta(1)
    now = 0
    while days.get(end - dt.timedelta(now)):
        now += 1
    return now, longest


def streak_card(days, today):
    now, longest = streaks(days, today)
    share = now / len(longest) if longest else 0
    R, L = 62, 2 * math.pi * 62
    b = heading("Streak", PINK)
    b += f'<circle cx="108" cy="146" r="{R}" fill="none" stroke="#262a3d" stroke-width="11"/>'
    if share:
        b += (f'<circle class="ring" cx="108" cy="146" r="{R}" fill="none" stroke="url(#au)" stroke-width="11" stroke-linecap="round" '
              f'stroke-dasharray="{L * share:.1f} {L:.1f}" transform="rotate(-90 108 146)"/>')
    b += (f'<path class="flame" d="M108 70c8 9 13 14 13 22a13 13 0 0 1-26 0c0-5 3-8 5-11 2 3 3 4 5 5 0-6 0-11 3-16z" fill="{PINK}" stroke="#0d0e16" stroke-width="4" paint-order="stroke"/>'
          + text(108, 160, now, 42, weight=700, anchor="middle") + text(108, 181, "day" if now == 1 else "days", 14.5, MUTED, anchor="middle"))
    b += text(204, 96, "current streak", 17, SOFT)
    b += text(204, 120, "best run so far" if longest and now == len(longest) else "today still counts" if not days.get(today) else "still going", 14.5, MUTED)
    b += '<path d="M204 138h262" stroke="#2c3047"/>'
    b += text(204, 178, len(longest), 32, VIOLET, weight=700) + text(204 + 19 * len(str(len(longest))) + 12, 176, "days, longest streak", 16, SOFT)
    if longest:
        b += text(204, 204, f"{nice(longest[0])} to {nice(longest[-1])}", 14.5, MUTED)
    return frame(490, 258, f"Current streak {now} days, longest streak {len(longest)} days", b,
                 "@keyframes flame{50%{transform:scale(1.12,1.2)}}.flame{transform-box:fill-box;transform-origin:bottom;animation:flame 1.4s ease-in-out infinite}\n"
                 f"@keyframes ring{{from{{stroke-dasharray:0 {L:.1f}}}}}.ring{{animation:ring 1.4s cubic-bezier(.2,.8,.2,1) both}}\n")


def rhythm_card(days, year):
    names = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    sums = [sum(days[d] for d in year if d.weekday() == i) for i in range(7)]
    top, peak = sums.index(max(sums)), max(sums) or 1
    b = heading("Weekly rhythm", CYAN)
    for i, n in enumerate(sums):
        x, z = 28 + i * 63, max(3, 112 * n / peak)
        b += (f'<rect class="rise" style="animation-delay:{i * .08:.2f}s" x="{x}" y="{198 - z:.1f}" width="50" height="{z:.1f}" rx="7" fill="{CYAN if i == top else "#2b5566"}"/>'
              + text(x + 25, 190 - z, n, 15, TEXT if i == top else MUTED, weight=700, anchor="middle")
              + text(x + 25, 220, names[i], 14.5, TEXT if i == top else MUTED, "M", anchor="middle"))
    b += text(466, 42, "contributions by weekday", 14.5, MUTED, anchor="end")
    return frame(490, 258, "Contributions by weekday, past year: " + ", ".join(f"{a} {n}" for a, n in zip(names, sums)), b)


def growth_card(days, year):
    months = {}
    for d in year:
        months[(d.year, d.month)] = months.get((d.year, d.month), 0) + days[d]
    keys = sorted(months)[-12:]
    vals = [months[k] for k in keys]
    peak = max(vals) or 1
    pts = [(34 + i * 422 / (len(vals) - 1), 198 - 112 * v / peak) for i, v in enumerate(vals)]
    curve = f"M{pts[0][0]:.1f} {pts[0][1]:.1f}" + "".join(
        f"C{(p[0] + q[0]) / 2:.1f} {p[1]:.1f} {(p[0] + q[0]) / 2:.1f} {q[1]:.1f} {q[0]:.1f} {q[1]:.1f}" for p, q in zip(pts, pts[1:]))
    b = heading("Month by month", VIOLET) + text(466, 42, "contributions", 14.5, MUTED, anchor="end")
    b += '<path d="M34 198h422" stroke="#2c3047"/>'
    b += f'<path d="{curve}L456 198L34 198Z" fill="url(#fall)"/><path class="draw" pathLength="100" stroke-dasharray="100" d="{curve}" fill="none" stroke="{VIOLET}" stroke-width="3.5" stroke-linecap="round"/>'
    top = vals.index(max(vals))
    for i, (x, y) in enumerate(pts):
        mark = i in (top, len(pts) - 1)
        if mark:
            anchor = "end" if i > len(pts) - 3 else "middle"
            b += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="{PINK if i == top else VIOLET}" stroke="#0d0e16" stroke-width="2"/>'
            if i == top or abs(top - i) > 1 or abs(pts[top][1] - y) > 24:
                b += text(x + (6 if anchor == "end" else 0), y - 12, vals[i], 16, weight=700, anchor=anchor, extra=OUTLINE)
        b += text(x, 220, dt.date(*keys[i], 1).strftime("%b"), 12.5, MUTED, "M", anchor="middle")
    b += text(24, 243, f"{dt.date(*keys[-1], 1):%B} is still being counted", 13.5, MUTED)
    return frame(490, 258, "Contributions by month: " + ", ".join(f"{dt.date(*k, 1):%b %Y} {v}" for k, v in zip(keys, vals)), b,
                 "@keyframes draw{from{stroke-dashoffset:100}to{stroke-dashoffset:0}}.draw{animation:draw 2s ease-out both}\n")


def language_card(langs):
    total = sum(s for s, _ in langs.values()) or 1
    order = sorted(langs.items(), key=lambda kv: -kv[1][0])
    rows = [(k, s / total, c) for k, (s, c) in order[:5]]
    rest = 1 - sum(r[1] for r in rows)
    if rest > .001:
        rows.append(("Other", rest, "#5b6188"))
    b = heading("What the code is made of", GREEN)
    x, W = 24.0, 442
    b += '<clipPath id="bar"><rect x="24" y="68" width="442" height="22" rx="11"/></clipPath><g clip-path="url(#bar)"><g class="wide">'
    for name, share, c in rows:
        b += f'<rect x="{x:.1f}" y="68" width="{max(0, share * W - 2):.1f}" height="22" fill="{c}"/>'
        x += share * W
    b += "</g></g>"
    for i, (name, share, c) in enumerate(rows):
        cx, cy = 24 + (i % 2) * 230, 126 + (i // 2) * 34
        pct = f"{share * 100:.0f}%" if share >= .01 else "<1%"
        b += (f'<rect x="{cx}" y="{cy - 12}" width="14" height="14" rx="4" fill="{c}"/>' + text(cx + 24, cy, name, 16.5)
              + text(cx + 206, cy, pct, 16, SOFT, weight=700, anchor="end"))
    b += text(24, 236, "share of code size, public repos", 14.5, MUTED)
    return frame(490, 258, "Languages by code size: " + ", ".join(f"{n} {s * 100:.0f}%" for n, s, _ in rows), b)


def main():
    days, langs, repos, today = sample() if "--sample" in sys.argv else fetch(os.environ["USERNAME"])
    year = [d for d in sorted(days) if d > today - dt.timedelta(365)]
    total = sum(days[d] for d in year)
    active = sum(1 for d in year if days[d])
    chips = [(f"{active}", "active days"), (f"{total / max(1, active):.1f}", "per active day"), (f"{repos}", "public repos")]
    files = {
        "city": city(days, today, 53, 1000, 452, 84, 146, (15.6, 3.2), (-7.5, 7), 105, total, chips),
        "city-mobile": city(days, today, 22, 490, 430, 74, 210, (16.6, 3.4), (-7.5, 7), 90, total, chips),
        "streak": streak_card(days, today),
        "rhythm": rhythm_card(days, year),
        "growth": growth_card(days, year),
        "languages": language_card(langs),
    }
    os.makedirs(OUT, exist_ok=True)
    for name, svg in files.items():
        with open(os.path.join(OUT, name + ".svg"), "w") as f:
            f.write(svg)
        print(name, len(svg) // 1024, "KB")


main()
