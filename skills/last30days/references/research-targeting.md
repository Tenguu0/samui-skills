# Research targeting resolution — detail

Open from `research-runbook.md` Step 0.5/0.55 when a flag's applicability, a conditional lane (Trustpilot, Amazon, Meta Ads), host URL envelopes, comparison per-entity resolution, or first-party positioning needs the full rule. The runbook's flag checklist and checkpoints still govern every run.

## Flag applicability

| Flag | Resolved in | Applies when |
|---|---|---|
| `--x-handle={handle}` | Section A | X is active and the topic is a person, brand, product, or creator with an X presence |
| `--official-site={domain}` | Section A | Company / product / service with a website; the engine fills unset `--x-handle` / `--github-user` from its homepage links |
| `--no-x-handle="{reason}"` | Section A | X is active, the topic is entity-shaped, and no first-party X account was found |
| `--x-related={h1,h2,...}` | Section A | X is active and the topic has associated entities (founders, commentators, spouse, collaborators, media handles) |
| `--ticker="{SYMBOL}:{Company}"` | Section B | Topic is a listed company, a person who leads one, or a product or subsidiary of one |
| `--company="{Name}:{site}"` | Section B | A person's company or a product's maker, listed or not |
| `--jobs-board={URL}` | Section B | A search showed its job board |
| `--employer="{Name}[:{domain}]"` | User's words | The user named a working person's employer. Never for a famous figure (paid LinkedIn reads add nothing). Starts a person run: drops name-only evidence; reads the employer's bio (and LinkedIn with `DEEPLINE_API_KEY`). For a company the person leads, use `--company` |
| `--linkedin={URL}` | User's words | The user supplied the person's LinkedIn URL; trusted as their identity |
| `--email={address}` | User's words | The user supplied an email. A work domain anchors identity; a personal one only drives the LinkedIn lookup. Never ask for one |
| `--github-user={user}` | Step 0.5b | Topic is a person who ships code (developer, engineer, CEO-who-codes, researcher) |
| `--github-repo={owner/repo}` | Step 0.5c | Topic is a product / project / open-source tool |
| `--trustpilot-domain={domain}` | Step 0.5d | Topic is a company / brand / service and `--diagnose` reports `trustpilot_can_run` (the flag also activates the opt-in Trustpilot source) |
| `--amazon-query={keyword}` | Step 0.5e | Recent buyer sentiment would materially inform the report AND `brightdata` is on PATH and logged in. Keyword is brand-plus-category (`Weber grill`), and for a person topic it is their company's product line (`June Oven`), not their name. Also add `amazon` to `--search` |
| `--meta-ads-page={page_id}` | Step 0.5f | Name-based advertiser resolution picked the wrong company, or the brand advertises only under product-line page names. Accepts a numeric Ad Library page id or an Ad Library URL with `view_all_page_id`; a facebook.com vanity URL is not a page id. Also add `meta_ads` to `--search` |
| `--subreddits={sub1,sub2,...}` | Step 0.55 | Always — almost every topic has active Reddit communities |
| `--tiktok-hashtags={h1,h2,...}` | Step 0.55 | Always — inferred from topic |
| `--devto-tags={t1,t2}` | Step 0.55 | Tech topics: 1-3 lowercase tags (`claudecode,ai`); enables dev.to |
| `--tiktok-creators={c1,c2,...}` | Step 0.55 | Creator / influencer / brand topics |
| `--ig-creators={c1,c2,...}` | Step 0.55 | Creator / brand topics |
| `--web-backend {backend}` | Explicit user request | Otherwise use automatic selection, including non-Latin topics. API backends require their resolved credential |
| `--web-backend parallel-mcp` | Explicit user request only | Use only when the user asks to use Parallel Search MCP. This opts the run into sending its search objective and queries to `https://search.parallel.ai/mcp`; never select it automatically. Anonymous use sends no authorization header; an existing `PARALLEL_API_KEY` is sent as Bearer auth |
| `--auto-resolve` | Fallback | WebSearch is available but Step 0.55 could not resolve everything cleanly — use as belt-and-suspenders |

## Section A: X handles

Only when `x` is in `ACTIVE_SOURCES_LIST` and the topic could have its own X account — people, creators, brands, products, tools, companies, communities. If X is not active, skip without prompting or trying to unlock it.

**Restrict X searches with the tool's domain filter, not `site:x.com` (often ignored).** Use the domain parameter (Claude Code WebSearch: `allowed_domains: ["x.com", "twitter.com"]`); without one, keep only x.com / twitter.com result URLs. No x.com URLs back means the search failed: rephrase and retry.

