#!/usr/bin/env python3
"""Generate a zero-dependency live public portfolio scorecard SVG and JSON.

Aggregates live public repository metrics from GitHub (stars, forks, published
release asset downloads) and live Open VSX extension downloads across
public muhib-karim repositories, then writes docs/portfolio-stats.svg and
docs/portfolio-stats.json.
"""
import argparse
from concurrent.futures import ThreadPoolExecutor
import datetime
import json
import os
import urllib.request
from xml.sax.saxutils import escape

DEFAULT_OWNER = "muhib-karim"
GITHUB_API_BASE = "https://api.github.com"
OPEN_VSX_API_BASE = "https://open-vsx.org/api"
OPEN_VSX_EXTENSIONS = (
    {
        "namespace": "ai-dev-2024",
        "extension": "claude-proxy-status",
        "repo": "Claude-Proxy-Extension",
    },
    {
        "namespace": "ai-dev-2024",
        "extension": "antigravity-workflow-kit",
        "repo": "antigravity-workflow-kit",
    },
)
_FONT = "'Google Sans Text', 'DejaVu Sans', system-ui, -apple-system, 'Segoe UI', sans-serif"
_MONO = "'JetBrains Mono', 'DejaVu Sans Mono', ui-monospace, SFMono-Regular, Menlo, monospace"


def _http_get_json(url, headers):
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def _github_get_json(url, token=""):
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "muhib-karim-portfolio-stats/1.0",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    return _http_get_json(url, headers)


def _paginate_github(url_base, token="", max_pages=10):
    items = []
    sep = "&" if "?" in url_base else "?"
    for page in range(1, max_pages + 1):
        batch = _github_get_json(f"{url_base}{sep}per_page=100&page={page}", token=token)
        if not isinstance(batch, list) or not batch:
            break
        items.extend(batch)
        if len(batch) < 100:
            break
    return items


def _is_public_non_fork(repo_obj):
    if not isinstance(repo_obj, dict):
        return False
    if repo_obj.get("private"):
        return False
    if repo_obj.get("visibility", "public") != "public":
        return False
    if repo_obj.get("fork"):
        return False
    return bool(str(repo_obj.get("name") or "").strip())


def fetch_raw_portfolio_data(owner, token=""):
    """Fetch live public repositories, release downloads, and Open VSX metrics."""
    raw_repos = _paginate_github(f"{GITHUB_API_BASE}/users/{owner}/repos?type=owner", token=token)
    public_repos = [r for r in raw_repos if _is_public_non_fork(r)]

    def _fetch_releases(repo_obj):
        name = str(repo_obj["name"])
        return name, _paginate_github(f"{GITHUB_API_BASE}/repos/{owner}/{name}/releases", token=token)

    releases_by_repo = {}
    if public_repos:
        with ThreadPoolExecutor(max_workers=6) as pool:
            for name, rels in pool.map(_fetch_releases, public_repos):
                releases_by_repo[name] = rels

    def _fetch_open_vsx(spec):
        ns = spec["namespace"]
        ext = spec["extension"]
        data = _http_get_json(
            f"{OPEN_VSX_API_BASE}/{ns}/{ext}",
            {"Accept": "application/json", "User-Agent": "muhib-karim-portfolio-stats/1.0"},
        )
        return {
            "id": f"{ns}/{ext}",
            "namespace": ns,
            "extension": ext,
            "repo": spec["repo"],
            "version": str(data.get("version") or ""),
            "download_count": max(0, int(data.get("downloadCount") or 0)),
        }

    with ThreadPoolExecutor(max_workers=2) as pool:
        open_vsx = list(pool.map(_fetch_open_vsx, OPEN_VSX_EXTENSIONS))

    return {
        "owner": owner,
        "repos": public_repos,
        "releases_by_repo": releases_by_repo,
        "open_vsx": open_vsx,
    }


def _count_repo_releases(releases):
    published_count = 0
    download_count = 0
    for rel in releases or []:
        if not isinstance(rel, dict) or rel.get("draft"):
            continue
        published_count += 1
        for asset in rel.get("assets") or []:
            if isinstance(asset, dict):
                download_count += max(0, int(asset.get("download_count") or 0))
    return published_count, download_count


