# Free mint gate and Agentic confirmation

## Gate the candidate before you present or mint

- Run the BSC contract audit skill before you test eligibility.

- Treat a failed security check as a stop and do not auto-mint.

- Record the audit decision and the block number with the eligibility result.

- Search ~/MEMORY.md for the collection name before you present any candidate.

- Read the dropped and stopped entries in that file and treat a matching skip, stop, dropped or lupakan entry as a stop for presenting as well as for minting.

- Stay silent about a skipped collection in the hourly scan and do not audit it again unless the user asks about it by name.

- Present a skipped collection again only when a new material fact appears, such as a token contract launching or a marketplace opening, and name the earlier skip and the new fact in the first line of that report.

- Record a new skip in ~/MEMORY.md with the collection name, the date, the reason and the source so the next scan can find it.

- Confirm active socials by opening the official account from a link on the official site and checking for a post on the current day or the day before.

- Confirm a documented future allocation in official docs, with the token name, the claim mechanism, a live token contract and a dated launch or live claim.

- Confirm sellability by checking that the collection can transfer and by finding live listings or recent sales with a floor and a sales count.

- Confirm a documented promising promise in official docs, naming the game or holder benefit, the mechanism and a date or a live feature.

- Treat a proposal with no token contract and no claim as unlaunched, and treat a suspended or deleted social account as a failed gate.

- Check which holders receive the allocation and record the exact holder class.

- Treat free draw holders as a separate class from paid mint holders when the docs separate them.

- Do not count an allocation for paid holders as a pass for a free mint.

- Recheck the allocation page on the official site before you mint when the mint is free.

## Verify liveness before you present

- Cross-check the site claims against live on-chain state before you present a candidate, and read the total supply, the staker or total weight count, the mint or mining start time, and the Treasury or liquidity balance yourself.

- Treat a site claim that contradicts the chain as untrusted, and report the on-chain figure instead of the site figure when you present the candidate.

- Check the funding or liquidity the value depends on, and name a Treasury or liquidity balance of zero as a red flag in the report instead of presenting the project as live.

- Check that the official social account is alive and not only recent, and look at the follower count, the replies and the likes as well as the date of the latest post.

- Treat one recent post as a failed social gate when the account has almost no followers, almost no engagement, and no regular posting pattern.

- Do not present a project as new or just opening when the chain shows it started days earlier or its activity has already stalled.

## Record the decision and stop on missing evidence

- Write one decision line with the gate letter and the evidence link before you mint.

- Mark the result unknown when the official page is blocked or the social account cannot be read.

- Do not auto-mint on an unknown result and report the candidate as watch only.

- Respect a recorded stop for a collection and do not mint it again until the user gives a fresh instruction.

- Treat a recorded skip as a stop for presenting a candidate, not only for minting it.

- Report the transaction hash only after a mint that passed security and at least one gate.

## Recover a missing Agentic confirmation

- Read the exact order status and the exact error code before you act.

- Treat error 351803 as a settings block and check the Abnormal Transactions setting before you retry.

- Treat error 351716 as a queue lock and wait for the live order to expire before you create another order.

- Treat a live order with no prompt in the app as a missing prompt and do not assume the user rejected it.

- Tell the user which of the three failures you found and what you will do next.

- Load the Binance Agentic Wallet skill with `muse.skill_search` and follow its preview and execute flow.

- Confirm the Abnormal Transactions setting is Need Confirmation when the error is 351803.

- Ask the user to change that setting in the Binance App when it is set to Auto Reject.

- Wait for the user to confirm the change before you create a fresh order.

- Wait until the live order expires and leave a short pause before you retry.

- Verify on chain that the token was not minted and that the allowance did not change.

- Create only one fresh preview and execute order at a time.

- Tell the user the exact clock window to watch the app for the prompt.

- Stop retrying when the user says to pause and record the pending order id for the next session.

- Never bypass a wallet risk block and never create a second live order for the same action.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [Sourcify](https://sourcify.dev/) for contract verification. Carry the contract address into `browser.browse` and verify the match is exact.

- [BscScan](https://bscscan.com/) for contract state and holders. Carry the contract address into `browser.browse` and verify the supply and the owner.

- [DexScreener](https://dexscreener.com/) for token liquidity and price. Carry the token address into `browser.browse` and verify the pair and the volume.

- [X](https://x.com/) for official social activity. Carry the official account link from the official site into `browser.browse` and verify the account exists and posted recently.

## Alternatives for better results

- Ask the user for a fresh explicit confirmation when the gate evidence is close but incomplete.

- Recheck a candidate later when its token launches or its marketplace opens.

- Prefer a manual mint with a preview when the allocation depends on a future date.

- Check the order history in the app with the user when no prompt arrives.

- Try the same action in a later session when the prompt keeps failing after one verified retry.

- Ask the user to file a Binance Support ticket when the block repeats across different actions.
