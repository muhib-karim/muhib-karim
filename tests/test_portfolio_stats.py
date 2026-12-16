#!/usr/bin/env python3
"""Unit tests for scripts/generate_portfolio_stats.py and generated scorecard artifacts."""
import contextlib
import io
import json
import os
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import generate_portfolio_stats  # noqa: E402


SAMPLE_RAW = {
    "owner": "muhib-karim",
    "repos": [
        {
            "name": "Rambler-Bangla",
            "private": False,
            "visibility": "public",
            "fork": False,
            "archived": False,
            "stargazers_count": 12,
            "forks_count": 0,
        },
        {
            "name": "Claude-Proxy-Extension",
            "private": False,
            "visibility": "public",
            "fork": False,
            "archived": False,
            "stargazers_count": 0,
            "forks_count": 0,
        },
        {
            "name": "antigravity-workflow-kit",
            "private": False,
            "visibility": "public",
            "fork": False,
            "archived": False,
            "stargazers_count": 0,
            "forks_count": 0,
        },
        {
            "name": "humming-keyboard",
            "private": False,
            "visibility": "public",
            "fork": False,
            "archived": False,
            "stargazers_count": 1,
            "forks_count": 3,
        },
        {
            "name": "sonu",
            "private": False,
            "visibility": "public",
            "fork": False,
            "archived": False,
            "stargazers_count": 2,
            "forks_count": 0,
        },
        {
            "name": "tool<escaped>&demo",
            "private": False,
            "visibility": "public",
            "fork": False,
            "archived": True,
            "stargazers_count": 4,
            "forks_count": 1,
        },
        {
            "name": "synthetic-private-repo",
            "private": True,
            "visibility": "private",
            "fork": False,
            "archived": False,
            "stargazers_count": 999,
            "forks_count": 88,
        },
        {
            "name": "synthetic-fork-repo",
            "private": False,
            "visibility": "public",
            "fork": True,
            "archived": False,
            "stargazers_count": 500,
            "forks_count": 50,
        },
    ],
    "releases_by_repo": {
        "Rambler-Bangla": [
            {
                "tag_name": "v40.0.0",
                "draft": False,
                "assets": [{"name": "patches.mpp", "download_count": 13387}],
            },
            {
                "tag_name": "v99.0.0-draft",
                "draft": True,
                "assets": [{"name": "draft.mpp", "download_count": 50000}],
            },
        ],
        "Claude-Proxy-Extension": [
            {"tag_name": "v4.3.0", "draft": False, "assets": [{"name": "ext.vsix", "download_count": 2}]}
        ],
        "antigravity-workflow-kit": [
            {"tag_name": "v3.0.2", "draft": False, "assets": [{"name": "kit.vsix", "download_count": 35}]}
        ],
        "humming-keyboard": [
            {"tag_name": "v2.0.0", "draft": False, "assets": [{"name": "hk.zip", "download_count": 582}]}
        ],
        "sonu": [
            {"tag_name": "v1.0.0", "draft": False, "assets": [{"name": "sonu.exe", "download_count": 580}]}
        ],
        "synthetic-private-repo": [
            {"tag_name": "v0.1.0", "draft": False, "assets": [{"name": "secret.zip", "download_count": 77777}]}
        ],
    },
    "open_vsx": [
        {
            "id": "ai-dev-2024/claude-proxy-status",
            "repo": "Claude-Proxy-Extension",
            "version": "4.3.0",
            "download_count": 10561,
        },
        {
            "id": "ai-dev-2024/antigravity-workflow-kit",
            "repo": "antigravity-workflow-kit",
            "version": "3.0.2",
            "download_count": 1527,
        },
    ],
}


