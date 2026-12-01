#!/usr/bin/env python3
"""
Build the HTB writeup pages for the pentester portfolio.

- Reads the five source writeups from the Desktop when --refresh is used.
- Redacts flags, credentials, hashes, tokens, and key material using a
  local-only map at ~/.config/charnyl-portfolio/redactions.json.
- Writes sanitized Markdown into writeups-src/.
- Converts to styled HTML into writeups/.
- Regenerates assets/pygments.css for code highlighting.

Run from the portfolio-pentester directory:
    python3 build-writeups.py            # rebuild HTML from sanitized Markdown
    python3 build-writeups.py --refresh  # re-import + sanitize Desktop sources
"""

import html
import json
import re
import sys
from pathlib import Path

import markdown
from pygments.formatters import HtmlFormatter

BASE = Path(__file__).resolve().parent
SRC_DIR = BASE / "writeups-src"
OUT_DIR = BASE / "writeups"
DESKTOP = Path.home() / "Desktop"
REFRESH = "--refresh" in sys.argv

WRITEUPS = [
    {
        "slug": "takeoff",
        "source": "Takeoff-HTB-Writeup.md",
        "title": "HTB — Takeoff",
        "machine": "Takeoff",
        "os": "Linux",
        "difficulty": "Hard",
        "season": "Season 12",
        "date": "03 Nov 2026",
        "date_iso": "2026-11-03",
        "chain": "Go text/template SSTI hidden in the PDF render path → /proc/self/environ secret leak → forged gob + HMAC-SHA256 boarding pass → n8n container root → SUID bash across a non-nosuid bind mount.",
        "tags": ["Go SSTI", "HMAC forgery", "n8n", "container escape", "SUID"],
        "prev": "autopilot",
        "next": None,
    },
    {
        "slug": "blocksynergy",
        "source": "blocksynergy-writeup.md",
        "title": "HTB — BlockSynergy",
        "machine": "BlockSynergy",
        "os": "Linux",
        "difficulty": "Insane",
        "season": "Season 11",
        "date": "29 Oct 2026",
        "date_iso": "2026-10-29",
        "chain": "Proof-of-work mining to unlock VIP → SSRF through the node tester → command injection in ping_node → smart-contract path traversal → TOCTOU race against the root restore daemon.",
        "tags": ["SSRF", "command injection", "path traversal", "TOCTOU", "blockchain"],
        "prev": "scaffold",
        "next": "takeoff",
    },
    {
        "slug": "scaffold",
        "source": "Scaffold-HTB-writeup.md",
        "title": "HTB — Scaffold",
        "machine": "Scaffold",
        "os": "Windows / AD",
        "difficulty": "Hard",
        "season": "Windows / AD",
        "date": "25 Oct 2026",
        "date_iso": "2026-10-25",
        "chain": "LDAP description leak → MDT Monitor stored XXE → AD ACL chain → ESC1 via a computer account → Certighost → DC impersonation → DCSync → root.",
        "tags": ["LDAP", "XXE", "ADCS ESC1", "Certighost", "DCSync"],
        "prev": "cohort",
        "next": "blocksynergy",
    },
    {
        "slug": "cohort",
        "source": "Cohort-HTB-writeup.md",
        "title": "HTB — Cohort",
        "machine": "Cohort",
        "os": "Linux",
        "difficulty": "Easy",
        "season": "Season 11",
        "date": "24 Oct 2026",
        "date_iso": "2026-10-24",
        "chain": "SSRF blocklist bypass with a decimal IP → hidden marimo virtual host → pre-auth terminal RCE (CVE-2026-39987) → PackageKit D-Bus TOCTOU to root (CVE-2026-41651).",
        "tags": ["SSRF", "CVE-2026-39987", "marimo", "PackageKit", "TOCTOU"],
        "prev": "autopilot",
        "next": "scaffold",
    },
    {
        "slug": "autopilot",
        "source": "HTB-Autopilot-Writeup.md",
        "title": "HTB — Autopilot",
        "machine": "Autopilot",
        "os": "Windows / AD",
        "difficulty": "Insane",
        "season": "Season 12",
        "date": "23 Oct 2026",
        "date_iso": "2026-10-23",
        "chain": "grommunio webmail → PHP execution in user-writable Files storage → Postfix daemon_directory hijack to root → S/MIME and session credential harvest → Domain Admin token impersonation → DCSync.",
        "tags": ["grommunio", "Postfix hijack", "S/MIME", "ADCS", "token theft"],
        "prev": None,
        "next": "cohort",
    },
]

BY_SLUG = {item["slug"]: item for item in WRITEUPS}

# The secret -> placeholder map lives outside the published site so the
# sanitizer itself never leaks the values it is meant to remove.
# Default: ~/.config/charnyl-portfolio/redactions.json (chmod 600).
REDACTIONS_PATH = Path.home() / ".config" / "charnyl-portfolio" / "redactions.json"


