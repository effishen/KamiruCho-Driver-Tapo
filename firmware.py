"""Interpret published camera release tables. All network and file I/O belongs to Core."""
from datetime import date
from html.parser import HTMLParser
import re


def release_model(model):
    # Restrict the catalogue to model families with known release page layouts.
    # A firmware comparison does not imply access to streams or local settings.
    match = re.fullmatch(r"(?:TAPO\s+)?(C210|C225|C260|TC70)(?:\s*\([A-Z]{2}\))?",
                         model.strip().upper())
    return match[1] if match else None


class Tables(HTMLParser):
    """Read only structured release rows. Never pass page markup to the GUI."""
    def __init__(self):
        super().__init__()
        self.rows = []
        self.section = 0
        self.seen = False
        self.table = False
        self.field = ""

    def handle_starttag(self, tag, attrs):
        attr = dict(attrs)
        classes = attr.get("class", "").split() if attr.get("class") else []
        if tag == "div" and attr.get("id") == "tabpanel-Firmware-Release-Notes":
            if self.seen:
                raise ValueError("duplicate section")
            self.seen = True
            self.section = 1
        elif not self.section:
            return
        elif tag == "div":
            self.section += 1
        elif tag == "table":
            if self.table or "download-resource-table" not in classes or len(self.rows) >= 128:
                raise ValueError("table")
            self.table = True
            self.row = {"title": [], "date": [], "links": []}
        elif self.table:
            if tag == "th" and "download-resource-name" in classes:
                self.field = "title"
            elif tag == "tr" and "detail-info" in classes:
                self.field = "date"
            elif tag == "a" and attr.get("href"):
                self.row["links"].append(attr["href"])

    def handle_data(self, data):
        if self.table and self.field:
            self.row[self.field].append(data)

    def handle_endtag(self, tag):
        if not self.section:
            return
        if tag == "div":
            self.section -= 1
        elif tag == "table" and self.table:
            self.rows.append(self.row)
            self.table = False
        if tag in ("th", "tr", "table"):
            self.field = ""


VERSION = r"(\d{1,3}\.\d{1,3}\.\d{1,5})\s+Build\s+(\d{6})"
TITLE = re.compile(r"(?:Tapo\s+)?([A-Z0-9]{3,8})\(([A-Z]{2})\)_V([1-9]\d?(?:\.\d{1,2})?)_"
                   + VERSION, re.ASCII)
RUNNING = re.compile(VERSION + r"(?:\s+Rel\.?\s*\d+[a-z]?(?:\(\d+\))?)?(?:\s*\([A-Z]{2}\))?",
                     re.ASCII | re.IGNORECASE)


def number(version, build):
    # Reject invented dates and off-by-one string comparisons such as 1.9 vs 1.10.
    date(2000 + int(build[:2]), int(build[2:4]), int(build[4:]))
    return tuple(map(int, version.split("."))), int(build)


def release_file(row, model, region, revision, version, build):
    # A release note, app link, beta or a URL derived from a filename is not
    # a distribution. Require an explicit first-party link for the exact row.
    target = (rf"https://static\.tp-link\.com/upload/firmware/(?:[0-9]{{4,8}}/){{1,4}}"
              rf"(?:Tapo_)?{model}\({region}\)_V{re.escape(revision)}_"
              rf"{re.escape(version)}_Build_{build}(?:_Rel\.\d{{1,8}}[a-z]?)?\.zip")
    links = {s for s in row["links"] if re.fullmatch(target, s, re.ASCII)}
    return next(iter(links)) if len(links) == 1 else None


def listing(model, revision, region, page):
    parser = Tables()
    parser.feed(page)
    parser.close()
    if parser.table or parser.section or not parser.rows:
        raise ValueError("incomplete")
    rows = {}
    for row in parser.rows:
        name = TITLE.fullmatch(" ".join(" ".join(row["title"]).split()))
        published = re.fullmatch(r"Published Date:\s*(\d{4}-\d{2}-\d{2})",
                                 " ".join(row["date"]).strip(), re.ASCII)
        if not name or not published or name[1] != model or name[3] != revision:
            raise ValueError("wrong product")
        variant, version, build = name[2], name[4], name[5]
        key = number(version, build)
        if key in rows.setdefault(variant, {}):
            raise ValueError("ambiguous")
        rows[variant][key] = (version, build, date.fromisoformat(published[1]).isoformat(), row)
    if region and region not in rows:
        return "region", {}
    if not region and len(rows) != 1:
        raise ValueError("regions")
    variant = region or next(iter(rows))
    return variant, rows[variant]


def compare(model, firmware, revision, region, page):
    model = release_model(model)
    if not model or not re.fullmatch(r"[1-9][0-9]?(?:\.[0-9]{1,2})?", revision):
        raise ValueError("product")
    try:
        variant, rows = listing(model, revision, region, page)
        if not rows:
            return dict(result="region")
        top = max(rows)
        version, build, published, row = rows[top]
        if any(key[1] > top[1] or values[2] > published for key, values in rows.items()):
            return dict(result="ambiguous")
        result = dict(result="unverified", variant=variant, latest=f"{version} Build {build}",
                      published=published)
        installed = RUNNING.fullmatch(firmware.strip())
        if not installed:
            return result
        current = number(installed[1], installed[2])
        if current == top:
            result["result"] = "match"
        elif current > top and current[1] >= top[1]:
            result["result"] = "ahead"
        elif current < top and current[1] <= top[1] and (region or current in rows):
            result["result"] = "newer"
            # A matching build alone cannot establish the unit's sales region.
            if region == variant:
                result["archive"] = release_file(row, model, region, revision, version, build)
        return result
    except (ValueError, TypeError, OverflowError, AssertionError):
        return dict(result="ambiguous")