def aggregate_metrics(raw_data, generated_at=None):
    """Aggregate strict public-only GitHub and Open VSX metrics."""
    owner = str(raw_data.get("owner") or DEFAULT_OWNER)
    releases_by_repo = raw_data.get("releases_by_repo") or {}

    open_vsx_by_repo = {}
    open_vsx_extensions = []
    total_open_vsx_dl = 0
    for item in raw_data.get("open_vsx") or []:
        if not isinstance(item, dict):
            continue
        dl = max(0, int(item.get("download_count") if item.get("download_count") is not None else (item.get("downloadCount") or 0)))
        repo_name = str(item.get("repo") or "").strip()
        ext_id = str(item.get("id") or "").strip()
        if not ext_id and item.get("namespace") and item.get("extension"):
            ext_id = f"{item['namespace']}/{item['extension']}"
        total_open_vsx_dl += dl
        if repo_name:
            open_vsx_by_repo[repo_name] = open_vsx_by_repo.get(repo_name, 0) + dl
        open_vsx_extensions.append(
            {
                "id": ext_id,
                "repo": repo_name,
                "version": str(item.get("version") or ""),
                "downloads": dl,
            }
        )

    repo_entries = []
    active_count = archived_count = total_stars = total_forks = total_releases = total_gh_dl = 0

    for repo_obj in raw_data.get("repos") or []:
        if not _is_public_non_fork(repo_obj):
            continue
        name = str(repo_obj["name"]).strip()
        archived = bool(repo_obj.get("archived", False))
        stars = max(0, int(repo_obj.get("stargazers_count") or 0))
        forks = max(0, int(repo_obj.get("forks_count") or 0))
        rel_count, gh_dl = _count_repo_releases(releases_by_repo.get(name))
        ovsx_dl = open_vsx_by_repo.get(name, 0)
        combined_dl = gh_dl + ovsx_dl

        if archived:
            archived_count += 1
        else:
            active_count += 1
        total_stars += stars
        total_forks += forks
        total_releases += rel_count
        total_gh_dl += gh_dl

        if gh_dl > 0 and ovsx_dl > 0:
            source = "Open VSX + GitHub"
        elif ovsx_dl > 0:
            source = "Open VSX"
        else:
            source = "GitHub Releases"

        repo_entries.append(
            {
                "name": name,
                "archived": archived,
                "stars": stars,
                "forks": forks,
                "releases": rel_count,
                "github_downloads": gh_dl,
                "open_vsx_downloads": ovsx_dl,
                "total_downloads": combined_dl,
                "source": source,
            }
        )

    repo_entries.sort(key=lambda r: (-r["total_downloads"], -r["stars"], -r["forks"], r["name"].lower()))
    top_projects = [
        {
            "name": r["name"],
            "total_downloads": r["total_downloads"],
            "github_downloads": r["github_downloads"],
            "open_vsx_downloads": r["open_vsx_downloads"],
            "stars": r["stars"],
            "forks": r["forks"],
            "releases": r["releases"],
            "source": r["source"],
        }
        for r in repo_entries[:5]
    ]

    return {
        "owner": owner,
        "generated_at": generated_at or datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "public_repos": len(repo_entries),
        "active_public_repos": active_count,
        "archived_public_repos": archived_count,
        "total_stars": total_stars,
        "total_forks": total_forks,
        "published_releases": total_releases,
        "github_release_downloads": total_gh_dl,
        "open_vsx_downloads": total_open_vsx_dl,
        "total_verified_downloads": total_gh_dl + total_open_vsx_dl,
        "open_vsx_extensions": open_vsx_extensions,
        "top_projects": top_projects,
        "repos": repo_entries,
    }


def _metrics_fingerprint(metrics):
    return {k: v for k, v in metrics.items() if k != "generated_at"}


def _fmt_int(value):
    return f"{int(value):,}"