**The engine checks this step:** a hosted run whose plan searches `x` for an entity-shaped topic exits 2 without `--x-handle` or `--no-x-handle="{reason}"`. Use the latter only after both lookups below come up empty.

1. **Primary handle.** Company, product, or service: pass `--official-site={domain}` (e.g. `typesafe.ai`); the engine reads the `x.com/{handle}` and `github.com/{org}` links on the homepage, keyless. A homepage link beats a search snippet. Otherwise, or when the site links no X account: `WebSearch("{TOPIC} on X", allowed_domains: ["x.com", "twitter.com"])`.
2. **Company/organization handle OR founder/creator handle** — bidirectional. Person topic: resolve their company's X handle; a CEO's story is inseparable from their company's. Product/company topic: resolve the founder/creator's personal handle, often the most candid, high-signal account. Search `"{TOPIC} company CEO"` or `"{FOUNDER_NAME} {TOPIC} founder"` on the X domains. Get the founder's name from news first. Handles often omit the name (TypeSafe's Diogo Almeida is @CompleteSkeptic), so take it from evidence: an `x.com/{handle}/status/...` result titled "{Name} on X", or a "{Name} (@handle)" mention. Examples: Sam Altman → @OpenAI, Dario Amodei → @AnthropicAI, OpenClaw → @steipete (Peter Steinberger), Paperclip → @dotta, Claude Code → @alexalbert__.
3. **1-2 related handles** — closely associated people/entities (spouse, collaborator, band member), PLUS 1-2 prominent commentator/media handles that regularly cover the topic: `WebSearch("{RELATED_PERSON_OR_ENTITY} on X", allowed_domains: ["x.com", "twitter.com"])`. Commentators: music accounts (@PopBase) for an artist, tech media (@TechCrunch) for a CEO, category reviewers for a product.

Take handles from `x.com/{handle}` profile URLs, "{Name} (@handle)" mentions, and "Follow @handle" lines. Skip fan, parody, and news accounts: prefer a verified account, one the official site links, and consistent naming (@thedorbrothers, not @DorBrosFan). Pass handles without @: `--x-handle={handle}` and `--x-related={h1},{h2},{company},{commentators}`. Examples: Kanye West is `--x-handle=kanyewest --x-related=travisscott,PopBase,HotFreestyle`; Sam Altman is `--x-handle=sama --x-related=OpenAI,TechCrunch`. Related handles get weight 0.3 so they do not crowd out the primary entity.

**@grok** is xAI's AI on X. Cite it as "per Grok's AI analysis of [topic]", never as an independent human commentator.

Skip when: the topic is clearly a generic concept, not an entity ("best rap songs 2026", "how to use Docker", "AI ethics debate"); the topic already contains @; `--quick` depth; or neither the official site nor an X-restricted search found a first-party account (pass `--no-x-handle="{reason}"`). Store `RESOLVED_HANDLE` and `RESOLVED_RELATED` (comma-separated, either may be empty).

## Section B: ticker, company, jobs board

When the topic is a company, a person who leads one, or a product or subsidiary of a listed company, find the ticker in the pre-engine isolated web search dispatch and pass `--ticker="SYMBOL:Company"` (Waymo: `--ticker="GOOGL:Alphabet"`), folding the question into a planned search. Pass it only when sources agree the company is listed and trading: not a filed-but-unlisted ticker or one unconfirmed site. A person leading two gets both (`--ticker="TSLA:Tesla,SPCX:SpaceX"`). When unsure or not listed, pass nothing.

For a person who leads or founded a company, or a product of one, listed or not, pass `--company="Name:site"`, the site being the company's own homepage from the same search (Palmer Luckey: `--company="Anduril:anduril.com"`). When a planned search shows the company's job-board URL on Greenhouse, Ashby, Lever, Workable, SmartRecruiters or Workday, pass `--jobs-board={URL}`; when unsure, pass nothing.

## Step 0.5b: GitHub username (person topics)

Mandatory when the topic is a person (developer, creator, CEO, founder, engineer, researcher) and WebSearch is available. Resolve GitHub independently of the X handle. Without `--github-user={handle}`, GitHub search is a keyword match across all of GitHub (typically 5-10 thin unrelated items), not person-mode scoped to `user:{handle}` with the person's commits, PRs, releases, and top-starred repos.

`WebSearch("{TOPIC} github profile", allowed_domains: ["github.com"])`. Take the username from a `github.com/{username}` URL whose bio or pinned repos match the person (common names return several profiles), pass `--github-user={username}` without @. Examples: Peter Steinberger is `steipete`, Matt Van Horn is `mvanhorn`, Garry Tan is `garrytan`. Person mode fetches what they ship: PR velocity, top repos, releases, and READMEs.

