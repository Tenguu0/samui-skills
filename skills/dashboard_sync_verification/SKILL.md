# Dashboard sync verification

Use this skill whenever you update the collection dashboard after a mint, a claim, a battle run, a ladder round or a balance change.

## Write the source data first

- Write every changed figure into the single dashboard source data file before you build anything.

- Record the source and the time beside each figure, using a live on-chain read or the run result that produced it.

- Wait until any run that is still in flight has finished and its figures are written, so the build never snapshots half written data.

- Treat a figure with no source as missing and leave the old figure in place until you can verify the new one.

## Build only from the source file

- Build the dashboard only from the source data file and never from memory or from an earlier message.

- Count non fungible tokens from the source list and use that count in the dashboard instead of a remembered total.

- Copy each balance, experience total and claimable amount exactly as written in the source file.

## Re-read the built dashboard before you announce it

- Read the built dashboard after the build finishes and compare every displayed figure with the source data file.

- Check the hero experience, the token balances, the claimable amounts, the non fungible token count and the wallet balance one by one.

- Fix any mismatch in the source data file first, rebuild, and read the built dashboard again until every figure matches.

- Announce the update only after the re-read passes, and name the build you checked in the announcement.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Sync once from the latest source file when two runs land minutes apart instead of building once per run.

- Report the figures that changed and the figures that stayed the same, so a stale figure is visible at a glance.
