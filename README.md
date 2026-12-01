# Charnyl Adaro — Penetration Tester Portfolio

Staged redesign of [charnyladaro/portfolio](https://github.com/charnyladaro/portfolio),
repositioned from a general "Digital Security Lead" site into a **pentester portfolio**
with a dark operator theme and a full **Hack The Box writeups** section.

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
| Writeups | None | **5 full HTB writeups** + filterable index page |
| Certifications | 4 cards | 4 cards, dark styling, verify overlays, and a **CPTS in-progress** banner |
| Projects | 2 cards | 3 cards (added the writeup collection) |
| Tutorials | Unlinked `tutorials.html` / `tutorials.js` | Removed from the staging build (unlinked and off-topic) |
| Docs | Generic README | This README + build pipeline notes |

---

## The five writeups

| Box | Difficulty | OS | Chain |
|---|---|---|---|
| **Takeoff** | Hard | Linux | Go SSTI in a PDF render path → env leak → forged gob+HMAC token → n8n root → SUID bash over a bind mount |
| **BlockSynergy** | Insane | Linux | PoW mining → SSRF → command injection → smart-contract traversal → TOCTOU race |
| **Scaffold** | Hard | Windows/AD | LDAP leak → MDT Monitor XXE → ACL chain → ESC1 → Certighost → DCSync |
| **Cohort** | Easy | Linux | SSRF blocklist bypass → marimo pre-auth RCE → PackageKit TOCTOU |
| **Autopilot** | Insane | Windows/AD | grommunio webmail → PHP RCE → Postfix hijack → credential harvest → DA token theft |

Every page includes a spoiler/sanitization banner, a chain summary, a sticky
table of contents, copy buttons on code blocks, and previous/next navigation.

### ⚠️ Hack The Box policy — read before publishing

These machines were **active on Hack The Box when the writeups were written**.
HTB's Terms of Service prohibit publishing solutions for active machines; public
writeups are normally allowed only after a machine retires.

The staging build mitigates the obvious risks — **all flags, passwords, hashes,
tokens, and key material are redacted**, and each page carries a spoiler warning —
but redaction does **not** override HTB's policy.

Before you deploy this publicly, choose one:

1. **Keep the writeups offline/private until the boxes retire** (safest), or
2. **Publish only the retired boxes** and remove the others from `writeups/`, or
3. **Ask HTB support** for permission and follow their guidance.

The rest of the portfolio (about, skills, experience, projects) is safe to publish
immediately.

---

## Preview locally

```bash
cd ~/Desktop/portfolio-pentester
python3 -m http.server 8000
```

Open <http://localhost:8000>.

No build step is needed to view the site — the HTML is pre-generated. The Python
script is only for rebuilding writeup pages.

---

## Structure

```
portfolio-pentester/
├── index.html                  # Main portfolio
├── writeups.html               # Filterable HTB writeup index
├── style.css                   # Dark operator theme + responsive rules
├── script.js                   # Nav, reveals, filters, copy buttons, TOC
├── build-writeups.py           # Sanitizer + Markdown → HTML generator
├── redactions.example.json     # Template for the local-only secret map
├── writeups/
│   ├── takeoff.html
│   ├── blocksynergy.html
│   ├── scaffold.html
│   ├── cohort.html
│   └── autopilot.html
├── writeups-src/               # Sanitized Markdown sources (editable)
├── assets/
│   ├── pygments.css            # Generated syntax highlighting
│   ├── profile-pic.webp        # About card avatar
│   ├── certificates/           # Cert badges
│   └── projects/               # Project screenshots
├── .github/workflows/static.yml
└── README.md
```

Legacy assets from the original portfolio are still present in `assets/` so
nothing is lost; unused files can be pruned after you merge.

---

## Editing the writeups

The sanitized Markdown lives in `writeups-src/`. Edit those files, then rebuild:

```bash
python3 build-writeups.py
```

To re-import the original files from `~/Desktop` and re-run sanitization
(**this overwrites manual edits in `writeups-src/`**):

```bash
python3 build-writeups.py --refresh
```

### Sanitization

The exact secret → placeholder map is **not stored in this folder**. It lives
outside the published site at:

```text
~/.config/charnyl-portfolio/redactions.json   (chmod 600)
```

`build-writeups.py` reads that file when importing raw writeups. A template is
included as `redactions.example.json`; copy it into place and fill in the real
pairs. Keeping the map outside the repo means the deployed site never ships the
values it is supposed to hide.

The sanitizer redacts:

- HTB user/root flags (including old-instance flags) → `HTB{*_redacted}`
- Passwords, cert passwords, service-account credentials → `[REDACTED]`
- NT hashes → `[NT_HASH_REDACTED]`
- JWTs, session cookies, booking tokens → `[JWT_REDACTED]` / `[COOKIE_REDACTED]` / `[TOKEN_REDACTED]`
- HMAC signing keys → `[HMAC_KEY_REDACTED]`
- Any leftover 32-hex value (flag or hash) → `[HASH_REDACTED]`

If you add a new writeup, add it to the `WRITEUPS` list at the top of the script,
add its secrets to the local redactions map, and add a card to `writeups.html`
(and optionally `index.html`).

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
git commit -m "Reposition portfolio as pentester; add HTB writeups"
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
- HTB writeups: Charnyl Adaro — sanitized for publication
- Theme and build pipeline: this staging build
- Fonts: Inter + JetBrains Mono (Google Fonts); icons: Font Awesome 6
