"""Checks for tools/metrics.py: merging, the chart, and the weekly report."""
import os
import sys
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import metrics  # noqa: E402


def traffic(day, count, uniques):
    return {"timestamp": day + "T00:00:00Z", "count": count, "uniques": uniques}


def test_merge_keeps_snapshots_and_overwrites_traffic(tmp_path):
    rows = metrics.merge({}, "2026-12-01", {"stars": 1, "forks": 0, "watchers": 0, "downloads": 5},
                         [traffic("2026-11-30", 3, 2)], [])
    metrics.save_history(str(tmp_path), rows)
    rows = metrics.load_history(str(tmp_path))
    rows = metrics.merge(rows, "2026-12-02", {"stars": 2, "forks": 0, "watchers": 0, "downloads": 9},
                         [traffic("2026-11-30", 4, 3), traffic("2026-12-01", 7, 5)], None)
    assert rows["2026-12-01"]["downloads"] == 5          # earlier snapshot kept
    assert rows["2026-12-01"]["views"] == 7               # traffic filled in later
    assert rows["2026-11-30"] == {"stars": None, "forks": None, "watchers": None,
                                  "downloads": None, "views": 4, "visitors": 3,
                                  "clones": None, "cloners": None}
    assert rows["2026-12-02"]["stars"] == 2


def test_chart_is_valid_svg_with_and_without_data(tmp_path):
    empty = metrics.render(str(tmp_path))
    ET.parse(empty)
    assert "Collecting from the first daily run" in open(empty).read()
    rows = {}
    for i, day in enumerate(["2026-12-01", "2026-12-02", "2026-12-03"]):
        rows = metrics.merge(rows, day, {"stars": i, "forks": 0, "watchers": 0, "downloads": 10 * i},
                             [traffic(day, 5, 2)], [traffic(day, 1, 1)])
    metrics.save_history(str(tmp_path), rows)
    svg = open(metrics.render(str(tmp_path))).read()
    ET.fromstring(svg)
    assert "Downloads: 20" in svg and "Unique visitors: 6" in svg
    assert "prefers-color-scheme: dark" in svg


def test_report_shows_weekly_change(tmp_path):
    rows = {}
    rows = metrics.merge(rows, "2026-12-01", {"stars": 1, "forks": 0, "watchers": 0, "downloads": 4})
    rows = metrics.merge(rows, "2026-12-08", {"stars": 3, "forks": 1, "watchers": 0, "downloads": 10},
                         [traffic("2026-12-07", 8, 4)], [])
    metrics.save_history(str(tmp_path), rows)
    text = metrics.report(str(tmp_path), mention="someone")
    assert text.startswith("@someone")
    assert "| Downloads (all time) | 10 | +6 |" in text
    assert "| Stars | 3 | +2 |" in text
    assert "TRAFFIC_TOKEN" in text
