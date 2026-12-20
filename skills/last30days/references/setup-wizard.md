# First-run setup and source repair

Read when the root setup or repair gate applies; first run → Step 0. After onboarding resume the original route, including discovery — never downgrade it to topic research.

**Repair entry (including when `SETUP_COMPLETE=true`):** for a requested repair or a doctor's host-specific prescription, open `references/setup-manual-and-repair.md` with `muse.read` and go directly to the applicable **Manual Setup Guide** subsection there. Skip Step 0, its welcome, offers, source-tier prompts, and topic picker. That guide's completion tail applies only to onboarding: during repair, do not write `SETUP_COMPLETE=true`, and do not start research unless it was requested. Return to the original request after the authorized repair or repair guidance.

Only the authorized repair. Reading this guide/a prescription authorizes no installs, browser launches, cookie reads, or config writes. Browser access needs explicit browser-cookie consent; existing authorization applies; refusal/skip/no answer is not consent. On a `LAST30DAYS_HOST=grok-bot` host, use only **X on a Grok Bot (repair)** for X; never read a browser session or use the Linux / Mac mini repair. Preserve the MacBook exception, human login handoff, and block/challenge/rate-limit stop rules in the applicable subsection.

## Step 0: First-Run Setup Wizard

**CRITICAL: ALWAYS execute Step 0 BEFORE Step 1 (topic research in the research runbook), even when the user provided a topic.** If the user typed `/last30days Mercer Island`, preserve that topic while handling the first-run choice. The wizard may ask for browser-cookie consent, but declining or skipping X must never stop the requested research.

**RESEARCH CONTINUATION OVERRIDE (dominates every optional onboarding step):** topic supplied + user declines X/browser-cookie access inside Auto setup → cookie-free setup, then immediately research with available sources. Skip for now → mark setup complete, immediately research, no setup. Either way skip the ScrapeCreators offer, source-tier prompt, retry prompt, and topic picker until after the findings; do not ask another X question this run. After the findings, report X once as an optional omitted source, no unlock pitch, **then RESUME deferred onboarding in the SAME run: Step 4 ScrapeCreators offer, Step 5 opt-in if a key gets saved.** Deferred is not dropped — `SETUP_COMPLETE=true` is already written, so a later run skips Step 0 and this is the only chance. Picker stays skipped; resume never re-asks X/cookie consent; skip/no answer is never consent.

**You are the conversational driver.** Python setup does only mechanical work (cookie reads, installs, GitHub device auth) as a non-interactive subprocess — it CANNOT prompt. Consent happens HERE: you ask, user answers, you gate each subprocess call on it. Do NOT just run `setup` and report — the silent-onboarding regression.

**First-run detection (silent, no commands, no output to user):**

- `SETUP_COMPLETE=true` in process env, project config (`.claude/last30days.env`), or global config (`~/.config/last30days/.env`), or setup check reports configured credentials → skip Step 0, return to root dispatch/original request (topic: Parse User Intent). Do NOT announce setup is complete.
- Missing `~/.config/last30days/.env` alone is NOT a first run: credentials may live in process env, project config, macOS Keychain (`last30days-<KEY>`), pass(1), or host auth. Detect from key presence/setup status; never dump files or print `.env`/values. `--preflight` is an opt-in inspector (would read/write, ignored project config), not a required step. No marker or credential source → first run.

**Platform split — run exactly ONE branch:**

- **WebSearch and AskUserQuestion available (Claude Code):** **Claude Code Modal Flow**. Preserve its guided welcome → Auto/Manual/Skip → cookie consent → Reddit session (X yes only) → ScrapeCreators offer → source opt-in → first-topic picker flow; do not replace it with silent setup or prose-only onboarding.
- **Neither (OpenClaw, Codex, Cursor, Gemini CLI, raw CLI):** **Non-Modal Prose Flow** — the same work conversationally, without modals. Cursor stays here.
- **Grok Bot** (the GROK BOT HOST RULE in the root SKILL.md): **Grok Bot Prose Flow**. The bot's own X tools come first, any backup key is written only through the engine, and no browser session is read.

