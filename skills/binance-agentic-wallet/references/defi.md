# DeFi Commands

Query DeFi protocols, investment opportunities, and the user's DeFi positions. Execute DeFi transactions (deposit, redeem, LP, claim).

> **Sign-in required**: All DeFi commands require an active Agentic Wallet session. If the user is not signed in, ask them to sign in first (`auth signin`) before running any `defi` command.

> **Preview before executing**: Before any state-changing command (`deposit`, `redeem`, `lp-add`, `lp-remove`, `claim`), call `defi preview --action <action> ...` with the same parameters first. Show the user the estimated fee, balance changes, and any warnings. Only proceed after the user confirms, unless the user explicitly asks to skip confirmation.

Every state-changing command returns `data.txHash` (`redeem` may also return `redeemDelayDays`). Shared optional parameters: `--gasLevel LOW|MEDIUM|HIGH` (default `MEDIUM`) on all write commands and `preview`; `--slippageBps` on `lp-add`/`lp-remove` and their previews (default `auto` = 1%, 100 bps; otherwise an integer `1`–`4999`, e.g. `500` = 5%).

## Post-trade verification

After a successful state-changing call, backend data is **not** immediately consistent — there is a delay before the change reflects in subsequent reads.

1. **Set expectations on submit.** A returned `txHash` only means the transaction was **submitted** — it may still be pending in the mempool, and it could still fail on-chain (revert, run out of gas, be dropped). Tell the user something like "submitted; not yet confirmed on-chain. Data may take a moment to update, ask any time to check." Do NOT claim the deposit / redeem / claim is complete, and do NOT call any verification query immediately after — it will just show stale data.
2. **First verification = normal query, no `--refresh`.** When the user asks to check, call `defi position` without `--refresh`. Most of the time data is already updated.
3. **If the data still doesn't look updated**, you MAY call `defi position --refresh` once. Do NOT chain multiple `--refresh` calls back-to-back — `--refresh` is **server-side rate-limited**, and refreshes should be spaced **at least several minutes apart**. This is the only sanctioned exception to the "don't pass `--refresh` by default" rule.
4. **On rate-limit errors** from `--refresh`: do NOT surface the raw error; fall back to a regular query (no `--refresh`) and present whatever data is available; tell the user data may still be syncing and to retry **after a few minutes**.
5. **Never claim "transaction failed" based on a stale read.** A `txHash` does not prove on-chain success, and backend position queries lag behind the chain, so a stale read is not evidence of failure either. If verification still shows no change, the answer is "syncing — check the block explorer for the tx's on-chain status", not "it failed".

## Display rules (apply to ALL `defi` commands)

Format these fields to **exactly 2 decimal places** (round half-up). Do not drop trailing zeros, switch to scientific notation, or omit the unit.

| Field kind | Examples in JSON | Render as |
|------------|------------------|-----------|
| APY / APR (pre-formatted) | `apyDisplay: "4.32%"`, `apyDisplay: "212.00%"` | quote `apyDisplay` verbatim |
| TVL (USD) | `tvl: "1187356864"`, `tvl: "2851031.25"` | `$1,187,356,864.00`, `$2,851,031.25` |
| USD values | `tokenValue`, `protocolTotalValue`, `deFiTotalValue`, `fdv`, `valueUsd` | `$57.40`, `$1,807.99` |
| Health factor | `healthRate: "1.85"` | `1.85` |
| Ratios / shares (0–1) | `ratio: "0.5"` | `50.00%` |
| Slippage (basis points) | `slippageBps: "100"` | `1.00%` |

- **`apyDisplay` is pre-formatted by the backend** (e.g. `"99.63%"`, `"6,800.00%"`). Quote it **verbatim** — never re-compute, re-round, reformat, or drop the thousands separator.
- **`apyBps` is the numeric APY in basis points** (1 bps = 0.01%): `9963` = 99.63%, `680000` = 6,800.00%. Use it **only** for sorting, filtering, and comparisons — never for display, and do not convert it. The raw decimal `apy` field is **no longer returned**; use `apyBps` for reasoning and `apyDisplay` for display.
- **APY/APR is base APY only** — it does NOT include earn campaign / promotional APY, so numbers may differ from the protocol's official website. Mention this if the user asks why.
- **At the protocol level (`defi protocol-list`), APY is the MAX APY across all the protocol's pools / investments** — not every pool yields this rate. Call it "max APY" or "up to X%". For per-investment APY, use `defi investment-list --defiProtocolId <id>`.
- `apyType` labels the rate `"APY"` (compounded) or `"APR"` (simple); the display string is still `apyDisplay`.
- Token amounts (`tokenAmount`) keep their original precision (8+ decimals); do **not** force them to 2 decimals.
- Numeric IDs (`nftId`, `tickLower`, `tickUpper`, `unlockTime`, chain IDs) are integers; never reformat.

