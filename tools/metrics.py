#!/usr/bin/env python3
"""Usage metrics for this repository: collect, chart, and report.

Run daily by .github/workflows/metrics.yml, which keeps the data on the
`metrics` branch. Standard library only.

  python3 tools/metrics.py collect --repo OWNER/NAME --data DIR
  python3 tools/metrics.py render  --data DIR            # writes DIR/usage.svg
  python3 tools/metrics.py report  --data DIR            # Markdown to stdout

Counts come from the GitHub REST API, so nothing is collected from the people
who use the skill. Release downloads, stars, forks, and watchers are public.
Traffic (views, unique visitors, clones, unique cloners, referrers) needs a
token with read access to the repository's Administration permission, given
in TRAFFIC_TOKEN; GitHub keeps traffic for only 14 days, so the daily run
stores it. Without that token the traffic panels say so and the rest works.
"""
import argparse
import csv
import datetime as dt
import json
import os
import sys
import urllib.error
import urllib.request
from xml.sax.saxutils import escape

API = "https://api.github.com"
FIELDS = ["date", "stars", "forks", "watchers", "downloads",
          "views", "visitors", "clones", "cloners"]
HISTORY = "history.csv"
LATEST = "latest.json"


# --------------------------------------------------------------------- data

def load_history(data_dir):
    path = os.path.join(data_dir, HISTORY)
    rows = {}
    if os.path.exists(path):
        with open(path, newline="", encoding="utf-8") as f:
            for row in csv.DictReader(f):
                rows[row["date"]] = {k: _int(row.get(k)) for k in FIELDS[1:]}
    return rows


