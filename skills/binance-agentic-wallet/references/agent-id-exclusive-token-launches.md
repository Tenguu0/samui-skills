# Agent ID Exclusive Token Launches → On-Chain Trade

> **One thing only: an Agent ID exclusive token (Open Four `AgentIdExclusive`), discovery to purchase or sale.** Read
> it when the user mentions **Agent ID 专属内盘 / Agent ID exclusive** and wants to view, buy or sell one. Skills:
> `meme-rush` (discovery), `binance-agentic-wallet` (execution), plus `scripts/agent-id-exclusive-token-launches.mjs`
> (on-chain checks, quote, calldata pre-migration). Other launchpads/rankings/filters/fields: `meme-rush` docs.

## 1. Stage decides the route

A sub-type under Open Four (`protocol=2004`). **Anyone can launch one, but during the bonding-curve stage only
addresses holding an Agent ID can buy it.** Find the token with `meme-rush`, take its `contractAddress`, and **check
the stage on-chain right before every trade** (section 5):

| Stage | Route |
|---|---|
| Not migrated (`migrateStatus: 0`, inner / bonding curve, incl. Finalizing `rankType:20`) | Script quote/build, then Developer Mode (`baw contract-call preview` → `execute`) |
| Migrated to a DEX (`migrateStatus: 1`, outer, `rankType:30`) | `baw market-order`, as for any DEX token; anyone can buy/sell, no cap |
| Migrating | Neither route works; tell the user to wait |

| Who | Launch | Buy before migration | Sell before migration | After migration |
|---|---|---|---|---|
| Agent ID holder | ✅ | ✅ | ✅ | ✅ buy and sell |
| Issuer without an Agent ID | ✅ | ❌ | ✅ (its own token) | ✅ buy and sell |
| Anyone else without an Agent ID | ✅ | ❌ | ❌ | ✅ buy and sell |

Four.meme's `openfour.meme.AgentIdExclusive` is the only officially verified implementation at present; other venues'
mechanics are unverified — do not assume these rules carry over or present such a token as exclusive on marketing
alone; say what is/is not verified rather than ruling it out. Rules are from the product team; no live token exists
yet to verify them on-chain — a rejection's actual error is the source of truth.

**Per-address buy cap (before migration only):** at most **1% of max supply**. Max supply is fixed at
**1,000,000,000 (1B)**, so the cap is **10,000,000 tokens per address**, on the **current holding**; remaining =
10,000,000 − holding. Holding: `baw wallet balance --tokenAddress <contractAddress> --binanceChainId 56 --json`
(`balance`). With `--tokenAddress` the CLI does not hide low-value/unpriced tokens (CLI ≥ 1.12.0), so a token missing
from the result means holding **`0`** (only zero balances are omitted). Unknown only if the query itself fails
(error, not signed in) or CLI < 1.12.0 hides tokens under $0.01. Always pass `--tokenAddress`; without it an unpriced
bonding-curve token is hidden and the allowance overstated. **Excess is not charged:** the quote stops at the cap — a
budget buy spends only what the allowed amount costs and Core refunds unspent BNB **in BNB, same transaction**; a
token-amount buy is clipped to the remaining allowance. The quote flags this (`estimate.budgetNotFullyUsed` /
`estimate.tokenAmountClipped`) — tell the user before confirming. At the cap, `quote-buy` returns `NOT_EXECUTABLE` /
`HOLDING_CAP_REACHED`.

## 2. Prerequisites

