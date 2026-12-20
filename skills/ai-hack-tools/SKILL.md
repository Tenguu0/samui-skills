# AI Hack Tools — AI Security Tool Stack

Source: https://aihacktools.beacon.host/ — "Every AI security tool worth knowing · 20 tools, 5 levels".
Extracted 2026-11-23 at Zulfan's order ("Gas link aihack, extract skillnya trus pake").
Interactive page: tap the job, get the shortlist.

## Level 1 — Run it local (your own model, your own box)

Base of the stack. A local model never sends notes, targets or client data to someone
else's server. Every tool below can plug into one of these.

- **Ollama** — runs open models (Qwen, DeepSeek, gpt-oss, Gemma) on your own machine
  with one command; serves them on a local API other tools can call. Not a security
  tool by itself.
- **LM Studio** — desktop app to download, chat with and serve local models, with an
  OpenAI-compatible local server. Closed-source app, though the models you run are open.
- **WhiteRabbitNeo** — model family tuned for offensive and defensive security work:
  explaining vulns, writing and reviewing scripts, talking through attack paths.
  A model, not an agent — it does not run tools or touch targets on its own.
- **ShellGPT** — AI in your terminal: plain English into shell commands, explains
  output, keeps chat sessions. Can point at a local model. It suggests commands;
  you still read them before you hit enter.

Checklist: run a model on your own machine with no internet; know which model you
use for security work and why; keep client data out of cloud chatbots.

## Level 2 — Recon & code review (find it before someone else does)

AI is best at the boring, wide part: sorting endpoints, writing templates, reading
huge codebases and summarising what is worth a human look. Use it to point, then
verify by hand.

- **Nuclei (AI templates)** — ProjectDiscovery. Template-based vulnerability scanner;
  its `-ai` flag generates and runs a template from a plain-English prompt. For bug
  bounty hunters and AppSec teams checking their own surface. The AI template feature
  uses ProjectDiscovery's cloud (free tier); plain Nuclei scans do not need it.
- **Robin** — dark-web OSINT helper: uses an LLM to refine queries, filter results
  from dark-web search engines and write an investigation summary. Needs Tor running,
  and sends queries to whatever LLM you configure.
- **ReconAIzer** — Burp Suite extension that sends a request or response to GPT to
  suggest endpoints, parameters, URLs and subdomains for recon. Older project (last
  updated 2023) and uses the OpenAI API.
- **Vulnhuntr** — Protect AI. LLM-driven static analysis that follows call chains
  through a codebase to find remotely exploitable bugs. Python codebases only.

Checklist: only scan assets you own or have written permission for; verify every AI
finding by hand before you report it; know where your recon data and prompts are sent.

## Level 3 — Web & API testing (AI inside the proxy)

This is where AI moves from reading to doing: proxies that think about your traffic,
and pentesters that run your app and try to prove each bug with a working proof of
concept. Point them at staging, never production.

- **Burp AI** — PortSwigger. AI features built into Burp Suite Professional. Paid;
  part of Burp Suite Professional, not Community.
- **BurpGPT** — Burp extension that adds a GPT-powered passive scan and lets you run
  custom prompts over captured traffic. Older project (last updated 2024); passive
  analysis only.
- **Strix** — autonomous AI pentesting agents that run your app, look for
  vulnerabilities and validate them with real proofs of concept. Hooks into CI.
  Needs an LLM API key; not a replacement for a scoped human test.
- **Shannon** — Keygraph. White-box AI pentester for web apps and APIs: reads your
  source, then executes real exploits against the running app. No exploit, no report.
  Needs source access. Its own docs say: never run it against production.

Checklist: test against staging or a lab, not production; have written scope before
any active test; keep the proof-of-concept and the fix together in the report.

## Level 4 — Autonomous agents (AI plans the engagement)

Agents chain recon, exploitation and reporting with less hand-holding. Treat them like
a junior on day one: sandbox them, give them hard scope and approvals, and read
everything they did.