def _format_updated_utc(iso_ts):
    raw = str(iso_ts or "").strip()
    if len(raw) >= 16 and "T" in raw:
        return f"{raw[:10]} {raw[11:16]} UTC"
    return raw.replace("T", " ").replace("Z", " UTC")


def _truncate_label(text, max_len=26):
    clean = str(text or "").strip()
    return clean if len(clean) <= max_len else clean[: max_len - 1] + "…"


def render_portfolio_svg(metrics):
    """Render a crisp dark-slate live portfolio scorecard SVG."""
    pub_repos = _fmt_int(metrics["public_repos"])
    active_repos = _fmt_int(metrics["active_public_repos"])
    archived_repos = _fmt_int(metrics["archived_public_repos"])
    stars = _fmt_int(metrics["total_stars"])
    forks = _fmt_int(metrics["total_forks"])
    releases = _fmt_int(metrics["published_releases"])
    gh_dl = _fmt_int(metrics["github_release_downloads"])
    ovsx_dl = _fmt_int(metrics["open_vsx_downloads"])
    total_dl = _fmt_int(metrics["total_verified_downloads"])
    ext_count = len(metrics.get("open_vsx_extensions") or [])
    updated = escape(_format_updated_utc(metrics.get("generated_at")))
    owner = escape(str(metrics.get("owner") or DEFAULT_OWNER).upper())

    kpi_cards = "\n".join(
        f'  <g transform="translate({x} 58)">\n'
        f'    <rect width="292" height="96" rx="15" fill="url(#card)" stroke="#1E3A5F" stroke-width="1.2"/>\n'
        f'    <rect x="16" y="0" width="260" height="3" rx="1.5" fill="{accent}" fill-opacity="0.9"/>\n'
        f'    <text x="20" y="25" font-family="{_FONT}" font-size="11.5" font-weight="700" fill="#94A3B8" letter-spacing="0.9">{escape(hdr)}</text>\n'
        f'    <text x="20" y="61" font-family="{_FONT}" font-size="31" font-weight="800" fill="#F8FAFC">{escape(val)}</text>\n'
        f'    <text x="20" y="82" font-family="{_FONT}" font-size="11.5" font-weight="600" fill="{scol}">{escape(sub)}</text>\n'
        f'  </g>'
        for x, accent, hdr, val, sub, scol in (
            (32, "#38BDF8", "PUBLIC REPOSITORIES", pub_repos, f"{active_repos} active · {archived_repos} archived", "#7DD3FC"),
            (340, "#FBBF24", "TOTAL GITHUB STARS", stars, f"{forks} forks · {releases} releases", "#FCD34D"),
            (648, "#34D399", "GITHUB RELEASE DOWNLOADS", gh_dl, "Verified GitHub release assets", "#86EFAC"),
            (956, "#A78BFA", "LIVE OPEN VSX DOWNLOADS", ovsx_dl, f"{ext_count} extensions · {total_dl} total DL", "#C4B5FD"),
        )
    )

    top_projects = metrics.get("top_projects") or []
    max_top_dl = max([int(p.get("total_downloads") or 0) for p in top_projects] + [1])
    rows = []
    for i, proj in enumerate(top_projects[:5]):
        base_y = 218 + i * 30
        dl_val = int(proj.get("total_downloads") or 0)
        gh_part = int(proj.get("github_downloads") or 0)
        ovsx_part = int(proj.get("open_vsx_downloads") or 0)
        stars_val = int(proj.get("stars") or 0)
        bar_w = max(10.0, (dl_val / float(max_top_dl)) * 500.0) if dl_val > 0 else 4.0
        if i == 0:
            bar_grad = "barGold"
            rank_fill = "#FCD34D"
        elif ovsx_part > gh_part:
            bar_grad = "barViolet"
            rank_fill = "#C4B5FD"
        else:
            bar_grad = "barCyan"
            rank_fill = "#7DD3FC"

        name_lbl = escape(_truncate_label(proj.get("name"), 26))
        src_lbl = escape(str(proj.get("source") or "GitHub Releases"))
        dl_lbl = escape(f"{_fmt_int(dl_val)} DL")
        star_lbl = escape(f"★ {_fmt_int(stars_val)}")

        rows.append(
            f'  <rect x="54" y="{base_y - 1}" width="26" height="20" rx="6" fill="#0B192E" stroke="#1E3A5F" stroke-width="1"/>\n'
            f'  <text x="67" y="{base_y + 13}" text-anchor="middle" font-family="{_MONO}" font-size="11" font-weight="700" fill="{rank_fill}">#{i + 1}</text>\n'
            f'  <text x="92" y="{base_y + 14}" font-family="{_MONO}" font-size="12.5" font-weight="700" fill="#F8FAFC">{name_lbl}</text>\n'
            f'  <text x="316" y="{base_y + 13}" font-family="{_FONT}" font-size="11" font-weight="600" fill="#94A3B8">{src_lbl}</text>\n'
            f'  <rect x="470" y="{base_y + 4}" width="500" height="12" rx="6" fill="#0B192E" stroke="#1E3A5F" stroke-width="1"/>\n'
            f'  <rect x="470" y="{base_y + 4}" width="{bar_w:.1f}" height="12" rx="6" fill="url(#{bar_grad})"/>\n'
            f'  <text x="1132" y="{base_y + 14}" text-anchor="end" font-family="{_MONO}" font-size="12" font-weight="700" fill="#F8FAFC">{dl_lbl}</text>\n'
            f'  <text x="1224" y="{base_y + 14}" text-anchor="end" font-family="{_MONO}" font-size="11.5" font-weight="600" fill="#CBD5E1">{star_lbl}</text>'
        )

    if not rows:
        rows.append(
            f'  <text x="640" y="290" text-anchor="middle" font-family="{_FONT}" font-size="13" fill="#94A3B8">No public project metrics available</text>'
        )
    rows_block = "\n".join(rows)

    title = escape(
        f"{metrics.get('owner') or DEFAULT_OWNER} Live Public Portfolio Scorecard — "
        f"{pub_repos} Public Repos, {stars} Stars, {total_dl} Verified Downloads"
    )
    desc = escape(
        f"Auto-updated scorecard across public repositories for {metrics.get('owner') or DEFAULT_OWNER}: "
        f"{pub_repos} public repos ({active_repos} active, {archived_repos} archived), "
        f"{stars} GitHub stars, {forks} forks, {gh_dl} GitHub release downloads, "
        f"and {ovsx_dl} Open VSX extension downloads."
    )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="396" viewBox="0 0 1280 396" role="img" aria-labelledby="title desc">
  <title id="title">{title}</title>
  <desc id="desc">{desc}</desc>
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#050A14"/><stop offset="0.52" stop-color="#0A1529"/><stop offset="1" stop-color="#0F213D"/></linearGradient>
    <radialGradient id="cyanGlow" cx="0.16" cy="0.20" r="0.42"><stop offset="0" stop-color="#38BDF8" stop-opacity="0.17"/><stop offset="1" stop-color="#38BDF8" stop-opacity="0"/></radialGradient>
    <radialGradient id="mintGlow" cx="0.72" cy="0.24" r="0.40"><stop offset="0" stop-color="#34D399" stop-opacity="0.14"/><stop offset="1" stop-color="#34D399" stop-opacity="0"/></radialGradient>
    <radialGradient id="violetGlow" cx="0.88" cy="0.88" r="0.40"><stop offset="0" stop-color="#A78BFA" stop-opacity="0.15"/><stop offset="1" stop-color="#A78BFA" stop-opacity="0"/></radialGradient>
    <linearGradient id="card" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0E2039" stop-opacity="0.95"/><stop offset="1" stop-color="#081426" stop-opacity="0.97"/></linearGradient>
    <linearGradient id="barGold" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#F59E0B"/><stop offset="1" stop-color="#FCD34D"/></linearGradient>
    <linearGradient id="barCyan" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#0284C7"/><stop offset="1" stop-color="#38BDF8"/></linearGradient>
    <linearGradient id="barViolet" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#7C3AED"/><stop offset="1" stop-color="#A78BFA"/></linearGradient>
  </defs>
  <rect width="1280" height="396" rx="22" fill="url(#bg)"/>
  <rect width="1280" height="396" rx="22" fill="url(#cyanGlow)"/>
  <rect width="1280" height="396" rx="22" fill="url(#mintGlow)"/>
  <rect width="1280" height="396" rx="22" fill="url(#violetGlow)"/>
  <rect x="0.75" y="0.75" width="1278.5" height="394.5" rx="21.25" fill="none" stroke="#1E3A5F" stroke-width="1.5"/>
  <circle cx="42" cy="34" r="5" fill="#34D399"/>
  <text x="56" y="38.5" font-family="{_FONT}" font-size="12" font-weight="700" fill="#34D399" letter-spacing="1.4">{owner} · LIVE PUBLIC PORTFOLIO SCORECARD</text>
  <rect x="928" y="20" width="320" height="28" rx="14" fill="#0B192E" stroke="#1E3A5F" stroke-width="1"/>
  <text x="1088" y="38" text-anchor="middle" font-family="{_MONO}" font-size="11" font-weight="600" fill="#94A3B8">Updated {updated}</text>
{kpi_cards}
  <rect x="32" y="170" width="1216" height="202" rx="15" fill="url(#card)" stroke="#1E3A5F" stroke-width="1.2"/>
  <text x="54" y="194" font-family="{_FONT}" font-size="11.5" font-weight="700" fill="#94A3B8" letter-spacing="0.9">TOP 5 PROJECTS BY VERIFIED TRACTION</text>
  <text x="1224" y="194" text-anchor="end" font-family="{_FONT}" font-size="11" font-weight="600" fill="#94A3B8">GitHub Release Assets + Open VSX Registry · Public Repos Only</text>
  <line x1="54" y1="206" x2="1224" y2="206" stroke="#1E3A5F" stroke-width="1"/>
{rows_block}
</svg>
'''


def main(argv=None):
    parser = argparse.ArgumentParser(description="Generate live public portfolio scorecard SVG and JSON.")
    parser.add_argument("--owner", default=DEFAULT_OWNER, help="GitHub owner handle")
    parser.add_argument("--input-json", default="", help="Optional offline JSON snapshot for tests")
    parser.add_argument("--out-svg", default="docs/portfolio-stats.svg", help="Output SVG file path")
    parser.add_argument("--out-json", default="docs/portfolio-stats.json", help="Output JSON metrics path")
    parser.add_argument(
        "--preserve-timestamp-if-unchanged",
        action="store_true",
        help="Keep previous generated_at timestamp when all metrics match",
    )
    args = parser.parse_args(argv)

    if args.input_json:
        with open(args.input_json, encoding="utf-8") as fh:
            raw_data = json.load(fh)
    else:
        raw_data = fetch_raw_portfolio_data(args.owner, token=os.environ.get("GITHUB_TOKEN", ""))

    metrics = aggregate_metrics(raw_data)
    if args.preserve_timestamp_if_unchanged and os.path.isfile(args.out_json):
        try:
            with open(args.out_json, encoding="utf-8") as fh:
                prev = json.load(fh)
            if _metrics_fingerprint(prev) == _metrics_fingerprint(metrics) and prev.get("generated_at"):
                metrics["generated_at"] = prev["generated_at"]
        except Exception:
            pass

    for out_path, content in (
        (args.out_svg, render_portfolio_svg(metrics)),
        (args.out_json, json.dumps(metrics, indent=2) + "\n"),
    ):
        os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
        with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(content)

    print(
        f"Portfolio scorecard written: {args.out_svg} "
        f"(repos={metrics['public_repos']}, stars={metrics['total_stars']}, "
        f"forks={metrics['total_forks']}, gh_dl={metrics['github_release_downloads']}, "
        f"open_vsx_dl={metrics['open_vsx_downloads']}, total_dl={metrics['total_verified_downloads']})"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
