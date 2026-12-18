#!/usr/bin/env python3
"""Write a formatted TTC LinkedIn calendar (.xlsx) from a JSON list of posts.

Usage:
    python3 make_calendar.py posts.json ttc-linkedin-calendar-jan-2027.xlsx

JSON shape (see references/calendar-columns.md):
    {"month": "January 2027", "posts": [ {"date": "2027-01-05", "pillar": "...", "format": "Carousel",
      "hook": "...", "copy": "...", "cta": "...", "asset": "...", "status": "Draft", "owner": "..."}, ... ]}
A bare list of posts also works. "week" and "day" are filled in from the date when missing.

The script also checks the calendar rules (12 posts, 3 a week, max 1 sales post a week,
1 video a week), prints any breaks, and writes them to a "Rule check" sheet.
Needs: openpyxl.
"""
import argparse
import datetime as dt
import json
import sys
from collections import defaultdict

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

COLUMNS = [  # (header, key, width)
    ("Week", "week", 7), ("Date", "date", 12), ("Day", "day", 6), ("Pillar", "pillar", 24),
    ("Format", "format", 10), ("Hook", "hook", 42), ("Post copy", "copy", 70), ("CTA", "cta", 26),
    ("Asset", "asset", 30), ("Status", "status", 12), ("Owner", "owner", 14),
]
STATUSES = ["Draft", "Approved", "In design", "Scheduled", "Published", "Dropped"]
SALES_PILLARS = {"offers"}
NAVY, PALE, LINE = "1F2A44", "F4F6FA", "D0D4DC"


def load(path):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    if isinstance(data, list):
        return "", data
    return data.get("month", ""), data.get("posts", [])


def normalise(posts):
    out = []
    for i, p in enumerate(posts, 1):
        try:
            d = dt.date.fromisoformat(str(p["date"])[:10])
        except (KeyError, ValueError):
            sys.exit(f"Post {i}: 'date' must be YYYY-MM-DD, got {p.get('date')!r}")
        q = dict(p)
        q["_date"] = d
        q.setdefault("day", d.strftime("%a"))
        q.setdefault("status", "Draft")
        out.append(q)
    out.sort(key=lambda q: q["_date"])
    weeks = sorted({q["_date"].isocalendar()[:2] for q in out})
    for q in out:
        q.setdefault("week", weeks.index(q["_date"].isocalendar()[:2]) + 1)
    return out


def is_sales(p):
    return bool(p.get("sales")) or str(p.get("pillar", "")).strip().lower() in SALES_PILLARS


def check(posts):
    issues = []
    if len(posts) != 12:
        issues.append(f"Expected 12 posts, found {len(posts)}.")
    by_week = defaultdict(list)
    for p in posts:
        by_week[p["week"]].append(p)
    for w, ps in sorted(by_week.items()):
        if len(ps) != 3:
            issues.append(f"Week {w}: {len(ps)} posts (rule: 3 a week).")
        sales = sum(is_sales(p) for p in ps)
        if sales > 1:
            issues.append(f"Week {w}: {sales} sales posts (rule: max 1 a week).")
        videos = sum(str(p.get("format", "")).lower() == "video" for p in ps)
        if videos != 1:
            issues.append(f"Week {w}: {videos} videos (rule: 1 a week).")
    for p in posts:
        for key in ("pillar", "format", "hook", "copy"):
            if not str(p.get(key, "")).strip():
                issues.append(f"{p['_date']}: missing '{key}'.")
        if "—" in str(p.get("copy", "")) + str(p.get("hook", "")):
            issues.append(f"{p['_date']}: contains an em dash (house rule: none).")
    return issues


def write(month, posts, issues, out):
    wb = Workbook()
    ws = wb.active
    ws.title = "Calendar"
    thin = Side(style="thin", color=LINE)
    title = f"TTC LinkedIn calendar{(' · ' + month) if month else ''}"
    ws["A1"] = title
    ws["A1"].font = Font(bold=True, size=14, color=NAVY)
    ws["A2"] = "Draft for approval. Claims must come from approved-claims.md."
    ws["A2"].font = Font(italic=True, color="666666")
    hr = 4
    for c, (h, _, w) in enumerate(COLUMNS, 1):
        cell = ws.cell(hr, c, h)
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = PatternFill("solid", fgColor=NAVY)
        cell.alignment = Alignment(horizontal="center", vertical="center")
        ws.column_dimensions[get_column_letter(c)].width = w
    for r, p in enumerate(posts, hr + 1):
        shade = PatternFill("solid", fgColor=PALE) if p["week"] % 2 == 0 else None
        for c, (_, key, _) in enumerate(COLUMNS, 1):
            val = p["_date"] if key == "date" else p.get(key, "")
            cell = ws.cell(r, c, val)
            cell.alignment = Alignment(vertical="top", wrap_text=key in ("hook", "copy", "cta", "asset", "pillar"))
            cell.border = Border(bottom=thin)
            if shade:
                cell.fill = shade
            if key == "date":
                cell.number_format = "DD-MMM-YYYY"
            if key == "pillar" and is_sales(p):
                cell.font = Font(bold=True, color="C0392B")
    last = hr + max(len(posts), 1)
    dv = DataValidation(type="list", formula1='"' + ",".join(STATUSES) + '"', allow_blank=True)
    ws.add_data_validation(dv)
    dv.add(f"J{hr + 1}:J{last + 20}")
    ws.freeze_panes = ws.cell(hr + 1, 1)
    ws.auto_filter.ref = f"A{hr}:{get_column_letter(len(COLUMNS))}{last}"

    rc = wb.create_sheet("Rule check")
    rc["A1"] = "Rule check"
    rc["A1"].font = Font(bold=True, size=13, color=NAVY)
    rc["A3"] = "All rules pass." if not issues else f"{len(issues)} issue(s) to fix before approval:"
    for i, msg in enumerate(issues, 4):
        rc.cell(i, 1, f"- {msg}")
    rc.column_dimensions["A"].width = 90
    wb.save(out)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("posts_json")
    ap.add_argument("out_xlsx")
    a = ap.parse_args()
    month, raw = load(a.posts_json)
    posts = normalise(raw)
    issues = check(posts)
    write(month, posts, issues, a.out_xlsx)
    print(f"Wrote {a.out_xlsx}: {len(posts)} posts.")
    if issues:
        print("Rule check:")
        for m in issues:
            print(f"  - {m}")
    else:
        print("Rule check: all rules pass.")


if __name__ == "__main__":
    main()