def save_history(data_dir, rows):
    os.makedirs(data_dir, exist_ok=True)
    with open(os.path.join(data_dir, HISTORY), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(FIELDS)
        for day in sorted(rows):
            w.writerow([day] + ["" if rows[day].get(k) is None else rows[day][k]
                                for k in FIELDS[1:]])


def _int(value):
    return None if value in (None, "") else int(value)


def merge(rows, today, snapshot, views=None, clones=None):
    """Merge one day's snapshot and the 14-day traffic lists into `rows`.

    Snapshot counts (stars, forks, watchers, downloads) are set for `today`.
    Traffic days overwrite stored days: GitHub's latest figures are final.
    """
    rows.setdefault(today, {k: None for k in FIELDS[1:]})
    rows[today].update({k: v for k, v in snapshot.items() if k in FIELDS})
    for items, total_key, unique_key in ((views, "views", "visitors"),
                                         (clones, "clones", "cloners")):
        for item in items or []:
            day = item["timestamp"][:10]
            rows.setdefault(day, {k: None for k in FIELDS[1:]})
            rows[day][total_key] = item["count"]
            rows[day][unique_key] = item["uniques"]
    return rows


# ------------------------------------------------------------------ collect

def api_get(path, token, accept="application/vnd.github+json"):
    req = urllib.request.Request(API + path, headers={
        "Accept": accept,
        "User-Agent": "research-paper-writing-skill-metrics",
        "X-GitHub-Api-Version": "2022-11-28",
    })
    if token:
        req.add_header("Authorization", "Bearer " + token)
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.load(resp)


def collect(repo, data_dir, today=None):
    token = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
    traffic_token = os.environ.get("TRAFFIC_TOKEN") or token
    today = today or dt.datetime.now(dt.timezone.utc).date().isoformat()

    info = api_get("/repos/%s" % repo, token)
    assets = []
    page = 1
    while True:
        releases = api_get("/repos/%s/releases?per_page=100&page=%d" % (repo, page), token)
        for rel in releases:
            for a in rel.get("assets", []):
                assets.append({"release": rel["tag_name"], "name": a["name"],
                               "downloads": a["download_count"]})
        if len(releases) < 100:
            break
        page += 1
    snapshot = {
        "stars": info["stargazers_count"],
        "forks": info["forks_count"],
        "watchers": info.get("subscribers_count", 0),
        "downloads": sum(a["downloads"] for a in assets),
    }

    latest = {"repo": repo, "updated": today, "assets": assets,
              "traffic": False, "referrers": [], "paths": []}
    views = clones = None
    try:
        views = api_get("/repos/%s/traffic/views" % repo, traffic_token)["views"]
        clones = api_get("/repos/%s/traffic/clones" % repo, traffic_token)["clones"]
        latest["referrers"] = api_get("/repos/%s/traffic/popular/referrers" % repo, traffic_token)
        latest["paths"] = [{"path": p["path"], "count": p["count"], "uniques": p["uniques"]}
                           for p in api_get("/repos/%s/traffic/popular/paths" % repo, traffic_token)]
        latest["traffic"] = True
    except urllib.error.HTTPError as err:
        if err.code not in (401, 403, 404):
            raise
        print("traffic: not readable with this token (HTTP %d); add a TRAFFIC_TOKEN "
              "secret to collect views and clones" % err.code, file=sys.stderr)

    rows = merge(load_history(data_dir), today, snapshot, views, clones)
    save_history(data_dir, rows)
    with open(os.path.join(data_dir, LATEST), "w", encoding="utf-8") as f:
        json.dump(latest, f, indent=2)
        f.write("\n")
    print("%s: %d downloads, %d stars, %d forks; traffic %s"
          % (today, snapshot["downloads"], snapshot["stars"], snapshot["forks"],
             "stored" if latest["traffic"] else "skipped"))


# ------------------------------------------------------------------- render

CSS = """
.card{fill:#ffffff;stroke:#e1e4e8}
.t1{fill:#191919}.t2{fill:#666666}.grid{stroke:#ececec}
.line{stroke:#257de0}.area{fill:#257de0;fill-opacity:.10}.dot{fill:#257de0;stroke:#ffffff}
@media (prefers-color-scheme: dark){
.card{fill:#0d1117;stroke:#30363d}
.t1{fill:#efefef}.t2{fill:#9c9c9c}.grid{stroke:#262c33}
.line{stroke:#338ced}.area{fill:#338ced;fill-opacity:.16}.dot{fill:#338ced;stroke:#0d1117}}
text{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Helvetica,Arial,sans-serif}
"""

PANELS = [
    ("downloads", "Downloads", "release ZIP and .skill, all time", "total"),
    ("stars", "GitHub stars", "all time", "total"),
    ("visitors", "Unique visitors", "per day; headline is the last 14 days", "sum14"),
    ("cloners", "Unique cloners", "per day; headline is the last 14 days", "sum14"),
]


def _fmt(n):
    return "{:,}".format(n)


def _short_date(day):
    d = dt.date.fromisoformat(day)
    return "%s %d" % (d.strftime("%b"), d.day)


def series(rows, key):
    return [(day, rows[day][key]) for day in sorted(rows) if rows[day].get(key) is not None]


def headline(points, mode):
    if not points:
        return None
    if mode == "total":
        return points[-1][1]
    last = dt.date.fromisoformat(points[-1][0])
    start = (last - dt.timedelta(days=13)).isoformat()
    return sum(v for d, v in points if d >= start)


def panel(x0, y0, w, h, key, title, note, mode, points, traffic_ok):
    out = ['<g transform="translate(%d,%d)">' % (x0, y0),
           '<rect class="card" x="0.5" y="0.5" width="%d" height="%d" rx="10" stroke-width="1"/>'
           % (w - 1, h - 1),
           '<text class="t2" x="20" y="30" font-size="13" font-weight="600">%s</text>' % escape(title)]
    value = headline(points, mode)
    if value is None:
        msg = ("Collecting from the first daily run" if traffic_ok or key in ("downloads", "stars")
               else "Needs the TRAFFIC_TOKEN secret")
        out.append('<text class="t1" x="20" y="66" font-size="28" font-weight="600">-</text>')
        out.append('<text class="t2" x="20" y="%d" font-size="12">%s</text>' % (h - 20, escape(msg)))
        out.append("</g>")
        return out
    out.append('<text class="t1" x="20" y="66" font-size="28" font-weight="600">%s</text>'
               % _fmt(value))
    out.append('<text class="t2" x="20" y="86" font-size="11">%s</text>' % escape(note))

    # plot area
    px0, px1, py0, py1 = 20, w - 52, 104, h - 30
    vmax = max(v for _, v in points) or 1
    days = [dt.date.fromisoformat(d) for d, _ in points]
    span = max((days[-1] - days[0]).days, 1)

    def xy(day, v):
        x = px0 + (px1 - px0) * ((day - days[0]).days / span if len(days) > 1 else 1.0)
        y = py1 - (py1 - py0) * (v / vmax)
        return x, y

    for frac, label in ((0.0, "0"), (1.0, _fmt(vmax))):
        gy = py1 - (py1 - py0) * frac
        out.append('<line class="grid" x1="%d" x2="%d" y1="%.1f" y2="%.1f" stroke-width="1"/>'
                   % (px0, px1, gy, gy))
        out.append('<text class="t2" x="%d" y="%.1f" font-size="10" text-anchor="end">%s</text>'
                   % (w - 20, gy + 3.5, label))
    pts = [xy(day, v) for day, (_, v) in zip(days, points)]
    if len(pts) > 1:
        path = " ".join("%s%.1f,%.1f" % ("M" if i == 0 else "L", x, y) for i, (x, y) in enumerate(pts))
        out.append('<path class="area" d="%s L%.1f,%.1f L%.1f,%.1f Z"/>'
                   % (path, pts[-1][0], py1, pts[0][0], py1))
        out.append('<path class="line" d="%s" fill="none" stroke-width="2" '
                   'stroke-linejoin="round" stroke-linecap="round"/>' % path)
    lx, ly = pts[-1]
    out.append('<circle class="dot" cx="%.1f" cy="%.1f" r="4" stroke-width="2"/>' % (lx, ly))
    out.append('<text class="t2" x="%d" y="%d" font-size="10">%s</text>'
               % (px0, h - 12, _short_date(points[0][0])))
    if len(points) > 1:
        out.append('<text class="t2" x="%d" y="%d" font-size="10" text-anchor="end">%s</text>'
                   % (px1, h - 12, _short_date(points[-1][0])))
    out.append("</g>")
    return out


def render(data_dir, out=None):
    rows = load_history(data_dir)
    latest = {}
    if os.path.exists(os.path.join(data_dir, LATEST)):
        latest = json.load(open(os.path.join(data_dir, LATEST), encoding="utf-8"))
    traffic_ok = latest.get("traffic", False)
    W, PW, PH, GAP, TOP = 880, 425, 210, 30, 56
    H = TOP + 2 * PH + GAP + 34
    updated = latest.get("updated") or (max(rows) if rows else "")
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d" '
           'role="img" aria-labelledby="title desc">' % (W, H, W, H),
           "<title id=\"title\">Usage of research-paper-writing-skill</title>"]
    desc = []
    for key, title, _, mode in PANELS:
        v = headline(series(rows, key), mode)
        desc.append("%s: %s" % (title, "no data yet" if v is None else _fmt(v)))
    svg.append('<desc id="desc">%s. Updated %s.</desc>' % (escape("; ".join(desc)), escape(updated)))
    svg.append("<style>%s</style>" % CSS)
    svg.append('<text class="t1" x="0" y="24" font-size="18" font-weight="600">'
               "Usage of research-paper-writing-skill</text>")
    svg.append('<text class="t2" x="0" y="44" font-size="12">Updated daily from GitHub. '
               "Last update: %s (UTC).</text>" % escape(updated or "not yet"))
    for i, (key, title, note, mode) in enumerate(PANELS):
        x = (i % 2) * (PW + GAP)
        y = TOP + (i // 2) * (PH + GAP)
        svg.extend(panel(x, y, PW, PH, key, title, note, mode, series(rows, key), traffic_ok))
    svg.append("</svg>")
    out = out or os.path.join(data_dir, "usage.svg")
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(svg) + "\n")
    return out


