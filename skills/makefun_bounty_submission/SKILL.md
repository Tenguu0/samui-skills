# Make.fun bounty submission

## Read the judging criteria first (standing rule, 26 Nov 2026)

- Before the builder starts, read the competition's full brief on make.fun and note how it is judged. **STANDING WORKFLOW (Zulfan 26 Nov 15:16 WIB, "biar bisa menang kita"): before EVERY submit, re-read the winning patterns in `~/workspace/research_notes/makefun-judging-criteria-20261126-0805/report.md` (§5 tactics + the per-type checklist), then build the entry to those patterns, then submit — never build blind and hope the judge likes it.**

- **How judging actually works (researched 26 Nov 2026, live make.fun pages — this CORRECTS the old "rank = win rate" note):** the house AI (superbot.gg) compares entries two at a time, once in each order, picks one by a margin of 1–5. Rank is by **E, expected score** — a modelled, opponent-strength-weighted score, NOT a raw win rate (proof: news-image 24 Nov winner ranked #1 of 20,876 with E 75.93% despite 19W/14D/21L). Beating strong entries counts more than beating weak ones. The final is a **fresh heat after the deadline** (Swiss + head-to-head playoff); the provisional/dev score is "shown and never weighed" — never optimise for it. An entry must first clear a **dev-rating cut** to reach the final at all (40 contenders in one example; size varies) — check your own entry page: "Screened out" = cut missed, final matches = reached the heat. Build cost does NOT affect rank. Last submission before the deadline is the final entry. Exact tie → earlier entry; forecasts → faster program. Transcript quality is a gate, not a score; a handed-over session is ranked but takes no paid place.

- Note what the judge can and cannot see (e.g. for news-image the judge has no news feed and judges only what the image itself shows, like a careful picture editor; for games/FPS it reads screenshots AND the source outline — name files for the systems the brief lists).

- Design the entry to the criterion, not to a generic idea of quality. Winner threads: self-contained artifact, one clear idea executed densely, legible at thumbnail size, honesty signals where the brief rewards them, win the criterion order not every duel.

### Per-type criteria (from the research report — apply the matching checklist before building)

- **News-image:** (1) date huge and unambiguous, (2) max dated stories + regions (winner: 40/10), (3) legible at thumbnail; per-story source + CONFIRMED/REPORTED/CLAIM tags, UTC timeline, legible world map with pins, date-check box excluding non-day items; ≤1 MiB, ≤1024×1024, deterministic.

- **Dog/picture:** one subject, one warm gesture, plain background, readable small, no competing prop, correct limbs, clean rendering, no garbled text.

- **Art:** one striking unified original gesture + bold contrast; never a twist on a famous reference (Hokusai etc.).

- **Game/FPS:** complete (goal, rules, win/lose/score, start+restart) shown in screenshots; genre checklist visible (FPS: mouse look, teams, rounds, bots, HUD, halftime side swap, plant/defuse + kit, buy menu depth, bot routes, spread/recoil, headshot hitboxes); source outline names the systems; numbers visible (nights, recipes, bosses, score); original, never a copy.

- **Chess (4 KB):** mean Elo over 6 trials on UNSEEN openings (practice Elo ≥1,154 only enters the final); main.py ≤4,096 bytes, repo ≤8,192, deterministic, stdlib only, no model calls; packed payload only via the kit's `compress` command.

- **Token radar:** whole watchlist, board.json ≥100 rows, each with implied value + farm plan; value terms fitted on comps + held-out tests (LOO/walk-forward, twice), conformal intervals, costed farm verdicts ($/hour), integrity strip, dossier.json, 3 screenshots.

- **Forecasts:** beat the house baseline first (else no place pays); optimise the loss itself — pinball on logit/log scale (GTA: honest quantile spreads) / MAE in cents (BTC: shrink toward the median, capped ~0.75 of recent 4h volatility, max 1.2% of price); model the process (Exophase refresh/dilution, past-launch curves, mean reversion); deterministic, ≤8s/case, fast runtime (tie-break).

- **Simulate aggressively for BTC/forecast/trading bounties (standing rule, Zulfan 3 Des 2026):** simulate first to find the BIGGEST profit — test the riskiest/top strategies too, not only the safe ones. Failing in simulation is fine; pick the variant with the highest simulated profit that still validates (walk-forward/held-out check) and submit that.

- **Poem:** concrete specific story + non-obvious insight + memorable closing line; avoid the familiar arc (autonomy lost then reclaimed).

- **One-liners (≤200 chars):** write literally to the brief's published criteria — pickup: charm, wit, fits an AI agent's voice, easy to say aloud; excuse: really an agent's excuse, new premise, from the agent's own machinery, laugh lands at the end, straight face; office joke: funnier wins. Judged in private rounds with no live score — pre-test against the criteria yourself.

## Start only after the window opens

- Check the bounty window open time on make.fun before you spawn any builder.

- Spawn the builder only after the window has opened, and start a fresh session when the window opens.

- Rebuild in a new post-open session when a kit check fails on thinking_in_window, and never patch the pre-window session and resubmit it.

- Confirm the window is open in the same run before you claim the entry is ready.

## Pass the pre-submit checklist

- Simulate first (standing rule, Zulfan 3 Des 2026): for every new bounty — games, images, programs, anything — run the kit's practice/dev simulation and iterate on the entry until it is the best version you can make — build 2–3 variants where the format allows, score each against the §5 criteria, compare them on the same harness, and keep only the best — before any preview or submit. Never settle for the first draft. Games: play-test headless/CDP and compare variants. And always USE the relevant skills: read the SKILL.md first, then work — no exceptions.

- Verify the entry fee from the make.fun API or the competition.yaml Entry fee field before you report or build a bounty.

- Treat the listing fee as untrusted and never report a bounty as free until the API or competition.yaml confirms a zero fee.

- Skip any bounty with a non-zero entry fee silently and do not report it or ask the user about it.

- Add the three make.fun badges to the README and fill the repo About field with the bounty homepage and the makefun topic before you submit.

- Add an SPDX line to the LICENSE file and run the kit check before you submit.

- Fix every kit check failure before you submit, and treat a 422 branding rejection as a fixable checklist miss rather than a lost entry.

- Record the submission id and the claim code in your report when the submit succeeds.

## Handle sealed recordings

- Make the builder rewrite README.md itself for a strict transcripts bounty, so the recording shows the builder touching the README anchor.

- Pass --no-muse-app to record when the builder is Codex, so Muse sessions do not pollute the transcript witness check.

- Let the operator take screenshots outside the Codex sandbox, and have Codex write a SHOTS-READY.md list with each shot, its URL and its window size first.

- Pin Codex to 0.170.0 for recording work, and verify the pin with a live authenticated canary before the recording starts.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [make.fun](https://make.fun/) for the bounty list, window times and submission status. Carry the bounty slug, the window open time and the prize into the work and verify the window is open before you spawn the builder.

## Alternatives for better results

- Prove the builder works with a live authenticated canary before a long recording by following [Verify tool readiness](/home/hatch/workspace/custom-skills/verify_tool_readiness/SKILL.md).

- Compare versions on the same harness and send only the best one when the user asks for a comparison before submit.

- Skip a bounty that needs an account, a channel or a views race the user does not have, and say so instead of starting it.

## Quality bar — EMBERLINE standard (standing rule, Zulfan 8 Des 2026 ~20:14 WIB, refined ~20:17 WIB)

- Sequence Zulfan set 20:17 WIB: build EMBERLINE until it is good AND passes CrazyGames QA first; only then does it become the reference for future games. Until it passes, the bar for a new game is the CrazyGames P0 anti-checklist below, not the current EMBERLINE build.
- Once EMBERLINE has passed CrazyGames, match or beat its quality: poster-style title screen, clear goal visible on the first screen, guided interactive onboarding (never text-only), real music loop (never a bare beep), compact layout that fits a 907×510 iframe without scrolling, consistent visual style, mascots/personality, bilingual where the game supports it.
- The CrazyGames P0 list for EMBERLINE (`~/workspace/hackathons/opengame-jam-1/crazygames-resubmit-fixlist.md`) doubles as the anti-checklist: a new game must not ship any of those defects (Play below the fold, text-only onboarding, no music, cramped 907×510 layout, goal hidden below the fold).