## Read commands

### `defi protocol-list`

List DeFi protocols with TVL and APY metrics.

```bash
baw defi protocol-list [--binanceChainId <id>] [--investType <type>] [--sortField <field>] [--sortDirection <dir>] [--page <n>] [--size <n>] --json
```

Optional: `--binanceChainId` (e.g. `56` for BSC), `--investType Earn|LiquidityPool`, `--sortField apy|tvl` (default `tvl`), `--sortDirection ASC|DESC` (default `DESC`), `--page` (default `1`), `--size` (default `200`, max `200`). Response: `data.total` and `data.list[]` with `defiProtocolId`, `protocolName`, `description`, `protocolLogo`, `tvl`, `apyBps`, `apyDisplay`, `investType[]`, `supportedChains[]`.

### `defi protocol-info`

Detailed information about one protocol. `--defiProtocolId` is required.

```bash
baw defi protocol-info --defiProtocolId <defiProtocolId> --json
```

Response fields include `defiProtocolId`, `protocolName`, `protocolLogo`, `description`, `websiteUrl`, `investType`, `supportedChains`, `tvl`, `tags`, `founded`, `fdv`, `totalFunding`, `socialLinks` (`x`/`discord`/`github`/`linkedin`), `team[]` (`name`/`role`/`twitter`/`linkedin`/`bio`), `fundRaising[]` (`round`/`amount`/`date`/`investors`), `securityScore`, `dimensionScores` (`codeSecurity`/`fundamentalHealth`), `highlights`, and `faq[]` (`title`/`answer`).

### `defi investment-list`

List investment opportunities. `--investType Earn|LiquidityPool` is required.

```bash
baw defi investment-list --investType <type> [--defiProtocolId <id>] [--contractAddresses <addresses>] [--binanceChainId <id>] [--sortField <field>] [--sortDirection <dir>] [--page <n>] [--size <n>] --json
```

Optional: `--defiProtocolId`, `--contractAddresses` (comma-separated token contract addresses, max 2), `--binanceChainId`, `--sortField apy|tvl` (default `apy`), `--sortDirection ASC|DESC` (default `DESC`), `--page` (default `1`), `--size` (default `20`, max `100`). Response: `data.total` and `data.list[]` with `binanceChainId`, `defiProtocolId`, `protocolName`, `investmentId`, `investmentName`, `investType`, `apyType`, `apyBps`, `apyDisplay`, `tvl`.

### `defi investment-info`

Full details for a single investment. `--investmentId` is required.

```bash
baw defi investment-info --investmentId <investmentId> --json
```

Response fields include `binanceChainId`, `defiProtocolId`, `protocolName`, `protocolLogo`, `investmentId`, `investmentName`, `investType`, `investable`, `apyBps`, `apyDisplay`, `apyType`, `tvl`, `poolAddress`, `feeRate`, and `assetTokenList` / `rewardTokenList` / `lpTokenList` / `borrowTokenList` (token entries carry `tokenAddress`, `tokenName`, `tokenSymbol`).

**`investable`**: `true` → all operations allowed. `false` → product is delisted; you MUST refuse new `deposit` / `lp-add` requests and tell the user the product is delisted; only redeem / lp-remove / claim remain available.

## `defi position`

Query the user's DeFi positions across all supported protocols, as a hierarchy: **Protocol → Pool → PositionCollection → Position → Token** (full structure, field reference, and which layer answers which question: see Detail Files).

```bash
baw defi position [--address <address>] [--binanceChainId <id>] [--defiProtocolId <id>] [--refresh] --json
```