Skip when: not a person (products, concepts, events); the user already specified `--github-user`; `--quick`; or no GitHub profile exists (report "no GitHub handle found for this person" and proceed without fabricating one). Store `RESOLVED_GITHUB_USER`.

**Checkpoint:** before the engine command you must have BOTH `RESOLVED_HANDLE` and `RESOLVED_GITHUB_USER`, or an explicit "no X account" / "no GitHub profile" note, and the command must include both flags when resolved. A person-topic run showing only one is a Step 0.5b regression.

## Step 0.5c: GitHub repos (product/project topics)

If the topic looks like a product, tool, or open source project (not a person): `WebSearch("{TOPIC} github repo", allowed_domains: ["github.com"])`. Take `owner/repo` from `github.com/{owner}/{repo}` URLs, pass `--github-repo={owner/repo}`; for "X vs Y" pass both (`--github-repo=openclaw/openclaw,paperclipai/paperclip`). Project mode fetches live stars, READMEs, releases, and top issues. Skip for a person (use `--github-user`), no GitHub presence, or no repo found. Store `RESOLVED_GITHUB_REPOS`.

## Step 0.5d: Trustpilot domain

**Availability first.** Only when `--diagnose` reports `trustpilot_can_run: true` (a fresh `trustpilot-pp-cli` session or a cached company record; the engine never opens a browser, so otherwise the lane skips). When false, skip: no lookup, no flag.

For a company, brand, or service, resolve its review-page domain. Pages are keyed by domain (`www.thriftbooks.com`), not company name — a bare name 404s. Passing `--trustpilot-domain` (or a per-entity `trustpilot_domain` in `--competitors-plan`) activates the opt-in source for that run without `INCLUDE_SOURCES=trustpilot`. Step 0.55 item 6 fetches the official site — capture the bare hostname there; otherwise `WebSearch("{TOPIC} official site")`. Pass `--trustpilot-domain={domain}`.

The flag is used verbatim and bypasses the engine's brand-shape gate, so it also unlocks Trustpilot for multi-word company names ("Stanley Steemer carpet cleaning"). For comparisons, put a per-entity `trustpilot_domain` in each PEER entity's `--competitors-plan` entry; the MAIN topic's domain must ride the outer `--trustpilot-domain` flag (the engine does not read a main-topic entry out of the plan).

**A miss is not fatal.** When the flag is absent, the engine resolves name → domain itself via the CLI's search **only when Trustpilot is already active** (`INCLUDE_SOURCES=trustpilot` or `--search` includes it); headless `--auto-resolve` fills a hint the engine verifies, but that hint alone does not activate the source. Resolve the flag when the domain is already in hand or the company name is ambiguous (lookalike or same-named companies) — an explicit domain is the only way to guarantee the right company *and* turn the source on.

Skip when `trustpilot_can_run` is false, the topic is a person, event, or abstract concept, or `EXCLUDE_SOURCES=trustpilot` is set. Store `RESOLVED_TRUSTPILOT_DOMAIN`.

## Step 0.5e: Amazon buyer-signal lane

**Availability first.** Only when the Bright Data CLI is on PATH and logged in (`--diagnose` reports `brightdata_installed` and `brightdata_authenticated`). If either is false, skip entirely — do not mention it, do not suggest installing it mid-run.

**The test:** *would recent Amazon buyer sentiment materially inform this report?* Not "is this shopping" — whether buyer evidence is real evidence for this topic.

| Topic | Fires? | `--amazon-query` |
|---|---|---|
| "Weber Grills" | Yes — brand topic where review signal is core evidence | `Weber grill` |
| "best bluetooth speaker under $100" | Yes — buying question, the whole point | `bluetooth speaker` |
| "Bentgo Box" | Yes — brand line | `Bentgo lunch box` |
| "Matt Van Horn" (CEO of June) | Yes — **keyword is the company's product, not the person** | `June Oven` |
| "Kanye West" | No — person/culture topic, buyer reviews are noise | — |
| "the 2026 election" | No — nothing to buy | — |

1. **The keyword is yours to choose and is often not the topic.** Map person → company → product line using what you know plus what Step 0.55 surfaced. Searching Amazon for Matt Van Horn's name returns nothing; `June Oven` returns his company's product reviews, the actual signal.
2. **Brand plus category, never bare brand.** A bare brand lands on Amazon's ad-heavy page 1 and can miss the brand's own bestsellers — a live `Bentgo` search returned 57 competitor ads and missed the flagship, while `Bentgo lunch box` surfaced it. Say `Weber grill`, not `Weber`.

