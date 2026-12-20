---
name: agent-reach
description: Agent Reach kanal publik saja untuk Zulfan — cari/baca konten publik X, Reddit, YouTube, Bilibili, GitHub, RSS, web. DILARANG menyalin sesi login Chrome, login, cookie, atau kanal yang butuh akun.
---

# Agent Reach — kanal publik saja (aturan lokal Zulfan 17 Des 2026)

Repo: https://github.com/Panniantong/Agent-Reach — terpasang di folder ini, JANGAN `pip install agent-reach` (nama PyPI milik paket lain).

## Gerbang wajib (mengalahkan README upstream)
- Hanya kanal publik tanpa login: `--backend public-web` bila tersedia, GitHub publik, RSS, web publik, YouTube publik.
- DILARANG: `login`, `--import-existing`, menyalin sesi/cookie Chrome, OpenCLI browser-session, kanal Xiaohongshu/Instagram/Facebook/LinkedIn/Boss yang butuh sesi, transkripsi berbayar/API key.
- Bila hasil minta NEED_LOGIN/NEED_SETUP berbayar: berhenti, laporkan, jangan login/bayar.
- Read-only: tidak posting/komentar/like/DM.

## Jalan
```bash
cd ~/workspace/custom-skills/agent-reach
PYTHONPATH=. .venv/bin/python -m agent_reach.cli channels
PYTHONPATH=. .venv/bin/python -m agent_reach.cli github search "<query>" --limit 5
PYTHONPATH=. .venv/bin/python -m agent_reach.cli read <url-publik> --backend public-web
```
Detail upstream: `agent_reach/skill/SKILL_en.md` — bagian login/sesi di sana TIDAK berlaku untuk Zulfan.
