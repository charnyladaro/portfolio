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

---

## Credits

- Original portfolio content, CV, badges, and images: Charnyl Adaro
- HTB writeups: Charnyl Adaro — sanitized for publication
- Theme and build pipeline: this staging build
- Fonts: Inter + JetBrains Mono (Google Fonts); icons: Font Awesome 6
