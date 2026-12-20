# Research query plan and supplements — detail

Open from `research-runbook.md` Step 0.75 when writing the `--plan` JSON (shape, optional-lane backfill, anchors, Polymarket hints), and at Step 2 for supplement query recipes, engine option passthroughs, and the Step 2.5 appendix format.

## Query plan shape

Think about: (1) the user's intent (breaking_news, product, comparison, how_to, opinion, prediction, factual, concept), (2) what subqueries would find the best content across different platforms, (3) what related angles should be searched at lower weight.

```json
{
  "intent": "breaking_news",
  "freshness_mode": "strict_recent",
  "cluster_mode": "story",
  "subqueries": [
    {
      "label": "primary",
      "search_query": "kanye west",
      "ranking_query": "What notable events involving Kanye West happened in the last 30 days?",
      "sources": ["reddit", "x", "hackernews", "youtube", "tiktok", "instagram"],
      "weight": 1.0
    },
    {
      "label": "album",
      "search_query": "kanye west bully album",
      "ranking_query": "How was Kanye West's BULLY album received?",
      "sources": ["youtube", "reddit", "tiktok", "instagram"],
      "weight": 0.8
    },
    {
      "label": "reactions",
      "search_query": "kanye west bully review reaction",
      "ranking_query": "What are the reviews and reactions to Kanye West's BULLY?",
      "sources": ["youtube", "tiktok", "reddit"],
      "weight": 0.6
    }
  ]
}
```

## Plan rules in full

The runbook's Step 0.75 quality rules govern; this section holds the parts too detailed for it.