def load_replacements():
    if not REDACTIONS_PATH.exists():
        return {}
    data = json.loads(REDACTIONS_PATH.read_text(encoding="utf-8"))
    return {
        key: value
        for key, value in data.items()
        if not key.startswith("_") and isinstance(value, str)
    }


REPLACEMENTS = load_replacements()


def sanitize(text: str) -> str:
    """Redact known secrets, then catch leftovers with conservative patterns."""
    for secret in sorted(REPLACEMENTS, key=len, reverse=True):
        text = text.replace(secret, REPLACEMENTS[secret])

    # Full JWTs and truncated JWT-looking strings.
    text = re.sub(
        r"eyJ[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{5,}\.[A-Za-z0-9_-]{8,}",
        "[JWT_REDACTED]",
        text,
    )
    text = re.sub(r"eyJ[A-Za-z0-9_-]{8,}\.\.\.[A-Za-z0-9_-]{8,}", "[JWT_REDACTED]", text)

    # Bcrypt hashes.
    text = re.sub(r"\$2[aby]\$\d{2}\$[./A-Za-z0-9]{10,}", "[BCRYPT_HASH_REDACTED]", text)

    # Any 32-hex value that survived (flag or NT hash).
    text = re.sub(r"\b[0-9a-f]{32}\b", "[HASH_REDACTED]", text)

    return text


def strip_first_h1(text: str) -> str:
    return re.sub(r"\A#\s+.*\n+", "", text, count=1)


def build_markdown() -> None:
    SRC_DIR.mkdir(parents=True, exist_ok=True)
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    (BASE / "assets").mkdir(parents=True, exist_ok=True)

    # Pygments stylesheet (github-dark works well on the dark article surface).
    formatter = HtmlFormatter(style="github-dark")
    (BASE / "assets" / "pygments.css").write_text(
        formatter.get_style_defs(".highlight"), encoding="utf-8"
    )

    for item in WRITEUPS:
        sanitized_path = SRC_DIR / f"{item['slug']}.md"

        # By default, rebuild from the sanitized Markdown so manual edits persist.
        # Pass --refresh to re-import and re-sanitize from the Desktop originals.
        if REFRESH or not sanitized_path.exists():
            if not REPLACEMENTS:
                raise SystemExit(
                    "Refusing to import raw writeups without a redactions map.\n"
                    f"Create {REDACTIONS_PATH} with JSON of secret -> placeholder pairs."
                )
            source_path = DESKTOP / item["source"]
            if not source_path.exists():
                raise SystemExit(f"Missing source writeup: {source_path}")

            raw = source_path.read_text(encoding="utf-8")
            clean = sanitize(raw)
            clean = strip_first_h1(clean)
            sanitized_path.write_text(clean, encoding="utf-8")

        clean = sanitized_path.read_text(encoding="utf-8")

        md = markdown.Markdown(
            extensions=[
                "extra",
                "sane_lists",
                "codehilite",
                "toc",
                "admonition",
            ],
            extension_configs={
                "codehilite": {"css_class": "highlight", "guess_lang": False},
                "toc": {"toc_depth": "2-3", "permalink": False},
            },
        )
        body = md.convert(clean)

        prev_item = BY_SLUG.get(item["prev"]) if item["prev"] else None
        next_item = BY_SLUG.get(item["next"]) if item["next"] else None

        page = render_page(item, body, md.toc, prev_item, next_item)
        (OUT_DIR / f"{item['slug']}.html").write_text(page, encoding="utf-8")
        print(f"built writeups/{item['slug']}.html")


def badge_class(value: str) -> str:
    return {
        "Easy": "badge--easy",
        "Medium": "badge--medium",
        "Hard": "badge--hard",
        "Insane": "badge--insane",
    }.get(value, "")


