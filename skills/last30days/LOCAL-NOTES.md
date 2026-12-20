# last30days — LOCAL INSTALL NOTES (Muse / Zulfan)

Installed: 2026-12-08. Upstream: https://github.com/mvanhorn/last30days-skill
(forwarded by Zulfan as github.com/mvanhorn/last3… — the real repo is
`mvanhorn/last30days-skill`, ~82k stars, MIT, v4.9.0. `mvanhorn/last30days`
does NOT exist — 404.)

## What it is
Agent skill that researches a topic across Reddit, X, YouTube, TikTok, HN,
Polymarket, GitHub etc. over the last 30 days, scored by real engagement
(upvotes/likes/views), synthesized into one brief. Engine:
`scripts/last30days.py` (Python 3.12+). Read `SKILL.md` + the applicable
`references/*.md` before running (runtime.md is mandatory before any engine
command; research-runbook.md for topic runs; discovery.md for trending runs).

## Local safety configuration (DO NOT change without Zulfan's say-so)
- `~/.config/last30days/.env` (mode 0600) contains ONLY:
  `SETUP_COMPLETE=true`, `BROWSER_CONSENT=false`, `FROM_BROWSER=off`,
  `LAST30DAYS_REDDIT_SC_MIN_ITEMS=0`, `LAST30DAYS_YT_SC_MIN_ITEMS=0`.
- NO API keys, NO browser cookies, NO ScrapeCreators key. The setup wizard
  was deliberately NOT run (it asks for X cookies / ScrapeCreators signup).
- Working sources in this keyless mode: Hacker News, GitHub (gh authed as
  Tenguu0), Polymarket, keyless web floor, YouTube via yt-dlp. X / TikTok /
  Instagram / Threads need keys or cookies and stay OFF.
- `LAST30DAYS_ENGINE=python` is always exported: it forces the pure-Python
  fallback and prevents the engine downloading + executing the `last30days-core`
  Rust binary from GitHub Releases on first run.
- `yt-dlp` 2026.12.6 installed via pip --user (needed for YouTube).
  This VM's /usr/bin/python3.12 does NOT include
  ~/.local/lib/python3.12/site-packages in sys.path, so EVERY engine call
  must export `PYTHONPATH=/home/hatch/.local/lib/python3.12/site-packages`
  and `PATH=$HOME/.local/bin:$PATH` (see run-daily-scan.sh).
- Save dir: `~/workspace/research_notes/last30days` (via --save-dir and
  LAST30DAYS_MEMORY_DIR). Never the default ~/Documents/Last30Days.

## Verified working (2026-12-08)
- `--preflight`: "Ready to research with safe defaults", cookies off.
- Test run `GTA VI` (--quick): HN 6 stories / 84 pts / 93 comments,
  brief saved to `gta-vi-raw.md`. Exit 0.
- Test run `GTA 6 trailer reaction` (--search youtube,hackernews): HN 6
  items; YouTube lane found a video but failed on one video's format
  ("Requested format is not available") — direct yt-dlp on the same video
  works, so this is a per-video engine quirk, not a broken lane.

## Known limits on this VM (do not "fix" by adding keys/cookies)
- Reddit free search is HTTP 403-blocked from this network ("search refused
  this network; skipping it for 6h"). The engine degrades gracefully to
  Partial Coverage. Supplement Reddit via the agent's own web search.
- Run-cache writes fail ("Refusing to use directory under writable
  non-sticky ancestor: /home/hatch") — non-fatal; briefs still save.
  Follow-up/drill from cache will not work; re-run fresh instead.
- X, TikTok, Instagram, Threads, LinkedIn, Meta Ads: OFF (need keys/cookies).

## Daily scan
- Wrapper: `~/workspace/research_notes/last30days/run-daily-scan.sh`
  (4 quick topic runs: GTA VI / AI stickers+wallpapers / free NFT mint
  airdrop / indie games tower defense; logs to scan-YYYY-MM-DD-<slug>.log).
- Cron: `last30days-daily-scan`, daily ~08:00 WIB. The cron agent runs the
  wrapper, then synthesizes ONE short Indonesian digest from the logs and
  saves it as `digest-YYYY-MM-DD.md` in the same folder. Report only
  actionable items to the main chat; say plainly when a source returned
  nothing solid instead of padding.
- Topics fit Zulfan's work: GTA VI clips, sticker/wallpaper shop, free
  mints/airdrops, EMBERLINE/HOLLOW CROWN (indie games).