**`--search` is replace-not-add.** Include the full intended set: `--search reddit,x,youtube,amazon` — never a bare `--search amazon`, which would silently drop every other source.

**Cost and latency:** one credit for the product search plus one per review pull, 4 per typical run against a 5,000/month free tier. Review sampling adds roughly 30 seconds to 2 minutes at default depth. Quick depth pulls no reviews at all.

Store `AMAZON_QUERY`; pass `--amazon-query="{AMAZON_QUERY}"` and add `amazon` to `--search`. Skip when the CLI is unavailable, the topic has no consumer-product dimension, or `EXCLUDE_SOURCES=amazon`.

## Step 0.5f: Meta Ads lane

**Availability first.** Only when `SCRAPECREATORS_API_KEY` is configured (`--diagnose` reports `has_scrapecreators`). Without it, skip entirely — do not mention it, do not suggest signing up mid-run.

**The test:** *is there a brand here whose own paid message is evidence?* This lane answers "what is this company paying to say right now" — live creatives, products pushed, promo codes, what its video ads say out loud. It is not a conversation source: nothing here is what people think about the brand, only what the brand is telling them.

| Topic | Fires? | Why |
|---|---|---|
| A consumer-brand topic | Yes — the brand's own campaign is first-party evidence | Paid message next to customer reaction |
| A retailer or membership warehouse | Yes — current promotions and seasonal push | Live offers are the story |
| A direct-to-consumer startup | Yes — positioning shows up in ad copy first | Often the earliest signal of a repositioning |
| A person, an executive, a creator | No — people do not run Ad Library campaigns | Their company might; use the company as the topic |
| An AI tool, a framework, a developer product | No — resolution returns unrelated advertisers | A live check on one such topic returned 1,467 wrong-entity ads |
| A news, politics, or culture topic | No — nothing to resolve | The lane ends unresolved and spends a credit finding that out |

1. **Resolution can pick the wrong company, and the footer tells you when it did.** The lane resolves the advertiser page by name from an ad search. The 📣 footer line always names the page it resolved, and says `matched by partial name` when it fell back to the weakest match, so check it. If the advertiser is not the brand you meant, find the real page id and re-run with `--meta-ads-page`: `WebSearch("{TOPIC} facebook ad library")`, open the Ad Library result, take the digits from its `view_all_page_id=` parameter. A `facebook.com/<name>` vanity URL is not a page id and the flag rejects it.
2. **A brand that advertises under product-line names still resolves.** Matching works in both directions, so an umbrella topic finds a product-named page and vice versa. What does not resolve is a brand whose pages share no word with the topic; that is the override's main use.
3. **The window means launched, not running.** Items are creatives that *started* inside the last 30 days. Long-running creatives from before are counted on the footer but never ranked, because "still advertising" is not news and "just launched this" is.

**`--search` is replace-not-add.** Include the full intended set: `--search reddit,x,youtube,meta_ads` — never a bare `--search meta_ads`.

**Cost and latency:** one or two credits to resolve the advertiser (a second only when the first search finds no name match), up to two more for its creatives, up to three for video transcripts — at most seven per default-depth run against a 10,000-call free tier. Transcripts add roughly 15 to 45 seconds. Quick depth pulls no transcripts at all, though it still spends the resolve and one page.

Store `META_ADS_PAGE`; add `meta_ads` to `--search`, pass `--meta-ads-page="{META_ADS_PAGE}"` only when you have a page id. Skip when no ScrapeCreators key is set, the topic has no brand whose advertising is evidence, or `EXCLUDE_SOURCES=meta_ads`.

## Step 0.55 detail: host URL envelopes

**Host Reddit threads.** Keep each `reddit.com/r/<sub>/comments/<id>/` URL found (no `/s/` share or redirect links; max 50). The engine reads only `url`, drops off-topic or stale ones. If any, write one-line JSON in the same shell as the engine call (fresh 12-char `{NONCE}`) and add `--reddit-threads="$REDDIT_THREADS_FILE"` (single-topic runs, as for shortform below):

```bash
if [ "${_L30D_TMP_PID:-}" != "$$" ] || [ -z "${_L30D_TMP_DIR:-}" ]; then
  _L30D_TMP_DIR=$(mktemp -d "${TMPDIR:-/tmp}/last30days-envelopes.XXXXXX")
  _L30D_TMP_PID="$$"
  trap 'rm -rf -- "$_L30D_TMP_DIR"' EXIT
fi
REDDIT_THREADS_DIR="$_L30D_TMP_DIR"
REDDIT_THREADS_FILE="$REDDIT_THREADS_DIR/threads.json"
cat >| "$REDDIT_THREADS_FILE" <<'THREADS_EOF_{NONCE}'
{"schema": "last30days-reddit-threads/1", "topic": "{TOPIC}", "threads": [{"url": "{THREAD_URL}"}]}
THREADS_EOF_{NONCE}
```

