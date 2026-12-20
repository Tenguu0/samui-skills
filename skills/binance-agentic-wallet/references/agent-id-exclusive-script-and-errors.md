# Agent ID Exclusive — Script Reference and Errors

Detail for [agent-id-exclusive-token-launches.md](agent-id-exclusive-token-launches.md). Open this when a script parameter or output field is unclear, or when any command, simulation, preview or receipt returns an error.

## Script reference

`scripts/agent-id-exclusive-token-launches.mjs` is zero-dependency Node (≥ 22) and **read-only**: it never signs or
broadcasts. Every command takes one JSON argument and prints one JSON object — `{"success":true,"rpc":…,"data":{…}}` or
`{"success":false,"rpc":…,"error":{"code":…,"message":…}}`. Exit code `0` = success, `1` = parameter or business
error, `3` = no RPC endpoint reachable. `--help` lists the commands.

```bash
node <skill-dir>/scripts/agent-id-exclusive-token-launches.mjs <command> '<json_params>'
```

| Command | Use it to | Params | Key output |
|---|---|---|---|
| `info` | Check identity and stage, decide the route | `token`, optional `wallet` | `isAgentIdExclusive`, `presetId`, `market`, `route`, `curve`, `wallet` |
| `quote-buy` | Quote a bonding-curve buy and build the transaction | `token`, `wallet`, `amount` (budget) **or** `tokenAmount`, optional `payToken` (`"BNB"` or the quote asset address), `slippageBps` (default `2000` = 20%) | `mode`, `pay`, `estimate`, `minTokenOut` (budget), `slippagePercent`, `approveTx`, `tx` (+ `previewCommand`), `simulation` |
| `quote-sell` | Quote a bonding-curve sell and build the transaction | `token`, `wallet`, `amount` or `"all"`, optional `receive` (`"BNB"` / `"WBNB"` / `"QUOTE"`), `slippageBps` (default `2000` = 20%) | `sell`, `estimate`, `minReceive`, `slippagePercent`, `approveTx`, `tx`, `simulation` |
| `receipt` | Confirm a submitted transaction | `txHash` | `status` (`success` / `reverted` / `pending`), `trades[]` |

**Units.** Every amount you pass in is a human-readable decimal string (`"0.05"`, `"1000000"`), never wei. The
script converts using each token's decimals.

| Field | Unit |
|---|---|
| `quote-buy` `amount` | Most to spend, in the pay token: **BNB** by default (`"0.05"` = 0.05 BNB); the quote asset when `payToken` is its address (`"10"` = 10 USDT for a USDT-quoted token) |
| `quote-buy` `tokenAmount` | Tokens to buy (`"1000000"` = 1,000,000 tokens) |
| `quote-sell` `amount` | Tokens to sell (`"1000000"`), or `"all"` |
| `slippageBps` | Basis points, an integer: percent × 100 (`2000` = 20%, `500` = 5%). Set by the user; default `2000` (20%). Output `slippagePercent` is the same value as a percent (`"20"`) |
| Output `pay.maxPay`, `estimate.userPays`, `pay.balance` | `pay.symbol` (BNB by default), human-readable |
| Output `estimate.tokenAmount`, `minTokenOut`, `sell.amount` | Tokens, human-readable |
| Output `estimate.totalFee` | `estimate.totalFeeSymbol` (the quote asset), human-readable |
| Output `estimate.userReceives`, `minReceive` | The `receive` asset (BNB by default), human-readable |
| Output `*Raw` fields and `tx.value` | Smallest unit (wei for BNB). Pass `tx.value` to `contract-call preview` unchanged |

Every command also accepts `rpc` (a BSC RPC URL); the `BSC_RPC_URL` environment variable works too.

`info` output (abridged):

