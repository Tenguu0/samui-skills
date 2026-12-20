# Agent ID Exclusive — Wording Templates, Worked Example, Pitfalls

Detail for [agent-id-exclusive-token-launches.md](agent-id-exclusive-token-launches.md). Open this for the exact
slippage wording to adapt, a worked command sequence, or a pre-trade pitfalls check.

## Slippage wording templates

Fill in the real values; translate to the user's language.

- Buy by budget: "Slippage 20% (default). This quote is about `<estimate.tokenAmount>` `<symbol>`; you are guaranteed
  at least `<minTokenOut>`. If the price moves more than that, the trade fails instead of filling worse. Higher
  slippage fills more easily but you may get fewer tokens; lower slippage protects the price but fails more often,
  and a failed on-chain transaction still costs gas. Tell me if you want another value, e.g. 5%."
- Buy by token amount: "Slippage 20% (default). You buy exactly `<estimate.tokenAmount>` `<symbol>`; it should cost
  about `<estimate.userPays>` BNB and at most `<pay.maxPay>` BNB — anything unused is refunded in the same
  transaction. …(same trade-off and cost sentences)…"
- Sell: "Slippage 20% (default). You should receive about `<estimate.userReceives>` `<receive>`, and at least
  `<minReceive>`. …(same trade-off and cost sentences)…"

## Worked example

```bash
# 1. find Agent ID exclusive tokens — pick rankType 10 / 20 / 30 from the user's wording
node <meme-rush-dir>/scripts/cli.mjs meme-rush '{"chainId":"56","rankType":<10|20|30>,"protocol":[2004],"tokenVersionFilter":{"2004":["openfour.meme.AgentIdExclusive"]},"limit":50}'

# 2. pick a row -> take contractAddress. Report progress / holders / netBuy as-is; any null is "unknown"

# 3. check the stage on-chain
node <skill-dir>/scripts/agent-id-exclusive-token-launches.mjs info '{"token":"<contractAddress>","wallet":"<bscAddress>"}'

# 4a. route "contract-call" (before migration): quote, preview, confirm, execute, track
node <skill-dir>/scripts/agent-id-exclusive-token-launches.mjs quote-buy '{"token":"<contractAddress>","wallet":"<bscAddress>","amount":"0.05"}'
baw contract-call preview --binanceChainId 56 --from <bscAddress> --to <tx.to> --value <tx.value> --inputData <tx.inputData> --json
baw contract-call execute --requestId <requestId> --json
node <skill-dir>/scripts/agent-id-exclusive-token-launches.mjs receipt '{"txHash":"<txHash>"}'

# 4b. route "market-order" (after migration): quote, swap on explicit confirmation, poll
baw market-order quote --fromTokenQty 0.05 --fromToken 0xEeeeeEeeeEeEeeEeEeEeeEEEeeeeEeeeeeeeEEeE --toToken <contractAddress> --binanceChainId 56 --json
baw market-order swap  --fromTokenQty 0.05 --fromToken 0xEeeeeEeeeEeEeeEeEeEeeEEEeeeeEeeeeeeeEEeE --toToken <contractAddress> --binanceChainId 56 --json
baw market-order list --orderId <orderId> --json
```

## Pitfalls

| Pitfall | Consequence | Do this instead |
|---|---|---|
| Using `exclusive: 1` to find these tokens | Returns entirely unrelated tokens | Use `tokenVersionFilter` |
| Omitting `protocol:[2004]` | Other protocols' tokens leak into the result | Always pass both together |
| Treating an empty list as an error | Misleads the user into thinking it is broken | Say "there are none right now" |
| Substituting another sub-type when empty | The user buys something they did not ask for | Any substitution must be stated |
| Matching tokens by `symbol` | Buying the wrong contract — batch launches reuse names | Key on `contractAddress` (enough here — this flow is BSC-only) |
| Reading `null` tax as `0%` | Telling the user a taxed token is tax-free | Show "unknown" |
| Expecting more than 100 rows | `limit` is capped at 100 | Narrow the filters instead |
| Raising slippage to force a fill | The user overpays | Surface the price impact, let the user choose |
| Reporting a rejected order as just "failed" | The user cannot tell what was missing | Explain the Agent ID gate; they can buy after the token migrates |
| Saying "only Agent ID holders can launch" | Misstates the mechanism | Any address can launch; the gate is on **buying and selling** before the token migrates |
| Selling before migration without an Agent ID (non-issuer) | The sell is rejected; looks like a random failure | Only Agent ID holders and the issuer can sell before migration — tell the user to wait until it migrates |
| Reporting "swap succeeded" on the submit response | The order may still fail on-chain | Poll `market-order list --orderId` to `FINISHED` / `FAILED`; for Developer Mode, run `receipt` to `success` / `reverted` |
| Skipping the audit without asking, or on the user's word alone | The user trades an unaudited token unknowingly | Ask first, and only for a returned `AgentIdExclusive` row; say "no audit performed" if skipped |
| Offering the audit skip for other launchpads | The user buys a scam token | The skip offer covers `AgentIdExclusive` only |
| Buying without checking the 1% cap | The user is surprised by a smaller fill | Before migration, read `budgetNotFullyUsed` / `tokenAmountClipped` from `quote-buy` and tell the user before confirming |
| Querying the holding without `--tokenAddress` | Unpriced bonding-curve tokens are hidden, so the holding looks like 0 and the allowance is overstated (e.g. 10M instead of 1M) | Always query with `--tokenAddress <contractAddress>`; a missing token then means 0 |
| Applying the cap after migration | Blocks a buy that has no cap | Check the cap only when `migrateStatus` is `0` |
| Reporting a partially filled order as plain "success" | The user does not know part of their order came back as the pair token | Report spent / received / refunded from `fromTokenQty`, `toTokenActualQty`, `refund[]` |
| Reading "no `refund`" as a full fill, or any refund as the cap | Overstates certainty about the fill and its cause | No `refund` = no refund info; after migration there is no cap |
| Subtracting `refund` from `fromTokenQty` | Understates what the user spent | `fromTokenQty` in the order history is already the actual spend |
| Using `market-order` for a token still on the bonding curve | Wrong route for this stage | `info` → `route: "contract-call"` → script + Developer Mode |
| Using the script / `contract-call` after migration | The script refuses it; the token now trades on a DEX | `info` → `route: "market-order"` |
| Deciding the stage from the `meme-rush` row alone | The token may have migrated since the listing | Always run `info` right before trading |
| Using `amount` when the user named a token quantity (or the reverse) | Buys a different amount than asked | "spend X BNB" → `amount`; "buy N tokens" → `tokenAmount` |
| Hand-building or editing calldata, or converting `tx.value` | Wrong amount or slippage bound, or a revert | Pass `tx.to` / `tx.value` / `tx.inputData` unchanged |
| Running `contract-call execute` without showing the preview | The user signs something they did not see | Show quote + preview + risks, get a clear yes |
