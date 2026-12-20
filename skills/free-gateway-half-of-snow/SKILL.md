# Free Gateway — half_of_snow (screening 19 Des 2026, update 19 Des 08:30 WIB)

Baca SCREENING.md di folder ini dulu.

## Jalur resmi yang terhubung dan teruji
1. **Google Gemini AI Studio** — connector `custom.gemini`, key di Secure Vault.
```sh
python3 ~/workspace/custom-connectors/custom.gemini/bin/gemini.py models
```
Free tier bisa dipakai Google untuk training. Jangan kirim secret/wallet/data sensitif.

2. **Kilo Gateway free anonim** — `https://ai-gateway.kilo.ai/api/v1`, model `kilo-auto/free`, 200 req/jam/IP, prompt bisa dilog/dipakai training upstream. Non-sensitif SAJA.

3. **Cloudflare Workers AI** — connector `custom.cloudflare-workers-ai` TERHUBUNG dan TERUJI 19 Des 2026 (models + chat Llama 3.1 8B, 0,31 Neurons). Account ID b68f0bb54187f10eefa3c9348158c358. Helper `~/workspace/custom-connectors/custom.cloudflare-workers-ai/bin/cfai.py models|chat`. Jatah gratis 10.000 Neurons/hari, pantau usage.neurons.

4. **OpenRouter** — connector `custom.openrouter` TERHUBUNG dan TERUJI 19 Des 2026 (key valid usage 0 free tier, 439 model 13 free). Aturan skip lama DICABUT Zulfan 19 Des "Gas aj semuanya". Helper `~/workspace/custom-connectors/custom.openrouter/bin/openrouter.py key|models|chat`. Hanya model `:free` kecuali Zulfan setuju berbayar; 429 = stop, jangan retry loop.

## CLIProxyAPI / muse-shim / PeaProxy — perintah Zulfan 19 Des 08:29 WIB
Zulfan memerintahkan "Gas aj cliproxy, mus-him peaproxy" sesudah dijelaskan risiko ban akun langganan provider.
Status 19 Des 08:43 WIB: Zulfan menjawab eksplisit 08:32 WIB "Tetap gas install + jalan lokal kosong" sesudah peringatan risiko eksekusi repo. Go 1.26.10 dipasang di `~/workspace/gateways/go/`. Ketiganya dibuild dari source clone dan diuji jalan kosong bind HANYA 127.0.0.1, lalu semua proses dimatikan:
- CLIProxyAPI 4bcc50d → `~/workspace/gateways/bin-cliproxyapi` (114MB), config `run-cliproxy/config.yaml` host 127.0.0.1 port 18317, GET / 200, GET /v1/models 200 data kosong.
- PeaProxy f40b279 → `~/workspace/gateways/bin-peaproxy` (18MB), serve --bind 127.0.0.1 --port 18318, UI / 200, /admin/health 200, /v1/models 200 data kosong.
- muse-shim f98e97f → Python stdlib, `python3 muse_shim.py auto --host 127.0.0.1 --port 18787 --no-model-discovery` dengan HOME kosong, /health 200 ok, /models 404 (katalog hanya lewat Muse /model).
BELUM ada akun tersambung, tidak ada auth file dibaca, tidak ada token/cookie dimasukkan. Tanpa akun, ketiganya tidak punya model untuk dipakai.
JANGAN sambungkan akun langganan apa pun (ChatGPT/Claude/Gemini/Codex/dll) tanpa keputusan eksplisit berikutnya dari Zulfan. Ban risk = akun langganan provider itu, bukan akun Muse.
Build ulang Go butuh TMPDIR di workspace (TMPDIR=$HOME/workspace/gateways/tmp), /tmp VM gampang penuh.

## Tetap dilarang
Pusula (terlalu besar/MITM), OpenProxy (curl|sh, cookie-session, MITM), relay publik gongyizhan/free-newapi (prompt dilog pihak tak dikenal).
