# Binance Agentic confirmation retry

## Tell the three failures apart

- Read the exact order status and the exact error code before you act.

- Treat error 351803 as a settings block and check the Abnormal Transactions setting before you retry.

- Treat error 351716 as a queue lock and wait for the live order to expire before you create another order.

- Treat a live order with no prompt in the app as a missing prompt and do not assume the user rejected it.

- Tell the user which of the three failures you found and what you will do next.

## Check the setting before you retry

- Load the Binance Agentic Wallet skill with `muse.skill_search` and follow its preview and execute flow.

- Confirm the Abnormal Transactions setting is Need Confirmation when the error is 351803.

- Ask the user to change that setting in the Binance App when it is set to Auto Reject.

- Wait for the user to confirm the change before you create a fresh order.

## Retry only after expiry and on-chain verification

- Wait until the live order expires and leave a short pause before you retry.

- Verify on chain that the token was not minted and that the allowance did not change.

- Create only one fresh preview and execute order at a time.

- Tell the user the exact clock window to watch the app for the prompt.

- Stop retrying when the user says to pause and record the pending order id for the next session.

- Never bypass a wallet risk block and never create a second live order for the same action.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Check the order history in the app with the user when no prompt arrives.

- Try the same action in a later session when the prompt keeps failing after one verified retry.

- Ask the user to file a Binance Support ticket when the block repeats across different actions.