```json
{
  "isAgentIdExclusive": true,
  "presetId": "1778027615735",
  "market": "inner",
  "route": "contract-call",
  "curve": {
    "phase": { "code": 1, "name": "Trading" },
    "paused": false,
    "totalRaised": "0.004894812224199902",
    "raiseTarget": "13.5",
    "raisedPercent": "0.03",
    "remainingForSale": "798864155.801302913041544864",
    "migrateModuleTag": "module.migrate.pcs_v2"
  },
  "block": 129462383,
  "wallet": { "isIssuer": false, "bnbBalance": "0.25", "tokenBalance": "0" }
}
```

- `isAgentIdExclusive` is `true` when the token's `presetId` is `1778027615735` (the Binance Agent ID preset). This
  on-chain answer is authoritative; the `meme-rush` `tokenVersion` is the discovery label.
- `market`: `inner` = still on the bonding curve (including while migrating), `outer` = migrated to a DEX
  (`curve.migrateModuleTag` names the target).
- `curve.raisedPercent` = `totalRaised / raiseTarget` in the quote asset; it can differ slightly from the `meme-rush`
  `progress`.

How it works (for reviewers):

- Reads Core and Tools from the Registry on BSC (`0x912CEf0C3aE9Ab6eB3Ec87cab69371cFb317Ab94`), so contract upgrades are
  picked up automatically.
- `quote-buy` / `quote-sell` refuse anything that is not an Agent ID exclusive token in `Trading`
  (`NOT_AGENT_ID_EXCLUSIVE` / `NOT_ON_BONDING_CURVE`).
- Quotes via the Tools estimate functions with the user's wallet as `trader`, so the Agent ID gate, the cap and all
  fees are included. It builds Core `buyByBudget` / `buy` / `sell` with the slippage bound, then simulates the exact
  transaction from the wallet.
- When a buy quote is 0, a zero-value simulation names the cause (`diagnosis`).
- All reads go through Multicall3 (`0xcA11bde05977b3631167028862bE2a173976CA11`), pinned to one block per run
  (`data.block`).
