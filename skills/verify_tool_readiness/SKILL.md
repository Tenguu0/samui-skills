# Verify tool readiness

Use this skill before you tell the user a tool, CLI or session is ready, and before you schedule work that depends on it.

## Check authentication before function

- Look for the credential the tool needs, such as its auth file, token file or required environment variable, and treat a missing credential as not ready.

- Run the tool live status command and read its output instead of trusting a remembered state.

- Treat an install check, a binary path, a version flag or a help flag as proof of installation only, never as proof the tool works.

## Run a real canary

- Run the smallest real operation that exercises authentication and the main path, such as a harmless read or a tiny test call.

- Give an interactive CLI empty standard input or its documented non-interactive flag so it cannot hang waiting for input.

- Treat a 401 response, a missing auth file, an expired session or a hang on standard input as a failed canary and stop there.

- Do not start a long recording, a long run or a dependent job until the canary has passed in the same session.

## Check session expiry live

- Read the expiry time from the live status output and compare it with the current time and the window the planned work needs.

- Never report an expiry date from memory, from an earlier message or from a different session, such as another product session.

- Name the live source and the time you checked when you warn the user about expiry.

## Report only what the check proved

- State the tool, the exact check you ran, the result and the expiry when one applies.

- Say plainly that the tool is blocked when the canary fails, and say what the user must do to unblock it.

- Correct a wrong ready claim in the same conversation as soon as a live check contradicts it.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- When a tool needs a login only the user can complete, ask the user to log in first and then rerun the canary yourself.

- When the only canary costs money, use the cheapest harmless read the tool offers and say that the full path is still untested.
