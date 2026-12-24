#!/usr/bin/env python3
"""Refresh curated GitHub stars and generate a human-review report (stdlib only)."""

import argparse
import datetime as dt
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

API = "https://api.github.com"
REPO_NAME = re.compile(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+\Z")
REPO_URL = re.compile(r"https://github\.com/([A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+)(?=[/)\s#?]|$)", re.I)
ENTRY = re.compile(r"^(\s*- \[[^\n]+?\]\(https://github\.com/([A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+)/?\) - .*)$", re.I)
STAR = re.compile(r"`⭐ [\d.]+[km]?`$")
STAMP = re.compile(r"^> ⭐ Star counts are approximate, last verified on .+\.$", re.M)
LINK = re.compile(r"\]\((https://[^\s)]+)\)")
EXTERNAL_HOSTS = {
    "awesome.re", "www.libreoffice.org", "foss.heptapod.net",
    "ecma-international.org", "www.iso.org", "learn.microsoft.com",
    "www.microsoft.com", "creativecommons.org", "gerrit.collaboraoffice.com",
}
QUERIES = ("docx", "xlsx", "pptx", "ooxml", "ole2", '"office suite"', '"office document"', '"office mcp"')
# Conservative filter, not proof that Office I/O itself is open source.
LICENSES = {
    "MIT", "Apache-2.0", "BSD-2-Clause", "BSD-3-Clause", "ISC", "MPL-2.0",
    "GPL-2.0", "GPL-2.0-only", "GPL-2.0-or-later", "GPL-3.0", "GPL-3.0-only",
    "GPL-3.0-or-later", "LGPL-2.1", "LGPL-2.1-only", "LGPL-2.1-or-later",
    "LGPL-3.0", "LGPL-3.0-only", "LGPL-3.0-or-later", "AGPL-3.0",
    "AGPL-3.0-only", "AGPL-3.0-or-later", "Unlicense", "CC0-1.0",
    "Zlib", "BSL-1.0", "EUPL-1.2", "0BSD", "Artistic-2.0",
}


class APIError(Exception):
    def __init__(self, status):
        self.status = status
        super().__init__(str(status))


class RestrictedRedirect(urllib.request.HTTPRedirectHandler):
    """Don't send credentials or follow external links to arbitrary hosts."""
    def __init__(self, hosts):
        self.hosts = hosts

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        parsed = urllib.parse.urlsplit(newurl)
        if parsed.scheme != "https" or parsed.netloc.lower() not in self.hosts:
            raise urllib.error.HTTPError(req.full_url, code, "redirect to another host", headers, fp)
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def github(path, token):
    opener = urllib.request.build_opener(RestrictedRedirect({"api.github.com"}))
    headers = {"Accept": "application/vnd.github+json", "X-GitHub-Api-Version": "2022-11-28",
               "User-Agent": "awesome-office-maintenance"}
    if token:
        headers["Authorization"] = "Bearer " + token
    for attempt in range(3):
        try:
            with opener.open(urllib.request.Request(API + path, headers=headers), timeout=15) as response:
                return json.load(response)
        except urllib.error.HTTPError as exc:
            status = exc.code
            # Don't mistake auth, throttling, or upstream errors for deleted repos.
            if status not in (429, 500, 502, 503, 504) or attempt == 2:
                raise APIError(status) from None
        except (OSError, ValueError):
            if attempt == 2:
                raise APIError("network/response error") from None
        time.sleep(2 ** attempt)
    raise AssertionError("unreachable")


def external_status(url):
    parsed = urllib.parse.urlsplit(url)
    if parsed.scheme != "https" or parsed.netloc.lower() not in EXTERNAL_HOSTS:
        return "not checked (host outside allowlist)"
    opener = urllib.request.build_opener(RestrictedRedirect(EXTERNAL_HOSTS))
    try:
        with opener.open(urllib.request.Request(url, method="HEAD", headers={
            "User-Agent": "awesome-office-maintenance"}), timeout=8) as response:
            return response.status
    except urllib.error.HTTPError as exc:
        if exc.code not in (403, 405, 501, 404):
            return exc.code
    except OSError:
        return "network error"
    try:
        with opener.open(urllib.request.Request(url, headers={
            "User-Agent": "awesome-office-maintenance", "Range": "bytes=0-0"}), timeout=8) as response:
            return response.status
    except urllib.error.HTTPError as exc:
        return exc.code
    except OSError:
        return "network error"


def stars(number):
    if number >= 1_000_000:
        return f"{number / 1_000_000:.1f}m"
    if number >= 1000:
        return f"{number / 1000:.1f}k"
    return str(number)


def refresh(readme, metadata, today):
    changed = 0
    all_verified = True
    output = []
    for line in readme.splitlines(keepends=True):
        content = line.rstrip("\r\n")
        end = line[len(content):]
        match = ENTRY.fullmatch(content)
        if match and STAR.search(content):
            repo = metadata.get(match[2].lower())
            if repo is not None and isinstance(repo.get("stargazers_count"), int):
                replacement = STAR.sub(f"`⭐ {stars(repo['stargazers_count'])}`", content)
                changed += replacement != content
                content = replacement
            else:
                all_verified = False
        output.append(content + end)
    result = "".join(output)
    if changed and all_verified:
        stamp = f"> ⭐ Star counts are approximate, last verified on {today:%B} {today.day}, {today.year}."
        result = STAMP.sub(stamp, result, count=1)
    return result, changed, all_verified


def repo_link(name):
    return f"[{name}](https://github.com/{name})"


def discover(fetch, known, ignored, today):
    cutoff = today - dt.timedelta(days=90)
    candidates = {}
    warnings = []
    for keyword in QUERIES:
        query = f"{keyword} in:name,description stars:>=30 pushed:>={cutoff} archived:false fork:false"
        params = urllib.parse.urlencode({"q": query, "sort": "updated", "order": "desc", "per_page": 50})
        try:
            response = fetch("/search/repositories?" + params)
        except APIError as exc:
            warnings.append(f"Search for `{keyword}` unavailable ({exc.status}).")
            continue
        if response.get("incomplete_results"):
            warnings.append(f"Search for `{keyword}` returned incomplete results.")
        for item in response.get("items", []):
            name = item.get("full_name", "")
            key = name.lower()
            license_id = (item.get("license") or {}).get("spdx_id")
            if (not REPO_NAME.fullmatch(name) or key in known or key in ignored or
                item.get("private") or item.get("archived") or item.get("fork") or
                re.search(r"(^|[-_.])awesome($|[-_.])", name.split("/", 1)[-1], re.I) or
                license_id not in LICENSES or not isinstance(item.get("stargazers_count"), int)):
                continue
            candidates[key] = item
    # Score by stars after collecting recently updated results; bounded review list.
    return sorted(candidates.values(), key=lambda x: (-x["stargazers_count"], x["full_name"].lower()))[:25], warnings


def run(readme_path, report_path, ignore_path, token, today, fetch=github, check_external=external_status):
    original = readme_path.read_text(encoding="utf-8")
    known = {match[1].lower(): match[1] for match in REPO_URL.finditer(original)}
    if not known:
        raise ValueError("No GitHub repositories found; refusing to write an empty report.")
    metadata = {}
    archive, moved, inactive, missing, uncertain = [], [], [], [], []
    resolved = set(known)
    for key, name in sorted(known.items()):
        try:
            data = fetch("/repos/" + name, token)
        except APIError as exc:
            if exc.status in (401, 403, 429):
                raise RuntimeError(f"GitHub API unavailable ({exc.status}); refusing a partial update.") from None
            target = missing if exc.status in (404, 410) else uncertain
            target.append(f"- {repo_link(name)} — HTTP/API {exc.status}; verify manually.")
            continue
        canonical = data.get("full_name", "")
        if not REPO_NAME.fullmatch(canonical) or not isinstance(data.get("stargazers_count"), int):
            uncertain.append(f"- {repo_link(name)} — invalid API response; verify manually.")
            continue
        metadata[key] = data
        resolved.add(canonical.lower())
        if canonical.lower() != key:
            moved.append(f"- {repo_link(name)} → {repo_link(canonical)}")
        if data.get("archived"):
            archive.append(f"- {repo_link(canonical)}")
        elif re.fullmatch(r"\d{4}-\d{2}-\d{2}", data.get("pushed_at", "")[:10]):
            pushed = data["pushed_at"][:10]
            if pushed < str(today - dt.timedelta(days=365)):
                inactive.append(f"- {repo_link(canonical)} — last push {pushed}")
    updated, changed, complete = refresh(original, metadata, today)
    links = []
    for url in sorted(set(LINK.findall(original))):
        if REPO_URL.fullmatch(url.rstrip("/")):
            continue
        if urllib.parse.urlsplit(url).hostname == "github.com":
            # Repository-level health is already checked through the API.
            continue
        result = check_external(url)
        if not isinstance(result, int) or result >= 400 or 300 <= result < 400:
            # Keep arbitrary remote response text out of the report.
            links.append(f"- <{url}> — {result}; verify manually.")
    ignored = set()
    if ignore_path.exists():
        ignored = {line.strip().lower() for line in ignore_path.read_text().splitlines()
                   if REPO_NAME.fullmatch(line.strip())}
    found, warnings = discover(lambda path: fetch(path, token), resolved, ignored, today)
    report = [
        "# Office project maintenance report",
        "",
        "Generated automatically. Review before merging; no projects or descriptions are added, removed, or rewritten.",
        "",
        f"- GitHub repositories checked: {len(metadata)}/{len(known)}.",
        "- Star counts are refreshed only for existing star badges; incomplete checks retain the previous global verification date."
        if not complete else "- Existing star badges verified; the README date changes only when displayed counts change.",
        "- Archive and inactivity are review signals, not removal instructions; official mirrors may be intentionally inactive.",
        "- External link checks are best-effort; temporary errors and access restrictions are not proof of dead links.",
    ]
    def section(title, rows):
        report.extend(["", "## " + title, "", *(rows or ["None."])])
    section("Archived repositories", archive)
    section("Renamed or transferred repositories", moved)
    section("No push for more than a year", inactive)
    section("Possibly unavailable GitHub repositories", missing)
    section("Other GitHub check failures", uncertain)
    section("External links requiring review", links)
    section("Candidate projects (not yet vetted)", [
        "Check each project's actual DOC/DOCX, XLS/XLSX, PPT/PPTX or OLE2 read/write implementation, license, independent maintenance and category before inclusion. Search matches and a detected license are not sufficient.",
        "",
        *([f"- {repo_link(item['full_name'])} — ⭐ {stars(item['stargazers_count'])}, "
           f"{item['license']['spdx_id']}, last push {item.get('pushed_at', '')[:10]}"
           for item in found] or ["No new candidates found by this bounded search."]),
    ])
    section("Discovery limitations", warnings or ["Search completed (up to 50 recently updated results per keyword; top 25 eligible candidates shown)."])
    readme_path.write_text(updated, encoding="utf-8")
    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text("\n".join(report) + "\n", encoding="utf-8")
    print(f"Checked {len(metadata)}/{len(known)} GitHub repositories; {changed} badges changed; {len(found)} unvetted candidates.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--readme", type=Path, default=Path("README.md"))
    parser.add_argument("--report", type=Path, default=Path("maintenance/review.md"))
    parser.add_argument("--ignore", type=Path, default=Path("maintenance/ignore.txt"))
    args = parser.parse_args()
    token = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
    if not token:
        parser.error("GH_TOKEN or GITHUB_TOKEN required (GitHub API rate limits).")
    try:
        run(args.readme, args.report, args.ignore, token, dt.datetime.now(dt.timezone.utc).date())
    except (RuntimeError, ValueError) as exc:
        print(f"Maintenance failed: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