Optional: `--address` (defaults to the user's wallet address), `--binanceChainId`, `--defiProtocolId`. `--refresh` force-refreshes (skips cache; server rate-limited, refreshes spaced several minutes apart) — do NOT pass it by default; only when the user explicitly asks to refresh / sync / reload / get the latest on-chain positions, OR per Post-trade verification above.

Key fields: `deFiTotalValue` (USD total across all protocols); per protocol `protocolId` (chain + version unique, e.g. `bsc_protocol_abc`), `defiProtocolId` (cross-chain group), `protocolName`, `protocolTotalValue`, `healthRiskThresholds` (JSON string of health-factor color thresholds for Lending); per pool `poolType` (`Lending` / `Liquidity Pool` / `Farming` / `Locked` / `Yield` / etc.), `poolTemplateCode` (drives client rendering, e.g. `Concentrated_Liquidity_V3`, `Lending_Hub_Spoke`), `poolDetail` (varies by poolType: `feeTier`, `spokeName`, `vaultName`, …); per collection `positionCollectionDetail.healthRate` (Lending only) and `collectionDisplayName`; per position `positionId`, `underlyingAssetName`/`underlyingAssetId`, `assetType` (`null` normal, `"locked"`, `"farming"`), `investmentIds[]`, `positionDetail` (`nftId`, raw `tickLower`/`tickUpper`, `unlockTime` in seconds for `Staked_Locked` pools, server-computed `unlockTimeReached` — use it directly, do not re-compute), and `tokenList` grouped as `supply` / `borrow` / `reward`. An LP is out of range when `positionDetail.active` is `false` (current price outside `tickLower..tickUpper`); unclaimed rewards/fees are in `tokenList.reward[]`; borrowing appears only in Lending positions' `tokenList.borrow[]`.

### Derived insights (compute at render time, not in the response)

- **Protocol supported by Binance Wallet**: reuse `defi protocol-list` results **already in the current conversation** — a position's `defiProtocolId` among them means supported. Do NOT auto-invoke `defi protocol-list` just to check this. If the user has not run it this session and explicitly asks "is this protocol supported", suggest they run `defi protocol-list` to get the supported set.
- **Redemption in progress**: `poolType="Staked"` AND `assetType="locked"` AND `positionDetail.unlockTime` set AND `unlockTimeReached=false`. Show `unlockTime` so the user knows when funds will be claimable.
- **Claimable redemption**: same, with `unlockTimeReached=true`. Tell the user they can call `defi claim --claimType REDEMPTION ...`.

### Position display

- **Always show contract addresses** alongside token symbols (symbols can be spoofed).
- **Group by `protocolName`** — the same `defiProtocolId` may span multiple `protocolId`s.
- **Highlight risk**: if any `Lending` collection has `healthRate < 1.5`, surface a warning. Don't auto-act.
- **Don't fabricate price-range conversions**: `tickLower`/`tickUpper` are raw ticks; convert to a USD price only if the user explicitly asks.

## Write commands

### `defi deposit`

Deposit / stake / supply assets to a protocol.

```bash
baw defi deposit --investmentId <id> --tokenAddress <address> --amount <amount> [--gasLevel <level>] --json
```

`--investmentId` (from `investment-list`), `--tokenAddress`, and `--amount` (human-readable units, e.g. `1.5`) are required.

### `defi redeem`

Redeem / unstake / withdraw assets from a protocol.

```bash
baw defi redeem --investmentId <id> --tokenAddress <address> [--amount <amount>] [--ratio <ratio>] [--gasLevel <level>] --json
```

`--investmentId` and `--tokenAddress` are required, plus exactly one of `--amount` (human-readable units) or `--ratio` (`(0, 1]`) — they are mutually exclusive.

**Two-phase redemption**: the response may include `redeemDelayDays` (list of strings). Empty or absent → one-shot redeem, funds credit as soon as the tx confirms, no second step. Present and non-empty → the protocol requires a lock-up before funds are claimable: a single value or repeated values mean a fixed wait (`["7", "7"]` = funds mature 7 days after the redeem is submitted); two distinct values are a range (`["7", "15"]` = matures somewhere between 7 and 15 days after submission). Phase 1 is the redeem itself (position enters redemption-in-progress; see Derived insights). Phase 2, after the delay elapses and the position is claimable, the user must explicitly call `defi claim --claimType REDEMPTION --redemptionId <id> ...` to actually receive the funds. Tell the user both the delay and that the later claim is required.

### `defi lp-add`

Add liquidity to an LP position (create new or top up existing).

> **You name one token; the wallet debits BOTH.** An LP position requires both pool tokens, but `lp-add` takes only **one** `--tokenAddress` + `--amount`. The wallet does **not** swap the input into the paired token; the user must already hold both tokens in the correct ratio for the chosen price range.

```bash
baw defi lp-add --investmentId <id> --tokenAddress <address> --amount <amount> [--nftId <nftId>] [--priceRange <percent>] [--tickLower <tick>] [--tickUpper <tick>] [--slippageBps <bps>] [--gasLevel <level>] --json
```

`--investmentId`, `--tokenAddress`, and `--amount` are required; `--amount` is the amount of the specified token only, not the combined total. Provide exactly one position source: `--nftId` (top up an existing V3/V4 LP NFT), `--priceRange` (new position centered on the current pool price; percent, e.g. `5` = ±5%), or `--tickLower` + `--tickUpper` (new position; raw int24 ticks aligned to the pool's tickSpacing).

### `defi lp-remove`

Remove liquidity from an LP position.

```bash
baw defi lp-remove --investmentId <id> --nftId <nftId> --ratio <ratio> [--slippageBps <bps>] [--gasLevel <level>] --json
```

`--investmentId`, `--nftId` (LP NFT tokenId), and `--ratio` (`(0, 1]`; `"1"` removes the full position) are required.

### `defi claim`

Claim LP fees, protocol/investment rewards, or matured redemptions.

```bash
baw defi claim --claimType <type> [--investmentId <id>] [--defiProtocolId <id>] [--nftId <nftId>] [--redemptionId <id>] [--tokenAddress <address>] [--gasLevel <level>] [--binanceChainId <id>] --json
```

`--claimType` is required: `REWARD_PROTOCOL` / `REWARD_INVESTMENT` / `LP_FEE` / `REDEMPTION`. Required parameters depend on the type: `--investmentId` for `REWARD_INVESTMENT`, `LP_FEE`, and `REDEMPTION`; `--defiProtocolId` for `REWARD_PROTOCOL`; `--nftId` for `LP_FEE`; `--redemptionId` for `REDEMPTION` (this is the `positionDetail.positionIndex` returned by `defi position`). Optional: `--tokenAddress` (limit the claim to a specific token) and `--binanceChainId` (default `56`; only needed when `--investmentId` is absent, i.e. `REWARD_PROTOCOL`).

### `defi preview`

Preview a DeFi transaction without broadcasting. Returns estimated gas, balance changes, and warnings.

```bash
baw defi preview --action <action> [--investmentId <id>] [--tokenAddress <address>] [--amount <amount>] [--ratio <ratio>] [--nftId <nftId>] [--priceRange <percent>] [--tickLower <tick>] [--tickUpper <tick>] [--slippageBps <bps>] [--claimType <type>] [--defiProtocolId <id>] [--gasLevel <level>] [--binanceChainId <id>] --json
```

`--action` is required: `DEPOSIT` / `REDEEM` / `LP-ADD` / `LP-REMOVE` / `CLAIM`. All other parameters match the corresponding action command above.

Response fields: `balanceChange[]` — per-token expected balance changes, `amount` signed (**positive = inflow** to the user, **negative = outflow**), `valueUsd` the **absolute** USD value (always non-negative); render as before/after balance impact. `feeAndContract.estimatedNetworkFee` — estimated network gas, `amount` in the chain's native gas token (`tokenSymbol`, e.g. BNB). `feeAndContract.interactWith.address` — the smart contract the main tx will call; show it for transparency. `warnings[]` — non-blocking pre-flight warnings (e.g. health factor); **surface ALL warnings to the user before they confirm**.

## Detail Files

- `~/workspace/custom-skills/binance-agentic-wallet/references/defi-response-examples.md` — full example request/response JSON for every `defi` command. Open with `muse.read` when you need an exact response shape or field name.
- `~/workspace/custom-skills/binance-agentic-wallet/references/defi-position-guide.md` — the full `defi position` response tree, field reference table, which layer answers which user question, and an abbreviated example. Open with `muse.read` when reading a position response in detail.