class PortfolioStatsTests(unittest.TestCase):
    def test_aggregate_excludes_private_forks_and_drafts(self):
        metrics = generate_portfolio_stats.aggregate_metrics(
            SAMPLE_RAW, generated_at="2026-12-16T19:45:00Z"
        )
        self.assertEqual(metrics["public_repos"], 6)
        self.assertEqual(metrics["active_public_repos"], 5)
        self.assertEqual(metrics["archived_public_repos"], 1)
        self.assertEqual(metrics["total_stars"], 19)
        self.assertEqual(metrics["total_forks"], 4)
        self.assertEqual(metrics["published_releases"], 5)
        self.assertEqual(metrics["github_release_downloads"], 14586)
        self.assertEqual(metrics["open_vsx_downloads"], 12088)
        self.assertEqual(metrics["total_verified_downloads"], 26674)

        repo_names = {r["name"] for r in metrics["repos"]}
        self.assertNotIn("synthetic-private-repo", repo_names)
        self.assertNotIn("synthetic-fork-repo", repo_names)

        self.assertEqual(
            [p["name"] for p in metrics["top_projects"]],
            [
                "Rambler-Bangla",
                "Claude-Proxy-Extension",
                "antigravity-workflow-kit",
                "humming-keyboard",
                "sonu",
            ],
        )
        self.assertEqual(metrics["top_projects"][1]["total_downloads"], 10563)
        self.assertEqual(metrics["top_projects"][1]["source"], "Open VSX + GitHub")

    def test_render_svg_valid_xml_and_escaping(self):
        small_raw = dict(SAMPLE_RAW)
        small_raw["repos"] = [
            {
                "name": "tool<escaped>&demo",
                "private": False,
                "visibility": "public",
                "fork": False,
                "archived": False,
                "stargazers_count": 3,
                "forks_count": 1,
            }
        ]
        small_raw["releases_by_repo"] = {
            "tool<escaped>&demo": [
                {"tag_name": "v1.0.0", "draft": False, "assets": [{"name": "a.zip", "download_count": 10}]}
            ]
        }
        small_raw["open_vsx"] = []
        metrics = generate_portfolio_stats.aggregate_metrics(
            small_raw, generated_at="2026-12-16T19:45:00Z"
        )
        svg = generate_portfolio_stats.render_portfolio_svg(metrics)
        root = ET.fromstring(svg)
        self.assertTrue(root.tag.endswith("svg"))
        self.assertIn("tool&lt;escaped&gt;&amp;demo", svg)
        self.assertIn("2026-12-16 19:45 UTC", svg)

    def test_preserve_timestamp_if_unchanged_is_byte_idempotent(self):
        with tempfile.TemporaryDirectory() as tmp:
            raw_path = os.path.join(tmp, "raw.json")
            svg_path = os.path.join(tmp, "portfolio-stats.svg")
            json_path = os.path.join(tmp, "portfolio-stats.json")
            with open(raw_path, "w", encoding="utf-8") as fh:
                json.dump(SAMPLE_RAW, fh)

            buf1 = io.StringIO()
            with contextlib.redirect_stdout(buf1):
                rc1 = generate_portfolio_stats.main(
                    ["--input-json", raw_path, "--out-svg", svg_path, "--out-json", json_path]
                )
            self.assertEqual(rc1, 0)
            self.assertIn("Portfolio scorecard written:", buf1.getvalue())

            with open(json_path, encoding="utf-8") as fh:
                parsed = json.load(fh)
            parsed["generated_at"] = "2026-01-01T00:00:00Z"
            with open(json_path, "w", encoding="utf-8") as fh:
                json.dump(parsed, fh)

            argv = [
                "--input-json",
                raw_path,
                "--out-svg",
                svg_path,
                "--out-json",
                json_path,
                "--preserve-timestamp-if-unchanged",
            ]
            with contextlib.redirect_stdout(io.StringIO()):
                rc2 = generate_portfolio_stats.main(argv)
            self.assertEqual(rc2, 0)
            with open(svg_path, "rb") as fh:
                svg1 = fh.read()
            with open(json_path, "rb") as fh:
                json1 = fh.read()

            self.assertEqual(json.loads(json1.decode("utf-8"))["generated_at"], "2026-01-01T00:00:00Z")
            self.assertTrue(ET.fromstring(svg1.decode("utf-8")).tag.endswith("svg"))

            with contextlib.redirect_stdout(io.StringIO()):
                rc3 = generate_portfolio_stats.main(argv)
            self.assertEqual(rc3, 0)
            with open(svg_path, "rb") as fh:
                svg2 = fh.read()
            with open(json_path, "rb") as fh:
                json2 = fh.read()
            self.assertEqual(svg2, svg1)
            self.assertEqual(json2, json1)

    def test_checked_in_scorecard_artifacts_are_valid(self):
        svg_path = os.path.join(ROOT, "docs", "portfolio-stats.svg")
        json_path = os.path.join(ROOT, "docs", "portfolio-stats.json")
        self.assertTrue(os.path.isfile(svg_path), "docs/portfolio-stats.svg missing")
        self.assertTrue(os.path.isfile(json_path), "docs/portfolio-stats.json missing")
        with open(svg_path, encoding="utf-8") as fh:
            root = ET.fromstring(fh.read())
        self.assertTrue(root.tag.endswith("svg"))
        with open(json_path, encoding="utf-8") as fh:
            data = json.load(fh)
        self.assertGreater(data["public_repos"], 0)
        self.assertGreater(data["github_release_downloads"], 0)
        self.assertGreater(data["open_vsx_downloads"], 0)
        self.assertEqual(len(data["top_projects"]), 5)


if __name__ == "__main__":
    unittest.main()