## Shared setup procedures

### Cookie consent and the setup run (Modal Auto / Non-Modal)

Resolve recorded consent first: run `"${LAST30DAYS_PYTHON}" "${SKILL_DIR}/scripts/last30days.py" --resolve-browser-consent` with the same environment and working directory you will use for setup. Success + stdout exactly `granted` → run `"${LAST30DAYS_PYTHON}" "${SKILL_DIR}/scripts/last30days.py" setup --use-recorded-browser-consent` same env/cwd. Setup succeeds without printing `not-granted` → skip the cookie question, take the root Reddit session offer route. Otherwise ask, using the branch's exact wording (Modal Flow / prose flow), which covers browser order, existing-selection precedence, names-never-values, Keychain re-prompts, and stopping reads via `BROWSER_CONSENT=false` / `FROM_BROWSER=off`.

- **Yes:** run `"${LAST30DAYS_PYTHON}" "${SKILL_DIR}/scripts/last30days.py" setup --allow-browser-cookies`. The engine saves `BROWSER_CONSENT=true`; do not append a duplicate marker. Then take the root Reddit session offer route and ask its one separate question.
- **No / Skip X:** run `FROM_BROWSER=off "${LAST30DAYS_PYTHON}" "${SKILL_DIR}/scripts/last30days.py" setup`. No cookie reads; CLIs still install, `SETUP_COMPLETE` written, engine saves `BROWSER_CONSENT=false` (later native/CDP/sidecar reads off). Then Reddit session offer route. Topic supplied → research now (`--no-browser-cookies` if Reddit got a no), resume ScrapeCreators offer (+ opt-in if key saved) after findings; picker skipped, never re-ask consent.

**What consented setup records.** Cookies extracted in the prompt's order; unless `FROM_BROWSER` is configured, browsers that supplied complete cookies are saved as a comma-separated `FROM_BROWSER` list (Chromium included; `firefox-wsl` normalized to `firefox`); values never saved. Later runs re-read those sessions (Keychain may re-prompt). `BROWSER_CONSENT=false` / `FROM_BROWSER=off` disables native, CDP, and sidecar reads; later consented setup replaces a saved refusal, but explicit `FROM_BROWSER=off` blocks until changed. `AGENTCOOKIE=off` disables only the sidecar; `on` cannot override refusal.

**CLIs setup installs (every branch, best-effort):** yt-dlp (YouTube); free keyless Digg (`digg-pp-cli` via `@mvanhorn/printing-press-library install digg --cli-only`; active only on the **agent subprocess PATH**, typically `$HOME/.local/bin`; honest off-PATH report; recommend-only if `npx` unavailable; too-old Digg upgraded or upgrade command printed); free keyless arXiv, Techmeme, News RSS, Yahoo Finance. Show what was found/installed and whether each CLI is on PATH (active) or off-PATH (not yet active).

**Extras-host X login (Linux / Mac mini / Darwin agentcookie sink; MacBook and grok-bot SKIP).** After consented setup, `box_chrome_login.py` + live CDP steps in **X on Linux / Mac mini (repair)** (`references/setup-manual-and-repair.md`, open with `muse.read`). Hand sign-in to the user; `BROWSER_CDP_URL=http://127.0.0.1:18800` when Chrome uses 18800; retry setup same consent flag, stop if recorded setup prints `not-granted`. Waiting topic does not defer this.

**macOS browser-data permission remediation.** After consented `setup`, if stderr says `X cookie access was permission denied`, name the browser; if it says `Permission denied reading Cookies.binarycookies`, name Safari. Advise: `Check System Settings > Privacy & Security permissions for your terminal or agent app. Full Disk Access may help, but may not unlock another app's data. You can supply AUTH_TOKEN and CT0 manually or use XAI_API_KEY.` Offer ONE retry only when no research topic is waiting; otherwise continue with available sources.