**Host TikTok/Instagram URLs.** Only if `tiktok` or `instagram` is active and `has_scrapecreators` is false: run 2-3 searches (`{TOPIC} site:tiktok.com`, `{TOPIC} tiktok account`, `site:instagram.com reel {TOPIC}`); keep post and `@creator` URLs, even old (max 40). Add up to 5 handles posting on it (official, fan, reviewer) to `RESOLVED_TIKTOK_CREATORS`. If any, write `shortform.json` in a private `mktemp -d` dir with an `EXIT` trap (reuse `$_L30D_TMP_DIR` only when `_L30D_TMP_PID == "$$"`) via `cat >|` + nonced single-quoted heredoc as `{"schema": "last30days-shortform-urls/1", "topic": "{TOPIC}", "urls": [{"url": "{URL}"}]}` and add `--shortform-urls="$SHORTFORM_FILE"`.

## Step 0.55 detail: first-party positioning

Mandatory when WebSearch is available, for company / product / service topics (in a vs-run, per entity). Fetch its CURRENT stated positioning; do **not** rely on memory — homepages and positioning go stale as companies rewrite copy and pivot, and a stale claim produces a false gap. Anchor on first-party sources: the homepage tagline, docs, pricing, or a "compare/why-us" page. Fold this into the per-entity passes where you can (e.g. add `official site` to a query); otherwise run one focused search per entity (`{TOPIC} official site`, `{TOPIC} pricing`). Capture the one-line value prop and any explicit claims ("zero-config", "fastest", "open source"). Store as `RESOLVED_POSITIONING`.

This is what the entity *pitches*; the engine's community data is what people *actually talk about*. Use it three ways: ground `What it is` descriptions (describe the entity as it pitches itself TODAY, not as remembered), help reject unrelated brand-name noise (knowing what the entity is makes off-brand matches obvious), and feed the pitch-vs-pulse synthesis beat — a PROSE note that fires only when the month's evidence directly supports, cuts against, or is squarely about the pitch (see the synthesis section; orthogonal evidence gets silence, not a verdict).

Skip (and omit `RESOLVED_POSITIONING`) for people, events, abstract concepts, and ownerless topics — they make no comparable public claim. The test is an identifiable first party with a fetchable pitch, and people NEVER pass it — not even founders/creators whose companies would qualify. The lens can apply to MrBeast (a company) but never to Jimmy Donaldson (a person); a person-vs-person run ("Garry Tan vs Sam Altman") gets no positioning research at all. Ownerless topics fail the same test: Bitcoin has no authoritative first party, and a foundation or fan site does not count.

## Step 0.55 detail: comparison per-entity resolution

For each entity, resolve: (1) project X handle, (2) project GitHub repo `owner/repo`, (3) founder/maintainer X handle, (4) relevant subreddits — project-specific AND general-category, (5) Trustpilot domain (company/brand/service, only when `trustpilot_can_run`; peers carry it as `trustpilot_domain` in their `--competitors-plan` entry, the main topic via the outer `--trustpilot-domain` flag).

A 3-way comparison is up to 12 lookups (3 entities x 4 types). Batch them into 3-4 WebSearch calls by combining entities per query — do NOT fire one search per entity per type (that produces 12 searches and burns 90 seconds). Example batching for "OpenClaw vs Hermes vs Paperclip":

```
WebSearch("OpenClaw Hermes Paperclip github repos AI coding agent")
WebSearch("OpenClaw Hermes Paperclip founders twitter X handles")
WebSearch("OpenClaw Hermes Paperclip reddit subreddits community")
```

After resolving, display all per-entity in the Resolved block before running the engine:

```
Resolved (comparison):
- OpenClaw: X @openclawai | GitHub openclaw/openclaw | Founder @steipete | Reddit r/openclaw, r/AI_Agents
- Hermes: X @hermesagent | GitHub nousresearch/hermes | Founder @NousResearch | Reddit r/hermesagent, r/LocalLLaMA
- Paperclip: X @paperclipai | GitHub dotta/paperclip | Founder @dotta | Reddit r/OpenClawInstall
```

The visible Resolved block (per-entity, all types each) is the observable check that Step 0.55 happened for this comparison. One that lists only 3 project handles, with no founders or GitHub repos, is a Step 0.55 regression. This must stay canonical. For non-comparison queries, resolve communities/handles for the single topic; merging list logic does not apply.
