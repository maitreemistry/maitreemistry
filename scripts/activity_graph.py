"""Draw assets/activity.svg: an area chart of the last 31 days of GitHub contributions.

Run by .github/workflows/activity-graph.yml. Needs GITHUB_TOKEN in the environment.
Usage: python scripts/activity_graph.py <username> <output.svg> [--sample]
"""
import datetime as dt
import json
import os
import random
import sys
import urllib.request

DAYS = 31
W, H = 840, 330
LEFT, RIGHT, TOP, BOTTOM = 64, 32, 90, 56
BG, BAR, GRID = "#21152B", "#2F1F3D", "#4C3560"
LINE, POINT, LABEL, TEXT = "#EDA74F", "#F08BAE", "#BBA3C2", "#F6E6E4"
FONT = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"

QUERY = """query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar { weeks { contributionDays { date contributionCount } } }
    }
  }
}"""


def fetch(login, token):
    body = json.dumps({"query": QUERY, "variables": {"login": login}}).encode()
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=body,
        headers={"Authorization": f"bearer {token}", "Content-Type": "application/json",
                 "User-Agent": "profile-activity-graph"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        data = json.load(r)
    if "errors" in data:
        raise SystemExit(f"GraphQL error: {data['errors']}")
    weeks = data["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]
    days = [(d["date"], d["contributionCount"]) for w in weeks for d in w["contributionDays"]]
    days.sort()
    return days[-DAYS:]


def sample():
    today = dt.date.today()
    return [((today - dt.timedelta(days=DAYS - 1 - i)).isoformat(), random.choice([0, 0, 1, 2, 3, 5, 8, 12]))
            for i in range(DAYS)]


def nice_max(v):
    for step in (4, 8, 12, 16, 20, 40, 60, 80, 100, 200, 400, 800, 1000):
        if v <= step:
            return step
    return ((v // 1000) + 1) * 1000


def render(days):
    counts = [c for _, c in days]
    top = nice_max(max(counts) if counts else 0)
    pw, ph = W - LEFT - RIGHT, H - TOP - BOTTOM
    xs = [LEFT + pw * i / (len(days) - 1) for i in range(len(days))]
    ys = [TOP + ph * (1 - c / top) for c in counts]
    base = TOP + ph
    total = sum(counts)
    first = dt.date.fromisoformat(days[0][0])
    last = dt.date.fromisoformat(days[-1][0])

    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img">',
           f'<title>{total} GitHub contributions from {first:%d %b} to {last:%d %b %Y}</title>',
           '<defs><linearGradient id="a" x1="0" y1="0" x2="0" y2="1">'
           f'<stop offset="0" stop-color="{LINE}" stop-opacity=".42"/>'
           f'<stop offset="1" stop-color="{LINE}" stop-opacity="0"/></linearGradient></defs>',
           f'<rect width="{W}" height="{H}" rx="18" fill="{BG}"/>',
           f'<path d="M0 18Q0 0 18 0H{W-18}Q{W} 0 {W} 18V42H0Z" fill="{BAR}"/>',
           f'<circle cx="24" cy="21" r="5" fill="{POINT}"/><circle cx="42" cy="21" r="5" fill="{LINE}"/>'
           f'<circle cx="60" cy="21" r="5" fill="#9ED6B4"/>',
           f'<text x="{W/2}" y="26" font-family="{FONT}" font-size="13" fill="{LABEL}" text-anchor="middle">'
           f'contributions, last {DAYS} days</text>',
           f'<text x="{LEFT}" y="64" font-family="{FONT}" font-size="15" fill="{TEXT}">'
           f'<tspan fill="{LINE}" font-weight="700">{total}</tspan> contributions</text>',
           f'<text x="{W-RIGHT}" y="64" font-family="{FONT}" font-size="13" fill="{LABEL}" text-anchor="end">'
           f'{first:%d %b} to {last:%d %b %Y}</text>']

    for i in range(5):
        v = top * i / 4
        y = TOP + ph * (1 - i / 4)
        out.append(f'<line x1="{LEFT}" y1="{y:.1f}" x2="{W-RIGHT}" y2="{y:.1f}" stroke="{GRID}" '
                   f'stroke-width="1" stroke-dasharray="{"" if i == 0 else "3 5"}"/>')
        out.append(f'<text x="{LEFT-12}" y="{y+4:.1f}" font-family="{FONT}" font-size="12" fill="{LABEL}" '
                   f'text-anchor="end">{v:g}</text>')

    for i, (d, _) in enumerate(days):
        if i % 5 == 0 or i == len(days) - 1:
            date = dt.date.fromisoformat(d)
            out.append(f'<text x="{xs[i]:.1f}" y="{base+24}" font-family="{FONT}" font-size="12" '
                       f'fill="{LABEL}" text-anchor="middle">{date.day} {date:%b}</text>')

    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in zip(xs, ys))
    out.append(f'<polygon points="{xs[0]:.1f},{base} {pts} {xs[-1]:.1f},{base}" fill="url(#a)"/>')
    out.append(f'<polyline points="{pts}" fill="none" stroke="{LINE}" stroke-width="2.5" '
               'stroke-linejoin="round" stroke-linecap="round"/>')
    for (d, c), x, y in zip(days, xs, ys):
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.5" fill="{POINT}"><title>{d}: {c}</title></circle>')
    out.append("</svg>")
    return "\n".join(out) + "\n"


def main():
    login, path = sys.argv[1], sys.argv[2]
    if "--sample" in sys.argv:
        days = sample()
    else:
        token = os.environ.get("GITHUB_TOKEN")
        if not token:
            raise SystemExit("GITHUB_TOKEN is not set")
        days = fetch(login, token)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(render(days))
    print(f"wrote {path}: {sum(c for _, c in days)} contributions over {len(days)} days")


if __name__ == "__main__":
    main()
