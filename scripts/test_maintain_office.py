import datetime as dt
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import Mock

import maintain_office as m


TODAY = dt.date(2026, 12, 24)
README = """# Curated list
> ⭐ Star counts are approximate, last verified on December 1, 2026.

- [One](https://github.com/A/One) - replacement [Other](https://github.com/a/Other) `⭐ 1.0k`
  - [Duplicate](https://github.com/a/one) - preserves nesting `⭐ 1.0k`
- [No stars](https://github.com/A/Other) - kept as is
- [Docs](https://www.iso.org/example) - document
"""


def repo(name, stars=100, **fields):
    return dict(full_name=name, stargazers_count=stars, pushed_at="2026-12-20T00:00:00Z",
                license={"spdx_id": "MIT"}, **fields)


class MaintenanceTest(unittest.TestCase):
    def test_refresh_preserves_all_other_text(self):
        data = {"a/one": repo("A/One", 1200)}
        updated, changed, all_verified = m.refresh(README, data, TODAY)
        self.assertEqual(changed, 2)
        self.assertTrue(all_verified)
        self.assertEqual(updated, README.replace("1.0k", "1.2k").replace("December 1", "December 24"))
        self.assertEqual(m.refresh(updated, data, TODAY), (updated, 0, True))

    def test_partial_does_not_change_verify_date(self):
        source = README + "- [Missing](https://github.com/a/missing) - text `⭐ 12`\n"
        updated, changed, complete = m.refresh(source, {"a/one": repo("A/One", 1200)}, TODAY)
        self.assertEqual(changed, 2)
        self.assertFalse(complete)
        self.assertIn("December 1", updated)
        self.assertIn("`⭐ 12`", updated)

    def test_discovery_filters_existing_ignored_fork_and_unknown_license(self):
        unknown = repo("a/unknown")
        unknown["license"] = None
        items = [repo("a/one"), repo("a/ignore"), repo("a/fork", fork=True),
                 repo("a/archive", archived=True), repo("a/awesome-docx"), unknown, repo("new/good", 150)]
        candidates, warnings = m.discover(lambda path: {"items": items}, {"a/one"}, {"a/ignore"}, TODAY)
        self.assertEqual([item["full_name"] for item in candidates], ["new/good"])
        self.assertEqual(warnings, [])

    def test_full_run_deduplicates_and_reports_without_auto_adding(self):
        with TemporaryDirectory() as tmp:
            readme, report, ignore = (Path(tmp) / name for name in ("README.md", "review.md", "ignore.txt"))
            readme.write_text(README)
            ignore.write_text("new/ignore\n")
            def fetch(path, token):
                if path == "/repos/a/one":
                    return repo("a/renamed", 1300, archived=True)
                if path == "/repos/A/Other":
                    raise m.APIError(404)
                if path.startswith("/search/repositories?"):
                    return {"items": [repo("a/renamed"), repo("new/good"), repo("new/ignore")]}
                raise AssertionError(path)
            mocked_fetch = Mock(side_effect=fetch)
            m.run(readme, report, ignore, "fake", TODAY, mocked_fetch, lambda _: 404)
            self.assertEqual(sum(c.args[0].startswith("/repos/") for c in mocked_fetch.call_args_list), 2)
            self.assertEqual(readme.read_text(), README.replace("1.0k", "1.3k").replace("December 1", "December 24"))
            body = report.read_text()
            for expected in ("a/renamed", "A/Other", "https://www.iso.org/example", "new/good"):
                self.assertIn(expected, body)
            self.assertNotIn("new/ignore", body)
            self.assertNotIn("new/good", readme.read_text())

    def test_rate_limit_aborts_without_changes(self):
        with TemporaryDirectory() as tmp:
            readme, report, ignore = (Path(tmp) / name for name in ("README.md", "review.md", "ignore.txt"))
            readme.write_text(README)
            with self.assertRaises(RuntimeError):
                m.run(readme, report, ignore, "fake", TODAY, Mock(side_effect=m.APIError(403)))
            self.assertEqual(readme.read_text(), README)
            self.assertFalse(report.exists())


if __name__ == "__main__":
    unittest.main()