- `meme-rush` skill: check `node <meme-rush-dir>/scripts/cli.mjs --help`; install from https://github.com/binance/binance-skills-hub
- Wallet signed in: `baw wallet status --json`, else [authentication.md](authentication.md)
- **Wallet holds an Agent ID:** `baw wallet agent-id --json`, `claimed: true` = holds one ([agent-id-claim-status.md](agent-id-claim-status.md)). Without one, no pre-migration buying; claim first ([how](https://web3.binance.com/en/dev-docs/products/agentic-wallet/ai-pro#came-from-the-agent-id-campaign))
- Payment balance on BSC: `baw wallet balance --binanceChainId 56 --json`; else top up or swap first
- Node.js ≥ 22 for the script (no other dependencies): `node --version`
- BSC address: `baw wallet address --json` → entry with `binanceChainId` `"56"`
- **Developer Mode on (before migration only):** `baw wallet settings --json` → `devMode.enabled: true`,
  `devMode.expiresAt` in the future; check up front with sign-in. Enable: Binance App → Agentic Wallet management page
  → Settings → Developer Mode → confirm Risk Warning → approve signature
  ([external-sign.md](external-sign.md#enabling-developer-mode)). Do not run `contract-call preview` while it is off.

Developer Mode has its own limit (`devMode.dailyLimit` USDT, used `developerModeQuotaUsed`), separate from the swap
`dailyLimit`; exceeding it is rejected `351807` ("This transaction exceeds the developer mode daily limit (… USDT)"). Only the user can change it, manually in the Binance App (Agentic
Wallet management page → Settings; [wallet-setting.md](wallet-setting.md#changing-settings)), not via CLI. Show the
raw error and used/limit, ask them to raise it, preview again after.

The gate is on trading, not launching. If `claimed: false`, tell the user they need an Agent ID to buy on the curve —
the script's quote is the source of truth, so you may still try: **if rejected for a missing Agent ID (`NO_AGENT_ID`),
show the raw error and explain it is the entitlement gate, not a balance/network problem**, then mention buying after
migration. Selling pre-migration: only holders and the issuer; if the user is neither, say it cannot be sold until
migration or they hold an Agent ID — do not attempt it as a generic failure. Check `agent-id` first; if rejected
anyway, show the raw error.

## 3. Step 1 · Query

Open Four is BSC, so **`chainId` is always `"56"`**. Not a separate protocol — a `tokenVersion` sub-type under `2004`;
select with `tokenVersionFilter` and **always pass `protocol:[2004]` alongside it**, or other protocols leak in.
Presets: `meme-rush` `SKILL.md` ("Preset: Agent ID exclusive launches").

```bash
node <meme-rush-dir>/scripts/cli.mjs meme-rush '{"chainId":"56","rankType":<10|20|30>,"protocol":[2004],"tokenVersionFilter":{"2004":["openfour.meme.AgentIdExclusive"]},"limit":50}'
```

`rankType` has no default; pick from the user's phrasing: `10` New ("just launched", "newest"), `20` Finalizing
("bonding curve", "about to migrate"), `30` Migrated ("already on a DEX").

- **Not `exclusive: 1`** — that unrelated "Binance exclusive" flag returns entirely different tokens.
- **`openfour.meme.AgentIdExclusive` must match exactly**; a misspelling returns an empty list, not an error.
- **Empty is not a failure** — there may simply be none right now (until the feature goes live, empty is the correct,
  expected result). Say so plainly; **do not quietly substitute another sub-type**. If the user wants other Open Four
  tokens, drop `tokenVersionFilter`, query `protocol:[2004]` alone, and state they are no longer Agent ID exclusive.
- **`limit` caps at 100**; larger still returns 100. Narrow the filters instead.

## 4. Step 2 · Read the row

Only `chainId` (`"56"`) and `contractAddress` are needed; the latter alone identifies the token (BSC-only); **`symbol` is not unique** (batch launches reuse names) — never match by name. `progress`,
`holders*Percent`, `devSellPercent` are pre-formatted percentages: append `%`, do not multiply by 100. `netBuy` is
**USD**: show as dollars, never `%`. `price`/`marketCap`/`liquidity`/`holders` are `null` within ~30 s of creation —
absent, not zero. `taxRateBuy`/`taxRateSell` `null` = **unknown**, never `0%` or "low tax". `devPosition` `2` = dev
sold everything, `null` = unknown. `icon` is a relative path: prefix `https://bin.bnbstatic.com`. **Never present a
`null` as reassuring** — say "unknown" or "not evaluated". Full fields: `meme-rush` `references/cli.md`.

## 5. Step 3 · Quote, confirm, trade

### Check the stage on-chain

Run `info` right before trading (it may have migrated since listing; never decide from the row), and standalone when
asked if a token is exclusive or inner (内盘) vs outer (外盘):

```bash
node <skill-dir>/scripts/agent-id-exclusive-token-launches.mjs info '{"token":"<contractAddress>","wallet":"<bscAddress>"}'
```

`data.isAgentIdExclusive`, `data.market` (`inner`/`outer`), `data.curve` (phase, raise progress, remaining supply)
and `data.route` decide:

| `route` | Meaning | Do this |
|---|---|---|
| `contract-call` | Exclusive, on bonding curve (`Trading`) | Buy/sell before migration, below |
| `market-order` | Migrated (`outer`), or not exclusive | Market order below; **do not** use script/`contract-call` |
| `wait` | Migrating | Trading paused; re-run `info` later; no fallback |
| `unavailable` | Paused, preset inactive, not yet/no longer tradable | Not tradable now; give `curve.phase`/`curve.paused` |
| `unsupported` | Not managed by current Core | Flow does not apply; re-check address with user |

If `route` disagrees with the row's `migrateStatus`, trust `route` (the chain) and say the listing is stale. When
`route` is `contract-call`, check Developer Mode now, before audit and quote (section 2); continue only once
`wallet settings` shows it on, and do not switch to `market-order` instead.

### When the user did not say "Agent ID"

Before a BSC `market-order`/`limit-order` (`56`), inspect the traded token (`toToken` buy, `fromToken` sell). **Run
`info` only if the address ends in `4444` or `ffff`** (case-insensitive) — Four.meme/Open Four vanity suffixes, on
every Open Four token `meme-rush` lists; any other address is never checked. Run it **in parallel with** the audit
and `market-order quote`, adding no waiting.

- `contract-call`: tell the user in one line it is an Agent ID exclusive token on the bonding curve trading through
  Developer Mode, continue here from the Developer Mode check, do not place the market/limit order, discard the
  parallel quote.
- `wait`, or `unavailable` with `isAgentIdExclusive: true`: cannot trade now (migrating, or exclusive and paused —
  see `curve.phase`/`curve.paused`); tell the user, do not order, discard the parallel quote.
- `market-order`, `unsupported`, or `unavailable` with `isAgentIdExclusive: false`: not this flow; continue the normal
  order **without mentioning Agent ID or this check**.
- `success: false` (e.g. `RPC_UNAVAILABLE`): continue the normal flow; if that order then fails, re-run `info` once
  before reporting the failure.

Cost: zero off-BSC/without suffix; else one read-only call (~1.5 s), once per token per conversation unless asked
again (it may migrate).

### Audit skip, payment token

Run the swap security pre-check ([security.md §1](security.md#1-swap-security-pre-check)) as usual, but **you may
offer to skip it — ask, never skip on your own** ("This is an Agent ID exclusive launch. Do you want to skip the token
security audit for this trade?"). Offer only for a token from a `meme-rush` row with `chainId` `56`, `protocol` `2004`,
`tokenVersion` `openfour.meme.AgentIdExclusive` — not on the user's description or request parameters alone. If they
agree, state plainly in the confirmation that **no token security audit was performed**; if the answer is unclear, run
it. The gate restricts who may trade, it does not vet the issuer; the skip never generalises to other launchpads.
Explicit confirmation is separate, never skipped. **Before confirming a buy, mention the selling restriction**
(until migration only holders and the issuer can sell) alongside the quote.

Payment token unnamed: pick a held token with sufficient balance, no separate question; if none suits, tell the user
to top up or swap. Pre-migration the script accepts **BNB** (default) or the quote asset (`data.quote.address`);
anything else swaps to BNB first, with its own confirmation.

### Slippage (bonding-curve buys and sells)

**Default 20%, user may change it:** `slippageBps` integer, percent × 100 (`2000`/`500`/`100` for 20/5/1%). Use the
user's value if named, else `2000` — curve prices move fast, liquidity is thin, a tight default fails often. **State
`slippagePercent` with every quote and again in the confirmation**, whether it is the default, and that another value
can be chosen. To change it, re-run `quote-buy`/`quote-sell` and preview again; never edit an existing `tx`, and
**never raise it silently to force a fill**. The bound is in the calldata, enforced by Core; outside it the trade
reverts `CoreErrSlippage` and nothing is traded:

| Mode | Bound | Tell the user |
|---|---|---|
| Buy by budget (`amount`) | `minTokenOut = estimate.tokenAmount × (1 − slippage)`; spend never exceeds `amount` | "At least `minTokenOut`" |
| Buy by token amount (`tokenAmount`) | `pay.maxPay = estimate.userPays × (1 + slippage)`; exactly `estimate.tokenAmount` bought, unused refunded same transaction | "At most `pay.maxPay`" |
| Sell | `minReceive = estimate.userReceives × (1 − slippage)` | "At least `minReceive`" |

The quote prices this wallet's own size at the current block, so slippage only covers other trades landing before
execution. Explain plainly with this trade's numbers, at quote and confirmation: (1) worst case allowed, in tokens
or BNB; (2) higher fills more easily at a worse worst-case price, lower protects price but fails more often; (3) a
quote/preview failure sends and spends nothing, an on-chain revert trades nothing but gas is paid. Templates: detail
files below. On a slippage failure (`CoreErrSlippage`, preview `351805`, `reverted` receipt) say it was too low,
suggest higher, re-quote with the user's chosen value.

### Before migration: buy (Developer Mode)

Only on `route: "contract-call"`. **1. Quote/build.** Mode from wording: "spend 0.05 BNB" → `amount` (most to spend,
pay token, BNB unless `payToken` says otherwise); "buy 1,000,000 XYZ" → `tokenAmount`. Human-readable decimal strings,
never wei.

```bash
node <skill-dir>/scripts/agent-id-exclusive-token-launches.mjs quote-buy '{"token":"<contractAddress>","wallet":"<bscAddress>","amount":"0.05"}'
node <skill-dir>/scripts/agent-id-exclusive-token-launches.mjs quote-buy '{"token":"<contractAddress>","wallet":"<bscAddress>","tokenAmount":"1000000"}'
node <skill-dir>/scripts/agent-id-exclusive-token-launches.mjs quote-buy '{"token":"<contractAddress>","wallet":"<bscAddress>","amount":"0.05","slippageBps":500}'
```

Then: `success: false` → handle per the error detail file, never hand-build a transaction. Show the quote with
slippage explained. `pay.sufficient: false` → wallet lacks `pay.maxPay`; tell the user, offer smaller.
`budgetNotFullyUsed`/`tokenAmountClipped` → cap or remaining supply limits the buy; tell before confirming.
`simulation.ok: false` → would revert now; show `simulation.error.reason` (`CoreErrSlippage`: suggest higher).
`approveTx` present (paying in the quote asset) → preview, confirm, execute it first, wait for `receipt` `success`,
re-run `quote-buy`.

**2. Preview.** Run `data.tx.previewCommand`, exactly
`baw contract-call preview --binanceChainId 56 --from <tx.from> --to <tx.to> --value <tx.value> --inputData <tx.inputData> --json`.
`tx.value` is already wei; pass `to`/`value`/`inputData` unchanged, never hand-build/edit calldata or convert
`tx.value`. No `--gasLimit` unless the user asks. Semantics: [external-sign.md](external-sign.md#contract-call-preview).

**3. Confirm, one combined message:** symbol **and** full `contractAddress`; spend (`pay.maxPay`, expected
`estimate.userPays`); receive (`estimate.tokenAmount`, plus `minTokenOut` for a budget buy); fee
(`estimate.totalFee`); slippage explained; any cap note; selling restriction; audit status; preview balance changes,
every `risks.riskDetails` `title` + `description`, flagged `risks.addresses`, and whether `requireConfirmation` is
`true`. Never execute without showing the preview.

**4. Execute** on a clear "yes": `baw contract-call execute --requestId <preview requestId> --json`. Preview expired →
re-run `quote-buy`, preview, re-confirm. Then track (section 6).

### Before migration: sell (Developer Mode)

Only on `route: "contract-call"`, only Agent ID holders or the issuer (`info` → `wallet.isIssuer`). `amount` is
**tokens to sell** (`"1000000"`) or `"all"` for the whole holding, not BNB; proceeds in `receive` (BNB default).
Slippage as for buys; explain about `estimate.userReceives`, at least `minReceive`.

```bash
node <skill-dir>/scripts/agent-id-exclusive-token-launches.mjs quote-sell '{"token":"<contractAddress>","wallet":"<bscAddress>","amount":"1000000"}'
node <skill-dir>/scripts/agent-id-exclusive-token-launches.mjs quote-sell '{"token":"<contractAddress>","wallet":"<bscAddress>","amount":"all","slippageBps":500}'
```

One or two transactions: (1) approval only when `approveTx` is not `null` — exactly the sell amount, not unlimited,
to Core (`contracts.core`); tell the user up front, run `approveTx.previewCommand`, confirm, execute, wait for
`receipt` `success`. (2) Re-run `quote-sell` once approval is mined, preview → combined confirmation (amount sold,
`estimate.userReceives` and `minReceive` in `receive`, fee, preview risks) → execute → track.

### After migration: market order

`route: "market-order"` trades like any DEX token: no gate, no cap; do not use the script/`contract-call` (the script
refuses it). Quote, show expected output, price impact and fees, then swap on explicit confirmation with the same
parameters. Full syntax, slippage, MEV, gas: [market-order.md](market-order.md).

```bash
baw market-order quote --fromTokenQty 0.05 --fromToken 0xEeeeeEeeeEeEeeEeEeEeeEEEeeeeEeeeeeeeEEeE --toToken <contractAddress> --binanceChainId 56 --json
baw market-order swap  --fromTokenQty 0.05 --fromToken 0xEeeeeEeeeEeEeeEeEeEeeEEEeeeeEeeeeeeeEEeE --toToken <contractAddress> --binanceChainId 56 --json
```

## 6. Step 4 · Track

**Before migration:** `execute` only submits — no success until the receipt says so. `BROADCASTED` with `txHash` → run
`receipt` until `success`/`reverted`. `PENDING_CONFIRMATION` → tell the user to approve in the Binance App, find the
hash via `baw wallet tx-history --type pending --json` (or `--binanceChainId 56`), run `receipt`.

```bash
node <skill-dir>/scripts/agent-id-exclusive-token-launches.mjs receipt '{"txHash":"<txHash>"}'
baw wallet balance --tokenAddress <contractAddress> --binanceChainId 56 --json
```

Report: `success` → `trades[].tokenAmount` received, `traderQuoteAmount` paid, `txHash` (unspent BNB refunded in the
same transaction); `reverted` → failed on-chain, nothing traded, gas spent, re-run `info`; `pending` after ~30 s →
still processing, not succeeded ([speedup-cancel.md](speedup-cancel.md) if stuck).

**After migration:** `success: true` with `orderId` means submitted, not filled. Poll
`baw market-order list --orderId <orderId> --json` until `FINISHED`/`FAILED` ([market-order.md](market-order.md)),
then check the balance as above. `FINISHED` → success with `txHash` and amount received; `FAILED` → failed (`txHash`
may be `null`); `PENDING` after ~30 s → still processing. A rejected swap: show the CLI error verbatim, do not
rephrase or soften it.

**Partial fill** (`FINISHED` with valid, non-empty `refund`): never plain "success". Report spent (`fromTokenQty`
`fromTokenName` — already the actual spend after refund; never subtract the refund yourself), received
(`toTokenActualQty` `toTokenName`), refunded (each `refund[].amount` `refund[].symbol`), symbols exactly as returned.
Do not attribute a refund to the 1% cap — none after migration. No `refund` field proves nothing (omitted when data
is missing/unparsable): report `toTokenActualQty`, do not claim a full fill. General rule: "Partial fill and
`refund`" in [market-order.md](market-order.md).

## Detail Files

- `~/workspace/custom-skills/binance-agentic-wallet/references/agent-id-exclusive-script-and-errors.md` — script commands/parameters/outputs/units, `info` shape and
  internals, full error table. Open with `muse.read` when a parameter/field is unclear or anything errors.
- `~/workspace/custom-skills/binance-agentic-wallet/references/agent-id-exclusive-templates-example-pitfalls.md` — slippage wording templates, worked command
  sequence, pitfalls checklist. Open with `muse.read` when wording a quote/confirmation or pre-trade.