- RPC: the BSC mainnet endpoints from the
  [BNB Chain JSON-RPC list](https://docs.bnbchain.org/bnb-smart-chain/developers/json_rpc/json-rpc-endpoint/), tried
  in order (rate-limited to 10K requests / 5 min).

## Errors and how to resolve them

Show the user the raw error or reason, then act as below. Never retry by hand-editing calldata or by switching route
silently.

| Error | Cause | Resolution |
|---|---|---|
| `NOT_AGENT_ID_EXCLUSIVE` | Not an Agent ID exclusive token | This flow does not apply; normal `market-order` (standard audit, no skip offer) |
| `NOT_ON_BONDING_CURVE` | The token is not in `Trading`; `error.route` says why | `market-order` → after migration; `wait` → retry later; `unavailable` / `unsupported` → not tradable here |
| `NOT_EXECUTABLE`, diagnosis `NO_AGENT_ID` | The wallet has no Binance Agent ID | They need an Agent ID to buy before migration, or can buy after it |
| `NOT_EXECUTABLE`, diagnosis `HOLDING_CAP_REACHED` | The wallet already holds 10,000,000 tokens | They can buy more after migration |
| `NOT_EXECUTABLE`, diagnosis `TRADE_REJECTED` | Rejected for a reason the script does not recognise | Show the raw `selector` and reason; do not guess or retry |
| `NOT_EXECUTABLE`, `gatePassed: true` | The amount is too small, or the curve supply is exhausted | Try a larger amount; check `curve.remainingForSale` |
| `NOT_EXECUTABLE` (quote-sell) | The wallet may not sell before migration | It can be sold after migration (or once they hold an Agent ID) |
| `INSUFFICIENT_TOKEN_BALANCE` | Sell amount above the holding | Use the reported balance or `"all"` |
| `UNSUPPORTED_PAY_TOKEN` | Pay token is neither BNB nor the quote asset | Pay with BNB, or swap to BNB first with the user's confirmation |
| `ZAP_UNAVAILABLE` | BNB cannot be converted to the quote asset | Pay / receive in the quote asset (`payToken` = quote address, `receive: "QUOTE"`) |
| `INVALID_PARAM` | Bad address, amount, slippage, or both / neither of `amount` and `tokenAmount` | Fix the parameter |
| `RPC_UNAVAILABLE` (exit `3`) / `RPC_ERROR` | No BSC endpoint reachable, rate-limited, or a node error | Retry shortly, or pass another BSC mainnet RPC as `rpc` |
| `simulation.ok: false`, `insufficient BNB for value + gas` | The wallet cannot cover `tx.value` plus gas | Smaller amount or top up |
| `simulation.ok: false`, `CoreErrSlippage` | The price moved past the slippage bound | Tell the user the slippage (`slippagePercent`%) is too low and suggest a higher value; re-quote with the value they choose. Never raise it silently |
| `simulation.ok: false`, `CoreErrBadPhase` | The phase changed (e.g. the curve just completed) | Re-run `info` and follow the new `route` |
| `simulation.ok: false`, `ERC20: insufficient allowance` | Approval missing | Execute `approveTx`, then re-quote |
| `simulation.ok: null` | Not simulated (`APPROVE_REQUIRED` or `SIMULATION_UNAVAILABLE`) | Do the approval first; otherwise the `contract-call preview` simulation still applies |
| `devMode.enabled: false`, or `351801` / `351802` | Developer Mode is not enabled / has expired | Tell the user how to enable it in the Binance App on their phone: Agentic Wallet management page → Settings → Developer Mode → confirm the Risk Warning → approve the signature ([external-sign.md](external-sign.md#enabling-developer-mode)). Re-check `wallet settings` after they do. Do not silently fall back to `market-order` before migration |
| `351804` | The wallet's total balance exceeds the Developer Mode balance cap (the message shows both values, in USDT); Developer Mode has been switched off automatically | Tell the user Developer Mode was disabled because the balance is above the cap; they need to bring the balance under it and re-enable Developer Mode in the Binance App on their phone (Agentic Wallet management page → Settings; see [wallet-setting.md](wallet-setting.md#changing-settings)) |
| `351818` | The transaction needs App confirmation, but the wallet auto-rejects such transactions | Tell the user to switch risky-transaction handling to require confirmation in the Binance App on their phone (Agentic Wallet management page → Settings; see [wallet-setting.md](wallet-setting.md#changing-settings)), then preview again |
| Preview `351805` | The backend simulation failed (stale price, slippage, phase change, gate) | Read the message; re-run `info` + `quote-*` and preview again. If the new quote's simulation fails with `CoreErrSlippage`, suggest a higher slippage |
| Preview `351803` `AGENT_DEV_MODE_RISK_BLOCKED` | Blocked by risk control | Do **not** execute (no `requestId`); show `blockReason` and stop |
| Preview `351821` | Invalid `--gasLimit` | Omit `--gasLimit` unless the user asked for one (21000–15000000) |
| `351806` / `351820` / `351819` | Preview expired / the confirmation window passed / the risk status changed after preview | Re-quote, preview again, re-confirm |
| `351807` Developer Mode daily limit reached (preview or execute) | The trade would exceed `devMode.dailyLimit` (USDT) | Show the raw error and `developerModeQuotaUsed` vs `devMode.dailyLimit` from `wallet settings`. Tell the user to raise the Developer Mode limit manually in the Binance App on their phone (Agentic Wallet management page → Settings; see [wallet-setting.md](wallet-setting.md#changing-settings)); it cannot be changed through the CLI. The App offers 1,000 / 5,000 / 10,000 / 50,000 USDT. Preview again after they adjust it, or offer a smaller amount |
| `receipt` → `reverted` | State changed between preview and mining — most often the price moved past the slippage bound | Report the failure with `txHash` (nothing was traded, gas was spent). If the user wants to retry, re-run `info` and re-quote; suggest a higher slippage if the price has moved |