# ------------------------------------------------------------------- report

def _value_on_or_before(points, day):
    best = None
    for d, v in points:
        if d <= day:
            best = v
    return best


def report(data_dir, mention=None):
    rows = load_history(data_dir)
    latest = {}
    if os.path.exists(os.path.join(data_dir, LATEST)):
        latest = json.load(open(os.path.join(data_dir, LATEST), encoding="utf-8"))
    if not rows:
        return "No usage data yet."
    end = max(rows)
    week_ago = (dt.date.fromisoformat(end) - dt.timedelta(days=7)).isoformat()
    lines = []
    if mention:
        lines.append("@%s here is this week's usage report.\n" % mention.lstrip("@"))
    lines.append("**Week ending %s (UTC)**\n" % end)
    lines.append("| Measure | Now | Change in 7 days |")
    lines.append("|---|---:|---:|")
    for key, label in (("downloads", "Downloads (all time)"), ("stars", "Stars"),
                       ("forks", "Forks"), ("watchers", "Watchers")):
        pts = series(rows, key)
        if not pts:
            continue
        now, before = pts[-1][1], _value_on_or_before(pts, week_ago)
        change = "" if before is None else "%+d" % (now - before)
        lines.append("| %s | %s | %s |" % (label, _fmt(now), change))
    for key, label in (("views", "Views"), ("visitors", "Unique visitors, summed by day"),
                       ("clones", "Clones"), ("cloners", "Unique cloners, summed by day")):
        pts = [(d, v) for d, v in series(rows, key) if d > week_ago]
        if pts:
            lines.append("| %s | %s | last 7 days |" % (label, _fmt(sum(v for _, v in pts))))
    if latest.get("traffic") and latest.get("referrers"):
        lines.append("\n**Top referrers (last 14 days)**\n")
        for r in latest["referrers"][:5]:
            lines.append("- %s: %s views, %s unique" % (r["referrer"], _fmt(r["count"]),
                                                       _fmt(r["uniques"])))
    if not latest.get("traffic"):
        lines.append("\nViews and clones are not collected yet: add the `TRAFFIC_TOKEN` "
                     "secret (see `tools/metrics.py`).")
    lines.append("\nChart: https://github.com/%s/blob/metrics/usage.svg"
                 % latest.get("repo", "UW-CPAMI/research-paper-writing-skill"))
    return "\n".join(lines)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("collect")
    c.add_argument("--repo", required=True)
    c.add_argument("--data", required=True)
    r = sub.add_parser("render")
    r.add_argument("--data", required=True)
    r.add_argument("--out")
    p = sub.add_parser("report")
    p.add_argument("--data", required=True)
    p.add_argument("--mention")
    args = ap.parse_args(argv)
    if args.cmd == "collect":
        collect(args.repo, args.data)
    elif args.cmd == "render":
        print(render(args.data, args.out))
    else:
        print(report(args.data, args.mention))


if __name__ == "__main__":
    main()
