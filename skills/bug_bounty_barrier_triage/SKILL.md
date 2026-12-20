# Bug bounty barrier triage

## Check the barrier before you audit

- Open the live program page on its platform before you start any audit work.

- Read the submission rules on that page and record the fee or deposit per report and whether it is refundable.

- Record the reputation minimum and check the user account and reputation on that platform in the same run.

- Record the KYC, payment address and proof of concept requirements before you read the code.

- Record the payout currency and chain and the scope that the fee covers.

## Rank by net value after the barrier

- Rank a program below a no barrier program when its fee, deposit or reputation bar is unmet and the user has not approved that cost by name.

- Treat a program with an unmet barrier as deferred and audit a no barrier program first.

- Ask the user for an explicit yes naming the program and the exact fee or deposit before you audit a fee gated program.

- Reuse a barrier check only when it comes from the same program page in the same run and record its date.

## Record the barrier and stop when it blocks

- Write the barrier result into the triage note before the audit starts and keep the audit report linked to it.

- Stop the audit when a barrier appears mid audit and report the sunk work and the barrier in one short note.

- Recheck the barrier when the program page changes or the platform account changes and update the triage note.

- Never submit a finding to a program whose barrier is unmet and never pay a fee or deposit without the user explicit approval for that program.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [Immunefi](https://immunefi.com/) for live program pages and submission rules. Carry the program name and the reward pool into the check and verify the fee, reputation and scope on the live page.

- [Cantina](https://cantina.xyz/) for live program pages and deposit rules. Carry the program name into the check and verify the deposit amount and refund terms on the live page.

- [HackenProof](https://hackenproof.com/) for live program pages and reputation rules. Carry the program name into the check and verify the reputation minimum and fee on the live page.

- [Sherlock](https://www.sherlock.xyz/) for live program pages and contest rules. Carry the program name into the check and verify the submission rules on the live page.

## Alternatives for better results

- Raise platform reputation through valid reports to programs with no reputation bar before you return to a reputation gated program.

- Keep a short list of no barrier programs ready so a blocked program never leaves the queue empty.

- Cross check a candidate against the program known issues list before you count it as submittable.