def render_page(item, body, toc, prev_item, next_item) -> str:
    title = html.escape(item["title"])
    chain = html.escape(item["chain"])
    tags = "".join(f'<span class="tag">{html.escape(tag)}</span>' for tag in item["tags"])

    prev_html = ""
    if prev_item:
        prev_html = f"""
                <a href="{prev_item['slug']}.html" class="wp-nav-link prev">
                    <span class="wp-dir">&larr; previous writeup</span>
                    <span class="wp-name">{html.escape(prev_item['title'])}</span>
                </a>"""
    else:
        prev_html = '<span></span>'

    next_html = ""
    if next_item:
        next_html = f"""
                <a href="{next_item['slug']}.html" class="wp-nav-link next">
                    <span class="wp-dir">next writeup &rarr;</span>
                    <span class="wp-name">{html.escape(next_item['title'])}</span>
                </a>"""

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>{title} — Charnyl Adaro</title>
    <meta name="description" content="Hack The Box {html.escape(item['machine'])} writeup by Charnyl Adaro — {html.escape(item['difficulty'])}, {html.escape(item['os'])}. Sanitized full-box walkthrough." />
    <meta property="og:type" content="article" />
    <meta property="og:title" content="{title} — HTB Writeup" />
    <meta property="og:description" content="{html.escape(item['machine'])} — {html.escape(item['difficulty'])} {html.escape(item['os'])}. Full sanitized walkthrough." />
    <meta property="og:url" content="https://charnyladaro.github.io/portfolio/writeups/{item['slug']}.html" />
    <meta property="og:image" content="https://charnyladaro.github.io/portfolio/assets/profile-pic.png" />
    <link rel="icon" type="image/png" href="../assets/cha-logo.png" />
    <link rel="stylesheet" href="../style.css" />
    <link rel="stylesheet" href="../assets/pygments.css" />
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css" />
</head>
<body>
    <a href="#main" class="skip-link">Skip to content</a>

    <nav class="navbar" aria-label="Main navigation">
        <div class="container nav-inner">
            <a href="../index.html" class="logo" aria-label="Charnyl Adaro — home">
                <span class="logo-mark">&gt;_</span>
                <span class="logo-name">charnyl<span class="logo-dim">.adaro</span></span>
            </a>
            <ul class="nav-links" id="navLinks">
                <li><a href="../index.html#about" class="nav-link">about</a></li>
                <li><a href="../index.html#skills" class="nav-link">skills</a></li>
                <li><a href="../index.html#experience" class="nav-link">experience</a></li>
                <li><a href="../writeups.html" class="nav-link active">writeups</a></li>
                <li><a href="../index.html#certifications" class="nav-link">certs</a></li>
                <li><a href="../index.html#contact" class="nav-link">contact</a></li>
                <li><a href="../index.html#contact" class="nav-cta">hire me</a></li>
            </ul>
            <button class="hamburger" id="hamburger" type="button" aria-label="Toggle navigation menu" aria-expanded="false" aria-controls="navLinks">
                <span></span>
                <span></span>
                <span></span>
            </button>
        </div>
    </nav>

    <main id="main">
        <header class="writeup-hero">
            <div class="container">
                <div class="breadcrumb">
                    <a href="../index.html">~</a><span>/</span><a href="../writeups.html">writeups</a><span>/</span>{item['slug']}
                </div>
                <div class="writeup-meta">
                    <span class="badge {badge_class(item['difficulty'])}">{html.escape(item['difficulty'])}</span>
                    <span class="badge badge--os">{html.escape(item['os'])}</span>
                    <span class="badge">{html.escape(item['season'])}</span>
                    <span class="sep">·</span>
                    <span class="meta-item"><i class="far fa-calendar"></i> {html.escape(item['date'])}</span>
                    <span class="sep">·</span>
                    <span class="meta-item"><i class="fas fa-flag-checkered"></i> user + root</span>
                </div>
                <h1>{title}</h1>
                <div class="wc-tags">{tags}</div>

                <div class="chain-box">
                    <div class="chain-label">attack chain</div>
                    <p>{chain}</p>
                </div>

                <div class="notice">
                    <i class="fas fa-triangle-exclamation"></i>
                    <div>
                        <strong>Sanitized + spoiler warning.</strong>
                        Every flag, password, hash, token, and key in this writeup has been redacted.
                        These machines may still be active on Hack The Box — if you are currently
                        working on one, close this page and come back after you've owned it.
                    </div>
                </div>
            </div>
        </header>

        <div class="container writeup-layout">
            <aside class="writeup-aside">
                <div class="toc-sticky">
                    <details class="toc-box" open>
                        <summary>// on_this_page</summary>
                        {toc}
                    </details>
                    <p class="aside-note">
                        source: Hack The Box lab · authorized testing only<br />
                        flags + credentials redacted
                    </p>
                </div>
            </aside>

            <article class="prose">
                {body}

                <div class="writeup-footer-nav">
                    {prev_html}
                    {next_html}
                </div>
            </article>
        </div>
    </main>

    <footer class="footer">
        <div class="container footer-inner">
            <div class="footer-left">
                &copy; <span id="year">2026</span> <strong>Charnyl Adaro</strong> · built with intent, no frameworks.
            </div>
            <div class="footer-socials">
                <a href="https://linkedin.com/in/charnyladaro" target="_blank" rel="noopener noreferrer" aria-label="LinkedIn"><i class="fab fa-linkedin"></i></a>
                <a href="https://github.com/charnyladaro" target="_blank" rel="noopener noreferrer" aria-label="GitHub"><i class="fab fa-github"></i></a>
                <a href="mailto:charnyladaro@gmail.com" aria-label="Email"><i class="fas fa-envelope"></i></a>
            </div>
        </div>
    </footer>

    <script src="../script.js"></script>
</body>
</html>
"""


if __name__ == "__main__":
    build_markdown()