**Grok CLI: opt-in backup, never a setup recommendation.** Don't check for grok or offer it as primary; a leftover `~/.grok/auth.json` must never steal the X lane. If the user mentions a Grok account, tell them: "You can use the Grok CLI by pinning `LAST30DAYS_X_BACKEND=grok` in your `.env` after running `grok login`. This is opt-in because a leftover grok login should not take over X automatically." Do not call it free — it needs a Grok plan.

### Step 4: ScrapeCreators offer (every first run, unless a waiting topic deferred it)

Explain before asking (plain text, then the branch's modal or yes/no; consent before any browser launch): adds TikTok/Instagram posts and top comments plus YouTube comments; 10,000 free calls (then PAYG, no card or cut; GitHub signup grants more than web), also spent on Reddit search below 5 free items, YouTube search below 3 yt-dlp videos, and transcript rescue (a YouTube backfill can fetch transcripts; a retry can spend again). `LAST30DAYS_REDDIT_SC_MIN_ITEMS=0` / `LAST30DAYS_YT_SC_MIN_ITEMS=0` = empty-only fallback; `LAST30DAYS_REDDIT_BACKEND=scrapecreators` pins Reddit to it. Reddit comments stay free via shreddit.

**GitHub signup, two commands:**
1. `"${LAST30DAYS_PYTHON}" "${SKILL_DIR}/scripts/last30days.py" setup --github-start` in the FOREGROUND (returns ~1-2s, no block-poll; copies code to clipboard, opens browser, prints JSON + `Your GitHub code: XXXX-XXXX`). `already_registered` → "You're already set up - your existing ScrapeCreators key is active", STOP, no poll. Start `error` → show message, offer web.
2. **SHOW THE CODE** in one message: "Enter this code on the GitHub page: **XXXX-XXXX** - it's already on your clipboard, so just paste (Cmd+V) and click Continue." (Clipboard failed → tell them to type it.)
3. `"${LAST30DAYS_PYTHON}" "${SKILL_DIR}/scripts/last30days.py" setup --github-poll` (background, 5-minute timeout, or foreground); parse the **LAST** JSON line:
   - `success` + `"persisted": true` (MASKED `api_key`, never echo): confirm "You're in! 10,000 free calls. TikTok/Instagram, Reddit search below 5, YouTube search below 3, and transcript rescue are active. LAST30DAYS_YT_SC_MIN_ITEMS=0 makes YouTube search empty-only."
   - `success` + `"persisted": false`: do NOT claim active; signup worked, saving failed — add `SCRAPECREATORS_API_KEY=<key>` to `~/.config/last30days/.env` manually (value masked in output; re-run `setup --github` or retrieve at scrapecreators.com).
   - `error`, `message == "Authorized but failed to fetch API key"` (exact; often `"reason": "no_api_key"`): authorized — never say auth failed; GitHub probably already linked. Say: "GitHub authorized, but I couldn't auto-grab your ScrapeCreators key - your GitHub is probably already linked to an account. Get your key at scrapecreators.com and paste it here, or Skip." Accept pasted key (write to `.env`) or web/skip.
   - `error`, message contains `ScrapeCreators profile failed` (or `"reason": "upstream_error"`): authorized — never say auth failed or already linked; server error minting. Say: "GitHub authorized, but ScrapeCreators had a server error minting your key - this is on their side, not yours. Sign up or log in at scrapecreators.com, grab a key there, and paste it, or Skip / retry later." Pasted key or web/skip; don't imply a working linked account.
   - `timeout` / other `error`: "GitHub auth didn't complete - no worries, sign up at scrapecreators.com or try again later," offer web/retry.

One-shot fallback `setup --github` (foreground, chains start+poll; warn a clipboard code is coming). **Web:** `open https://scrapecreators.com`, ask them to paste the key, write `SCRAPECREATORS_API_KEY={key}` to `~/.config/last30days/.env`. **I have a key:** accept, write to `.env`. **Skip:** TikTok/Instagram, paid backfill, transcript rescue off; free sources + Reddit comments work; can set up later by asking.

### Step 5: Source opt-in (only if a ScrapeCreators key was saved, not if skipped)

Comments are the DEFAULT, never an opt-in — no posts-only tier. Default: TikTok + Instagram posts AND top comments (ranked by votes), YouTube comments; Reddit free keyless (backfill below 5), comments free via shreddit. Backfills run regardless of tier (Reddit <5, YouTube <3). Ask which tier (modal or prose):

- **Recommended** — append `INCLUDE_SOURCES=tiktok,instagram,youtube_comments,tiktok_comments,instagram_comments` to `~/.config/last30days/.env` (must include `tiktok,instagram` or they read as excluded). Confirm: "TikTok, Instagram, and top YouTube/TikTok/Instagram comments are on."
- **Everything** — plus Threads/Pinterest; most coverage, most credits. Append `INCLUDE_SOURCES=tiktok,instagram,youtube_comments,tiktok_comments,instagram_comments,threads,pinterest`. Confirm: "Everything's on: posts + comments for TikTok/Instagram/YouTube, plus Threads and Pinterest."

## Claude Code Modal Flow

In order, unless the Override routes a waiting topic to research: welcome-in-modal → setup modal → setup if chosen → ScrapeCreators modal → source opt-in modal → topic picker.

**Step 1 — Welcome** lives INSIDE the Step 2 modal question (Claude Code folds tool output behind "ctrl+o to expand"; the modal is the only always-visible surface). No separate `--welcome`, no welcome before the modal; go to Step 2.

**Step 2 — Welcome + setup choice (one modal).** Call AskUserQuestion with EXACTLY this question and these options, verbatim:

Question:
"Welcome to /last30days! I research any topic across Reddit, X, YouTube, TikTok, Digg, arXiv, Techmeme, HN, Polymarket & more - pulling what people actually said in the last 30 days.

How would you like to set up?"

Options:
- "Auto setup (~30s)" - description: "Scan browser cookies for X + install yt-dlp (YouTube), Digg, arXiv, Techmeme, News RSS, Yahoo Finance. Reddit/HN/Polymarket/GitHub/Web work out of the box. Add TikTok + Instagram after via ScrapeCreators (10k free calls)."
- "Manual setup" - description: "Show me each source and credential to configure by hand."
- "Skip for now" - description: "Just the free no-setup sources: Reddit (with comments), HN, Polymarket, GitHub, Web."

**Step 3 — Run setup based on the choice.**

- **Skip for now:** write `SETUP_COMPLETE=true` + `BROWSER_CONSENT=false` to `~/.config/last30days/.env` (preserve other keys, replace consent marker, create mode `0600` if absent); no `setup` command (Reddit/HN/Polymarket/GitHub/Web need none). Topic supplied → research now, resume Step 4 (+5 if key saved) after findings, Step 6 skipped; else Step 6.
- **Manual setup:** follow the **Manual Setup Guide** in `references/setup-manual-and-repair.md` (open it with `muse.read`; it writes `SETUP_COMPLETE=true` itself), then continue to Step 6.
- **Auto setup:** resolve recorded consent per **Cookie consent and the setup run** above. If that does not settle it, **call AskUserQuestion:**
  Question: "Auto setup installs the free CLIs either way - yt-dlp (YouTube), Digg, arXiv, Techmeme, News RSS, and Yahoo Finance. May I read your browser's x.com cookies for X/Twitter and other logged-in sources now and on later research runs? On macOS I check Chrome and other Chromium browsers first, then Firefox and Safari. On Windows and Linux I use Firefox, with Windows Firefox as a fallback under WSL. Your existing browser selection takes precedence. Setup remembers successful browser names, never cookie values. macOS Keychain may prompt again on later runs; choose Always Allow if you want continuing OS access. You can stop native, CDP, and sidecar reads by setting BROWSER_CONSENT=false or FROM_BROWSER=off in your active configuration. Include X?"
  Options (each with the description shown):
  - "Yes - X cookies + all CLIs" - description: "Read x.com cookies for X/Twitter search AND install yt-dlp (YouTube), Digg, arXiv, Techmeme, News RSS, and Yahoo Finance." → the **Yes** path above, then the Reddit session offer.
  - "Skip X - just the CLIs" - description: "No cookie reads. Still installs yt-dlp (YouTube), Digg, arXiv, Techmeme, News RSS, and Yahoo Finance." → the **No / Skip X** path above (including its waiting-topic resume).
  - "xAI API key for X instead" - description: "Use an api.x.ai key for X search (no cookie read), plus install yt-dlp (YouTube), Digg, arXiv, Techmeme, News RSS, and Yahoo Finance." Ask them to paste it, write `XAI_API_KEY` to `.env`, then run `FROM_BROWSER=off "${LAST30DAYS_PYTHON}" "${SKILL_DIR}/scripts/last30days.py" setup`.

**Step 4 — ScrapeCreators offer modal.** Give the Step 4 explanation as plain text first. Before the modal, run `which gh` via Bash silently; store as gh_available. **Call AskUserQuestion:**
Question: "Want to add TikTok and Instagram? The key also spends credits on Reddit search below 5, YouTube search below 3, and transcript rescue. Set LAST30DAYS_YT_SC_MIN_ITEMS=0 for empty-only YouTube search."
Options:
- "ScrapeCreators via GitHub (recommended - most free calls)" - description: "Opens GitHub - we copy your code to your clipboard automatically, so you just paste it (Cmd+V), ~20-30s. Grants the full 10,000 free calls - more than the web signup." → the two-command GitHub flow above (recommend it over web because it grants more free calls).
- "Open scrapecreators.com (Google sign-in)" → the web option above.
- "I have a key" → accept the key, write to `.env`.
- "Skip for now" → proceed without ScrapeCreators.

**Step 5 — Source opt-in modal** (only if a key was saved). Plain text first: "Your key is set. On by default: TikTok + Instagram (posts AND top comments), and YouTube comments. Reddit search stays on the free keyless path (ScrapeCreators backfills search when it returns fewer than 5 items); Reddit comments stay free via shreddit. Want the widest net?" Then **AskUserQuestion:**
Question: "Which ScrapeCreators sources?"
Options:
- "TikTok + Instagram + all comments (recommended)" → **Recommended** above.
- "Everything (also Threads + Pinterest)" → **Everything** above.

**Step 6 — First-topic picker.** Once `SETUP_COMPLETE=true` is written, **call AskUserQuestion:**
Question: "What do you want to research first?"
Options:
- "Claude Code vs Codex" - tech comparison
- "Sam Altman" - person in the news
- "Warriors Basketball" - sports
- "AI Legal Prompting Techniques" - niche/professional
- "Type my own topic"

If the user picks an example, run research with it. If "Type my own", ask what they want. **If the user already supplied a topic with the command (e.g. `/last30days Mercer Island`), SKIP this picker and use their topic directly.**

**END OF FIRST-RUN WIZARD.** Modal Flow runs ONLY on first run; `SETUP_COMPLETE=true` → skip all of it, straight to research (Parse User Intent).

## Non-Modal Prose Flow and Grok Bot Prose Flow

Both in `references/setup-prose-flows.md` — open with `muse.read` when the split selects one, before asking anything. Non-Modal: `--welcome` verbatim, consent/SC/tier yes-no, completion + project-config rules. Grok Bot: `LAST30DAYS_HOST=grok-bot` every engine shell, no browser session, own X tools first, backup key only via `setup --store-key`, plain `setup`, shared SC steps.

## Manual Setup Guide

Manual setup / hand configuration / repair: open `references/setup-manual-and-repair.md` with `muse.read` before presenting/acting, present as plain text (not blockquoted); its `SETUP_COMPLETE=true` tail is onboarding only.

## Detail Files

- `references/setup-manual-and-repair.md` — Manual Setup Guide, both X repair subsections (Grok Bot; Linux / Mac mini incl. extras-host CDP), all manual source/credential options, `.env` rules. Open with `muse.read` for Manual setup, hand configuration, or any repair/doctor prescription.
- `references/setup-prose-flows.md` — Non-Modal Prose Flow and Grok Bot Prose Flow in full. Open with `muse.read` when the platform split selects either, before asking anything.