- Above quick depth, an unnamed optional lane is added to the primary subquery unless it cannot run (Trustpilot when `trustpilot_can_run` is false); exclusions win. To avoid backfilling a lane (digg, arxiv, techmeme, news_rss, bluesky, truthsocial, stocktwits, linkedin, dripstack, devto, v2ex, juejin, telegram, trustpilot, podcasts), omit it from all subqueries and list it in top-level `"omit_sources": ["arxiv"]`. Never omit a user-requested source.
- **X disambiguation:** express your disambiguation intent in `ranking_query` (e.g., "What are people saying about Rome the city in Italy, not AS Roma or Rome Odunze?") — do not phrase-quote `search_query` for X or invent X operators; the engine handles X query compilation internally.
- For collision-prone people, set `"person_identity_anchors"` to bare verified org names (`["Digg"]`); for an org whose first word also names others, its full name (`["Pace Capital"]`; never a descriptor like `Stripe payments`). Evidence must name one. Only the X subject is exempt.
- For Polymarket, set `"polymarket_hints": {"kind": "team", "aliases": ["San Francisco 49ers"], "related": [{"name": "...", "relation": "player"}]}` when you know the subject. `kind`: team, company, person, product, or other; `team` keeps its title odds even when low. `aliases` name the same subject (Formula 1 → "F1", Claude Code → "Claude"). `related`: people or products tied to it right now (`relation` player, person, or product), e.g. the Warriors' stars and current rookie; they count only when leading a race. Unsure who? Check your Step 0.55 WebSearch. At most 5 each.
- **DISAMBIGUATION (mandatory for collision-prone names — the #1 cause of off-topic noise).** Anchor the `search_query` with the disambiguating context you resolved in Step 0.5 / 0.55 — the entity's company, role, or domain — when the topic name (a) is a common word or has non-product meanings ("Loom" = weaving tool, "Tella" = soccer player), OR (b) is a PERSON whose name collides with other public figures or common words. Apply the anchor to **EVERY subquery, not just the primary**, and mirror it in the `ranking_query`. Anchor on a SPECIFIC named entity (a company/product/firm), not a generic domain word. Examples: `"kevin rose digg founder"` not `"kevin rose"` (collides with Kevin Warsh / Leon Rose / Kevin Hart); `"lan xuezhao basis set ventures"` not `"lan xuezhao"` (collides with "Lanzhou" food, cdrama edits); `"trevin chow compound engineering"` not `"trevin chow"` (collides with Trevin Wax / Trevin Brown); `"tella screen recording"` not `"tella"`. The `ranking_query` carries the same anchor: `"ranking_query": "What has Kevin Rose, founder of Digg, been doing in the last 30 days?"`, not a bare `"...Kevin Rose..."`. When the name is globally unambiguous (Kanye West, Nvidia, Peter Steinberger/OpenClaw), no anchor is needed.
- **For comparison queries**, each main-entity subquery should include TOPIC_A's product category: "tella screen recorder review" not just "tella review".

**Available sources (include every active one in the primary subquery):** use the engine's `ACTIVE_SOURCES_LIST`. The normal candidates are reddit, x, youtube, podcasts, tiktok, instagram, hackernews, and polymarket; X remains part of the normal set when active and is simply omitted when unavailable. Optional: bluesky, truthsocial, threads, pinterest, grounding (web search — only if user has Brave/Exa/Serper key), digg (Digg clusters — only if `digg-pp-cli` is on PATH), v2ex (Chinese developer community — only when the user enabled it with `INCLUDE_SOURCES=v2ex`; when the user asks for V2EX or Chinese developer discussion, add `v2ex` to the full `--search` list), juejin (Chinese developer articles — only when the user enabled it with `INCLUDE_SOURCES=juejin`; when the user asks for Juejin/掘金 or Chinese developer articles, add `juejin` to the full `--search` list). `amazon` and `meta_ads` go in `--search`, not the plan (Steps 0.5e / 0.5f).

## Step 2 supplement query recipes

Choose search queries based on QUERY_TYPE:

**RECOMMENDATIONS** ("best X", "top X", "what X should I use"): `best {TOPIC} recommendations`; `{TOPIC} list examples`; `most popular {TOPIC}`. Goal: SPECIFIC NAMES of things, not generic advice.

**NEWS** ("what's happening with X", "X news"): `{TOPIC} news {CURRENT_YEAR}`; `{TOPIC} announcement update`. Goal: current events and recent developments.

**PROMPTING** ("X prompts", "prompting for X"): `{TOPIC} prompts examples {CURRENT_YEAR}`; `{TOPIC} techniques tips`. Goal: prompting techniques and examples to create copy-paste prompts.

**GENERAL** (default): `{TOPIC} {CURRENT_YEAR}`; `{TOPIC} discussion`. Goal: what people are actually saying.

For ALL query types: **USE THE USER'S EXACT TERMINOLOGY** — don't substitute or add tech names based on your knowledge. EXCLUDE reddit.com, x.com, twitter.com (covered by script). INCLUDE: blogs, tutorials, docs, news, GitHub repos.

## Engine options (passed through from the user's command)

- `--days=N` → look back N days instead of 30 (e.g. `--days=7` for weekly roundup). `--lookback-days=N` is the same flag under its explicit name.
- `--as-of=YYYY-MM-DD` → end date for the lookback window; `--days` counts back from this date instead of today.
- `--quick` → faster, fewer sources (8-12 each). (default) → balanced (20-30 each). `--deep` → comprehensive (50-70 Reddit, 40-60 X).
- `--register={default,exec,dev,creator,eli5}` → named audience template for the standard single-topic brief. Pass the flag through to the engine; do not treat its value as topic text. Registers do not apply to JSON, discover, drill, library, or comparison output.
- `--max-results=N`, `--max-per-source=N`, `--max-source-fetches=N` → raise the ranked-pool, per-stream, and per-source fetch caps on high-volume topics where the defaults under-cover (see issue #716).
- `--verify-freshness` / `--no-verify-freshness` → re-check source-grounded claims after research / explicitly disable that check.
- `--synthesis-file=PATH` → Markdown synthesis to embed in `--emit=html` output (HTML-as-deliverable flow).
- `--publish-password=PASS` → shared password for `--publish-html` / `--publish`; prefer `LAST30DAYS_PUBLISH_PASSWORD` in the environment so the secret never appears in process lists.
- `--debug` → HTTP debug logging (troubleshooting only).
- `--store` → persist ranked findings to the SQLite research store.
- `--polymarket-keywords="kw1,kw2"` → disambiguate Polymarket for ambiguous single-token topics ("Warriors" → `nba,gsw,golden-state`).

## Step 2.5 appendix format

Locate the saved raw file via the engine's `[last30days] Saved output to {path}` log line, not a hardcoded path.

- **Single-topic runs:** append to the one Markdown raw file shown by the saved-output log.
- **Comparison runs:** locate the `[last30days] Comparison artifact set: main=...; peers=...` line. For compact/Markdown runs, append the same `## WebSearch Supplemental Results` section to every listed per-entity Markdown raw file, because the comparison synthesis draws from all of them and there is no separate merged Markdown raw file. For HTML/JSON-only artifacts, do not append Markdown text to `.html` or `.json`; keep the appendix in the Markdown raw artifacts from the source run.

Append a `## WebSearch Supplemental Results` section at the end of each target Markdown raw file, one bullet per result in the canonical format:

```
## WebSearch Supplemental Results

- **Flowtivity** (https://example.com/openclaw-vs-paperclip) — Side-by-side OpenClaw vs Paperclip framework comparison; concludes Paperclip solves coordination, OpenClaw solves execution.
- **Rahul Goyal** (https://example.org/hermes-review) — Honest three-way review: start with Hermes for simplicity, OpenClaw for tinkering, Paperclip only if running multiple agents.
- **Eigent** (https://example.net/openclaw-vs-hermes) — Feature-by-feature OpenClaw vs Hermes for founders; Hermes wins on self-improving skills, OpenClaw on ecosystem breadth.
```

Each bullet: `- **{Publisher}** ({url}) — {1-2 sentence excerpt of what you found}`. Publisher is the site name or author; url is the article's verbatim URL, so later readers and runs can link it. Keep each bullet on one line with no sub-bullets.