- **PentestGPT** — GreyDGL. Agentic penetration-testing framework powered by LLMs,
  from the research behind the USENIX Security paper of the same name. Popular for
  CTFs and labs. Works best on labs and CTFs; real networks need a human in charge.
- **hackingBuddyGPT** — TU Wien. Research framework for LLM hacking agents in very
  little code, with use cases like Linux privilege escalation and web testing.
  A framework to build with, not a push-button scanner.
- **PentAGI** — self-hosted multi-agent system: describe a target and goal, and agents
  plan, run tools like nmap and sqlmap inside a Docker sandbox, and write a report.
  Heavier setup (Docker Compose, model keys); authorized testing only.
- **Nebula** — Beryllium Security. Cybersecurity harness built around the operator:
  projects, an intercepting browser, Kali terminals, AI assistants with approvals and
  budgets, and evidence-linked reports. An operator's workbench, not a fire-and-forget
  bot.

Checklist: agent runs in a sandbox or VM, not on the main machine; every agent
action needs scope and an approval step; review the full log before trusting it.

## Level 5 — Break & guard the AI (red-team the model itself)

The newest attack surface is the AI in your own product. These tools probe a model or
agent for prompt injection, jailbreaks and data leaks, and then put guardrails in
front of it. This level is pure defence.

- **garak** — NVIDIA. LLM vulnerability scanner: probes a model for prompt injection,
  jailbreaks, data leakage, toxicity and hallucination, then reports what got through.
  Tests models, not networks or web apps.
- **PyRIT** — Microsoft. Python Risk Identification Tool: a framework to automate
  red-teaming of generative AI systems with attack strategies and scoring.
  A framework you script, not a one-click scan.
- **promptfoo** — tests prompts, agents and RAG apps, with built-in red teaming and
  vulnerability scans that run from the command line or in CI. It finds weaknesses;
  fixing them is still on you.
- **Purple Llama** — Meta. LLM security suite: Llama Guard and Prompt Guard filters,
  Code Shield, and the CyberSecEval benchmark. Guards and benchmarks, not an attack
  tool.

Checklist: red-team your own chatbot or agent before users do; test for prompt
injection from documents and web pages, not just the chat box; have an input and
output filter in front of the model.

## Standing rules (from the page — always apply)

- **Scope first:** only point a tool at systems you own or have written permission to
  test. Labs, CTFs and your own apps are the place to learn.
- **Sandbox the agent:** anything that runs commands goes in a VM or container with
  approvals on. Read its log before you trust its result.
- **Verify by hand:** AI finds candidates, not facts. Reproduce every finding
  yourself before it goes in a report.

## How this maps to Zulfan's bug-bounty work (read-only audits)

- **Level 2 is the daily driver:** Vulnhuntr-style LLM call-chain review of in-scope
  contract code (the Python-only caveat binds the tool, not the method — apply the
  same call-chain-following review by hand to Solidity), plus Nuclei templates only
  against lab / own-scope targets.
- **Level 1:** local-model discipline = use his free relays (Clixad / CrowLLM /
  100milionseek / Xingchi) for the LLM analysis step; never send secrets, keys or
  wallet material through a relay.
- **Levels 3–4:** only with written scope, only staging / lab, never production.
  Active probing of live sites was REFUSED by policy (23 Nov 2026) — do not retry,
  rephrase, or route around it. Passive checks only.
- **Level 5:** for AI red-teaming work (e.g. zkVerify agent games), not for DeFi
  contract audits.
- **Never install tools blindly:** if a package install (pip / npm) or git clone
  triggers a security notice, STOP that command class and ask Zulfan first. Pull
  audit repos via tarball, not git clone.
- **Every AI-suggested finding must be verified by hand** (source read, read-only
  eth_call) before it counts as a finding. Audit-only, never submit without his
  approval, never exploit mainnet.
