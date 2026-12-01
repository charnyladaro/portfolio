# Charnyl Adaro — Penetration Tester Portfolio

Staged redesign of [charnyladaro/portfolio](https://github.com/charnyladaro/portfolio),
repositioned from a general "Digital Security Lead" site into a **pentester portfolio**
with a dark operator theme.

> **Status:** staged in `~/Desktop/portfolio-pentester/` for review.
> Nothing has been pushed to GitHub yet.
>
> **Currently pursuing:** HTB Certified Penetration Testing Specialist (CPTS).

---

## What changed

| Area | Before | After |
|---|---|---|
| Positioning | Digital Security Lead / Computer Engineer | **Penetration Tester / Offensive Security** (current role retained) |
| Theme | Light lavender/white | **Dark operator** — terminal green, mono labels, grid background |
| Hero | Profile photo + generic security copy | Terminal profile card with focus, CPTS study status, and recent HTB boxes |
| Skills | 3 broad cards | **6 cards** — offensive tooling, web/API, Active Directory, systems/code, methodology, defensive context |
| Experience | 3 roles | Same 3 roles, rewritten with a pentest/assessment focus |
| Certifications | 4 cards | 4 cards, dark styling, verify overlays, and a **CPTS in-progress** banner |
| Projects | 2 cards | 3 cards (CPTS study lab replaces the writeup collection card) |
| Writeups | None | **Built and sanitized, but held privately** until the machines retire |
| Tutorials | Unlinked `tutorials.html` / `tutorials.js` | Removed from the staging build (unlinked and off-topic) |
| Docs | Generic README | This README + private writeup workflow |

---

## Writeups: private for now

All five HTB machines documented in the writeups are **still active** on Hack The Box:

- Takeoff
- BlockSynergy
- Scaffold
- Cohort
- Autopilot

HTB's Terms of Service prohibit publishing solutions for active machines. The
writeups are complete, sanitized, and ready to publish, but they are **not part
of this public build** — no nav link, no section, no cards, and no pages in the
portfolio folder.

They live in a separate private companion folder:

```text
~/Desktop/portfolio-writeups-private/
├── writeups.html               # Filterable writeup index
├── writeups/                   # Five generated writeup pages
├── writeups-src/               # Sanitized Markdown sources
├── build-writeups.py           # Sanitizer + Markdown → HTML generator
├── redactions.example.json     # Template for the local-only secret map
└── assets/pygments.css         # Syntax highlighting for writeup pages
```

The original raw writeups on the Desktop still contain live flags and
credentials. Keep those private too.

### Re-enabling after retirement

1. Confirm each machine appears under **Retired** on
   <https://app.hackthebox.com/machines>.
2. Copy `writeups.html` and `writeups/` into `~/Desktop/portfolio-pentester/`.
3. Copy `assets/pygments.css` into `~/Desktop/portfolio-pentester/assets/`.
4. Copy `build-writeups.py` and `writeups-src/` back if you need to rebuild.
5. Re-add the writeups nav item, hero/section links, and the README section
   (or restore them from Git history).
6. Remove the writeup lines from `.gitignore`.
7. Preview locally and check every link before deploying.

The generated pages use relative paths (`../style.css`, `../assets/...`), so they
work as soon as they are copied back into the portfolio root.

---

## Preview locally

```bash
cd ~/Desktop/portfolio-pentester
python3 -m http.server 8000
```

Open <http://localhost:8000>.

---

## Structure

```
portfolio-pentester/
├── index.html                  # Main portfolio (no writeups)
├── style.css                   # Dark operator theme + responsive rules
├── script.js                   # Nav, reveal animations, scroll state
├── assets/
│   ├── profile-pic.webp        # About card avatar
│   ├── certificates/           # Cert badges
│   └── projects/               # Project screenshots
├── .github/workflows/static.yml
├── .gitignore                  # Keeps private writeups out of the public build
└── README.md
```

Legacy assets from the original portfolio are still present in `assets/` so
nothing is lost; unused files can be pruned after you merge.

---

## Sanitization (private workflow)

The exact secret → placeholder map is **not stored in this folder**. It lives
outside the published site at:

```text
~/.config/charnyl-portfolio/redactions.json   (chmod 600)
```

`build-writeups.py` reads that file when importing raw writeups. A template is
included in the private companion folder as `redactions.example.json`.

The sanitizer redacts:

- HTB user/root flags (including old-instance flags) → `HTB{*_redacted}`
- Passwords, cert passwords, service-account credentials → `[REDACTED]`
- NT hashes → `[NT_HASH_REDACTED]`
- JWTs, session cookies, booking tokens → `[JWT_REDACTED]` / `[COOKIE_REDACTED]` / `[TOKEN_REDACTED]`
- HMAC signing keys → `[HMAC_KEY_REDACTED]`
- Any leftover 32-hex value (flag or hash) → `[HASH_REDACTED]`

---

## Merging into the live repo

When you're happy with the staging folder:

```bash
cd ~/Desktop/portfolio-pentester
git init
git remote add origin https://github.com/charnyladaro/portfolio.git
git fetch origin
git checkout -b pentester-portfolio
git add .
git commit -m "Reposition portfolio as pentester; add CPTS in-progress"
git push -u origin pentester-portfolio
```

Then open a pull request on GitHub, review the diff, and merge to `main`.
The existing GitHub Pages workflow will deploy on merge.

If you prefer to merge directly into your existing clone, copy the staged files
over the clone (keep `.git/`), then commit and push. Delete the old
`tutorials.html`, `tutorials.js`, and `mediaqueries.css` from the destination if
they are still present; they are not used by this build.

> The downloadable CV (`assets/Charnyl Adaro.pdf`) is unchanged from the
> original portfolio. Update it separately if you want the PDF to match the new
> pentester positioning.

---

## Credits

- Original portfolio content, CV, badges, and images: Charnyl Adaro
- HTB writeups: Charnyl Adaro — sanitized, held privately until retirement
- Theme and build pipeline: this staging build
- Fonts: Inter + JetBrains Mono (Google Fonts); icons: Font Awesome 6
