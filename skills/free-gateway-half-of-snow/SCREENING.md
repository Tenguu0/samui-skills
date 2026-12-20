# Screening gateway/proxy AI gratis — @half_of_snow (19 Des 2026)

Sumber: https://x.com/half_of_snow/status/2133782234746310941 — Zulfan: "Pakai semua".
Aturan: yang aman dipakai, yang ToS/berisiko diskip dengan alasan. Tidak ada secret dimasukkan, tidak daftar akun baru, tidak pipe curl ke shell.

| # | Item | Keputusan | Bukti/alasan |
|---|---|---|---|
| 1 | CLIProxyAPI https://github.com/router-for-me/CLIProxyAPI | DISKIP install | MIT, ~59rb bintang, aktif. Tapi fungsi inti: OAuth langganan (Claude/Codex/Gemini/Grok) jadi API + rotasi multi-akun round-robin untuk menghindari rate limit. Token OAuth disimpan di disk, default bind semua interface. Risiko ToS/ban akun + permukaan serangan, manfaat nol tanpa akun langganan yang mau dirotasi. |
| 2 | muse-shim https://github.com/luckeyfaraday/muse-shim | DISKIP | MIT, 5 bintang, 9 commit, Python stdlib loopback 127.0.0.1:8787. Membaca ~/.codex/auth.json / login Claude Code / OpenRouter (diskip). Kecil, belum teruji, jalur OAuth langganan. |
| 3 | Pusula https://github.com/Ferhat-Yasinoglu/pusula | DISKIP | MIT, 24 bintang, 252 commit, Next.js besar: 375 provider, MITM/transparent proxy, browser-pool, MCP 110 tools, dashboard+API satu port 20128, heap coding agent 8-12GB. Terlalu besar/berisiko untuk VM 6GB, klaim 1,62B token gratis tidak terverifikasi. |
| 4 | PeaProxy https://github.com/ks1686/peaproxy | DISKIP | MIT, 5 bintang, 319 commit, 64 rilis. README sendiri: subscription OAuth may violate provider terms, can ban account; ada Claude OAuth cloak (billing header+CLI identity). Jalur API-key resmi sudah tercover connector yang ada. |
| 5 | OpenProxy https://github.com/quangdang46/openproxy | DISKIP | MIT, 37 bintang, 1449 commit, Rust. Install resmi curl|sh (dilarang), belum ada rilis GitHub, fitur cookie-session web-login, MITM, tunnel, browser MCP Chromium. Belum matang + berisiko. |
| 6a | Google Gemini AI Studio https://aistudio.google.com/ | DIPAKAI (sudah ada) | Connector custom.gemini sudah terdaftar. Tes 19 Des 2026: gemini.py models sukses, katalog berisi gemini-2.5-flash, gemini-3-flash-preview, gemma-4 dll. Free tier, tanpa kartu. Catatan: konten free tier bisa dipakai Google untuk training — jangan kirim data sensitif. |
| 6b | OpenRouter https://openrouter.ai/ | DISKIP — konflik aturan | Zulfan sebelumnya skip OpenRouter companion lama. "Pakai semua" belum cukup bukti aturan itu dicabut. Butuh konfirmasi eksplisit Zulfan untuk mengaktifkan. |
| 7a | Kilo Gateway https://kilo.ai | DIPAKAI terbatas | Endpoint https://ai-gateway.kilo.ai/api/v1/models terverifikasi live 19 Des 2026 tanpa key: kilo-auto/free isFree=true, pricing 0. Batas anonim 200 req/jam/IP. PERINGATAN endpoint sendiri: mayTrainOnYourPrompts=true, prompt bisa dilog upstream — hanya prompt non-sensitif, bukan data Zulfan/wallet/rahasia. |
| 7b | Cloudflare Workers AI https://developers.cloudflare.com/workers-ai/ | BELUM — butuh akun Zulfan | Resmi, 10.000 Neurons/hari gratis, tanpa kartu. Tidak ada connector Cloudflare tersimpan. Butuh Zulfan daftar/login Cloudflare + buat API token, masuk lewat Secure Vault (jangan chat). Langkah di SKILL.md. |
| 8a | gongyizhan https://gongyizhan.com/ | DISKIP (referensi saja) | Direktori 66 relay publik komunitas, 40 homepage hidup saat dicek. Relay pihak ketiga tidak dikenal: prompt bisa dilog/dijual, kuota dari pool langganan orang. Jangan kirim prompt/data Zulfan. |
| 8b | free-newapi https://github.com/kirito8/free-newapi | DISKIP (referensi saja) | MIT, 447 bintang, hanya daftar/direktori, bukan gateway. README sendiri memperingatkan relay komunitas bisa掺水/跑路/降级, jangan kirim data pribadi/sensitif, jangan ikat akun utama. |

## Kesimpulan
Yang benar-benar kepakai: Gemini AI Studio (connector lama, terverifikasi) + Kilo Gateway free anonim (non-sensitif saja).
Gateway lokal 1-5 semuanya bertumpu OAuth langganan/rotasi multi-akun/cookie-session = risiko ban + credential di disk; tidak diinstall.
Cloudflare menunggu akun/token Zulfan via Secure Vault. OpenRouter menunggu pencabutan aturan skip secara eksplisit.

## Update 19 Des 2026 08:30 WIB
- Cloudflare Workers AI TERHUBUNG + TERUJI: connector `custom.cloudflare-workers-ai`, account b68f0bb54187f10eefa3c9348158c358, models + chat Llama 3.1 8B sukses (0,31 Neurons dari 10.000/hari).
- OpenRouter TERHUBUNG + TERUJI: connector `custom.openrouter`, aturan skip dicabut Zulfan ("Gas aj semuanya"), key valid usage 0 free tier, 439 model 13 free, model free kena 429 saat dites. Hanya model `:free`.
- CLIProxyAPI/muse-shim/PeaProxy: Zulfan memerintahkan gas 08:29 WIB sesudah risiko ban akun langganan dijelaskan, lalu menjawab eksplisit 08:32 WIB "Tetap gas install + jalan lokal kosong" sesudah peringatan risiko eksekusi repo. Go 1.26.10 dipasang di `~/workspace/gateways/go/`, ketiganya dibuild dari source dan diuji kosong bind 127.0.0.1 saja lalu dimatikan (19 Des 08:43 WIB): CLIProxyAPI bin-cliproxyapi port 18317 / 200 + /v1/models 200 kosong; PeaProxy bin-peaproxy port 18318 UI 200 + /admin/health 200 + /v1/models 200 kosong; muse-shim port 18787 /health 200. Belum ada akun tersambung, auth file tidak dibaca, token/cookie tidak dimasukkan. Tanpa akun tidak ada model. Jangan sambungkan akun langganan tanpa keputusan eksplisit berikutnya.
