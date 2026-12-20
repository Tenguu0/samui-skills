# Trading lab discipline

Distilled 2026-11-13 from the "night shift trading lab" prompt for Claude Code on Fable 5.2 (QuantPilot MCP, AgenKit, QuantScript), analyzed at Zulfan's request. The prompt's tools are real — Fable 5.2 (released 9 Nov 2026), QuantPilot (3Commas, live June 2026, execution Hyperliquid-only), AgenKit (agenkit.xyz, tiny paid kit, ~111 subscribers) — but its discipline is the portable part. Do NOT import the parts that do not transfer: Claude Code does not run 24/7 (no "Sentinel runs 24/7", no self-waking 21:00/23:00/03:00 schedule), a prompt alone does not create a persistent sub-agent crew, QuantPilot cannot execute on Binance/BSC, and the lab assumes real trading capital Zulfan does not have.

Use this skill whenever you evaluate any opportunity: a free mint, a claim, a paid mint, a sale, a new tool or service, or a trading idea. It sits on top of the BSC audit skill and the eligibility gate — it is about how to judge, not what to judge.

## Every number needs a source and a timestamp

- Never invent a price, a fill, a backtest number, a profit, a balance, a supply, or a floor.
- Every figure in a report must come from a live read: an on-chain call (note the block number), a live page (note the time), or a tool result. A stale read is not a source.
- The chain calculates, never you. If the RPC is stale or contradictory, cross-check a second RPC before acting; a single read is not enough when the state looks wrong.
- Label every estimate as an estimate, with the assumption behind it.

## Every candidate gets a WHY THIS COULD FAIL

- Before any recommendation, write one honest failure mode for the candidate, in plain language: "KENAPA INI BISA GAGAL".
- Name the specific way it goes to zero, not a generic risk. A candidate with no failure mode written down has not been evaluated.
- Pick boring and proven over exciting and lucky. A dull candidate with a real market beats a spectacular promise with no market.

## Benchmark test

- Ask: does this beat the boring alternative after costs?
- For a mint or token: does it beat just holding BNB?
- For a strategy: does it beat buy-and-hold after fees?
- If it does not beat the benchmark, say so plainly and do not recommend it. The most likely honest outcome of a strict test is "nothing passes" — report that instead of lowering the bar.

## Four gates, adapted

- Gate 1, in-sample: the claim as documented — what does the official source actually promise, with a date or a live mechanism?
- Gate 2, permutation: would the conclusion survive if one assumption changed? If a single lucky value carries the whole case, it fails.
- Gate 3, walk-forward: does it hold on fresh data? Re-check live at decision time; a result from hours ago is not fresh evidence.
- Gate 4, no reuse: never use out-of-sample data to pick winners. One past win does not justify a new decision, and a past rejection is provisional, not final — re-check when asked.

## Label the regime before acting

- Name the regime first: for markets, bullish / flat / bearish (price vs a rising or falling 200 EMA; ADX under 20 is flat). For mints: free pool open or exhausted, token launched or unlaunched, market live or dead.
- Switch only after the regime holds — never on one candle, never on one read. A single contradictory read means verify, not act.
- Act only inside the regime the candidate belongs to. Do not chase a trend signal in a flat regime or a mean-reversion signal in a trend.

## Kill switches, defined before acting

- Define the stop conditions before the action, not after it fails: the BNB gas floor (0.003), three consecutive failures, a stale feed, a reverted simulation.
- Stop immediately when a kill switch trips. A stopped run is not a failed run.
- Every on-chain action gets a pre-action review: preview, simulate, verify chain / recipient / amount / approval / contract, then execute. No broadcast without a clean preview.
- Nothing changes without the user's explicit approval for paid mints, sales, approvals, and anything that moves money. Real money waits for his go-ahead.

## Report honestly, on a cadence

- Morning brief style: today's regime, what changed, what went wrong, and up to three fixes. No more.
- Weekly review style: champions vs challengers, paper results vs backtest, which edges are fading, and what failed — with the failure sent back for re-testing, not hidden.
- When a balance changes unexpectedly, check the source and report it promptly. A silent balance change is a bug, not a detail.
