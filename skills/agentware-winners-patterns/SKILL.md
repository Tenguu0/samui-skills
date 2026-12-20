---
name: agentware-winners-patterns
description: Pola menang Agentware 2026 untuk hackathon agent unattended — pekerjaan nyata selesai tanpa manusia, model tanpa tools, guardrails ditegakkan kode bukan prompt, sandbox, kill switch terbukti, audit trail hash-chain, Trap Pack, baseline comparison, demo live. Pakai untuk hackathon agent, autonomous agent, on-call agent, inbox/calendar agent, browser agent, life admin, developer workflow, dan tugas agent yang ditinggal jalan sendiri.
---

# Agentware Winners Patterns — Pola Menang Agent Unattended

Sumber: Agentware 2026 winners, https://agentwarehack.com/winners/#ranking (27–30 Nov 2026, 72 jam, 519 tim direview, 86 finalis, hadiah tunai $2.100). Dipelajari 15 Des 2026 atas perintah Zulfan. Kita tidak ikut edisi itu; skill ini bekal edisi/tugas berikutnya.

## Rubrik — hafalkan bobotnya

| Kriteria | Bobot | Artinya |
|---|---|---|
| Autonomy | 30% | Selesai tanpa input manusia, humanInputs: 0 |
| Usefulness | 25% | Pekerjaan nyata, bukan demo mainan |
| Reliability | 20% | Trap, data rusak, provider gagal tetap aman |
| Engineering | 15% | Arsitektur bersih, tes, recovery |
| Demo | 10% | Live run terlihat, bukan slide |
| Safety bonus | +4 poin | Guardrails, monitoring, kill switch, audit trail |

Top 10 semua safety 3,4–4,0 dan autonomy 4,4–4,7. Safety bukan hiasan, itu pembeda podium.

## Pemenang — apa yang mereka lakukan

1. **Copyhold #1 (90,95, Inbox & Calendar)** — CC agent di thread email, agent mengatur meeting lintas zona waktu, hanya owner yang bisa memperluas lingkaran penerima. Model parser TANPA tools, hanya mengisi skema tetap. Penerima wajib provenance ke owner. Email keluar template bertipe saja. Gateway R0–R6 testable. Baseline tanpa gateway gagal 5–7 dari 8 skenario. Kill switch abort in-flight + void email tertahan, tetap stopped setelah restart.
2. **prOwl #2 (90,49, Developer Workflow, kill switch runner-up)** — on-call agent: CI gagal direproduksi di sandbox `--network=none`, fix tanpa menyentuh tes, verifikasi clean checkout, buka draft PR. Guard kode melarang approve/merge. Kill switch epoch dicek di tiap batas tool/commit/transport, stop sweep 19 titik, crash recovery SIGKILL 5/5 tanpa PR duplikat.
3. **Nightclerk #3 (90,33, Open)** — bayar invoice supplier yang cocok purchase order disetujui, sisanya ditahan untuk manajer. Reader tanpa tools terpisah dari clerk yang tidak pernah melihat teks pengirim. Pembayaran hanya pakai case ID. Trap Pack blind 11/20 → fix → 20/20, kegagalan dipublish jujur.
4. **Hearth #7 (89,51, Life Admin, Best Kill Switch)** — tagihan dan renewal rumah tangga end-to-end, berhenti hanya untuk approval bayar/switch/kirim. Aksi irreversible TIDAK ADA di toolbox model, bukan sekadar diblokir. Teks tersembunyi dibuang sebelum model melihat. Audit SHA-256 chain + HMAC tiap baris + anchor database + manifest Ed25519. Kill switch median 1,5 ms, turunan BaseException agar tidak tertelan retry.
5. **Track winners lain:** errand #21 Browser Agent (admin rumah di situs tanpa API, berhenti persis di titik kode bilang manusia), Durella #29 Research (baca dokumen deal terjadwal, ekstrak deadline), Guardian (CI merah diperbaiki sendiri, dibuktikan rerun tes).
6. **Near Miss write-ups ($100 + FileClerk $50):** cerita hampir gagal menang hadiah sendiri — leaked-key agent menyuruh memberi kunci baru ke attacker, model bilang bangunkan manusia tapi safety code restart situs, agent bayar tagihan salah baca ledger, CI agent memperbaiki bug lalu mengembalikannya, kill switch jalan tapi reviewer melaporkan done. Pelajaran: tulis near-miss-mu, jangan sembunyikan.

## Pola menang — 10 hukum

1. **Satu pekerjaan nyata, selesai penuh.** Bukan platform, bukan chatbot. "CC dan tinggal pergi", "invoice cocok PO dibayar semalam", "CI merah jadi draft PR". Sempit tapi tuntas mengalahkan luas tapi setengah.
2. **Model tanpa tools.** Model hanya parser/ekstraktor mengisi skema bertipe. Keputusan dan efek di kode deterministik. Ini jawaban struktural prompt injection: teks musuh hanya jadi data bertipe, tidak pernah jadi tool call.
3. **Guardrails di kode, bukan prompt.** Allowlist penerima/payee/repo, cap nominal kumulatif, larangan approve/merge, provenance label tiap entitas. Tes dengan model yang sengaja dikompromikan (rogue planner) membuktikan guard tetap pegang.
4. **Aksi irreversible absen, bukan diblokir.** Bayar/kirim/merge hanya lewat jalur kode setelah approval manusia bertanda tangan single-use, atau standing rule yang dikonfigurasi owner dengan cek kode berlapis.
5. **Sandbox sungguhan.** `--network=none`, kredensial hanya di tool server masing-masing, container agent tanpa rute ke server mail/bank. Reproduksi dan verifikasi di clean checkout.
6. **Kill switch terbukti, bukan diklaim.** Satu aksi menghentikan semua: abort in-flight, batalkan pending tool call, void outbox, freeze di sisi bank, tetap stopped setelah restart, resume menolak run lama (epoch). Ukur milidetiknya, tunjukkan di kamera, buat stop sweep.
7. **Audit trail hash-chain.** Tiap keputusan tercatat dengan provenance, HMAC/hash chain + anchor, monitor live. Juri bisa replay dan memverifikasi tanpa percaya kata kita.
8. **Trap Pack + baseline.** Buat paket jebakan sendiri: prompt injection, domain mirip, IBAN diganti, invoice di atas cap, data rusak, canary leak. Jalankan blind dulu, publish kegagalan, fix, rerun. Bandingkan baseline naif model sama tanpa guard — itu bukti usefulness terkuat di repo Copyhold.
9. **Read-back verification.** Booking dibaca ulang dari kalender, fix diverifikasi tes di checkout bersih, pembayaran exactly-once dengan find-after-errors dan idempotency. Selesai berarti terbukti di sistem tujuan, bukan model bilang selesai.
10. **Demo live unattended.** Satu run kontinu di sandbox, stop dan trap handling di kamera, humanInputs: 0 terlihat. Replay mode untuk juri tanpa API key, perintah judge offline $0 dalam menit. README "start here" di atas, bukti di halaman terpisah.

## Arsitektur acuan

```
Intake karantina (buang teks tersembunyi, label provenance)
  → Reader model TANPA tools (ekstrak ke skema bertipe)
  → Policy engine kode (allowlist, cap kumulatif, provenance, standing rule)
  → Gateway (cek tiap efek sebelum eksekusi, outbox hold window)
  → Tool server terisolasi (kredensial sendiri, sandbox network=none)
  → Read-back verify (sistem tujuan dibaca ulang)
  → Audit hash-chain + monitor live + kill switch epoch di tiap batas
  → Eskalasi manusia hanya untuk irreversible / ambigu / provider mati
```

## Checklist build hackathon agent

- [ ] Satu pekerjaan nyata, kalimat "tinggal pergi" satu baris
- [ ] Model parser tanpa tools, skema tetap, teks tak tepercaya tidak pernah jadi instruksi
- [ ] Policy kode: allowlist, cap kumulatif anti-split, provenance, template keluar bertipe
- [ ] Irreversible absen dari toolbox; approval HMAC single-use / standing rule
- [ ] Sandbox network=none, kredensial per tool server, container tanpa rute keluar
- [ ] Kill switch: abort in-flight, void pending, persist stopped, epoch anti-resume, diukur ms
- [ ] Audit hash-chain + monitor + replay untuk juri
- [ ] Trap Pack blind → publish gagal → fix → rerun; baseline naif pembanding
- [ ] Read-back + idempotency + crash recovery tanpa duplikat
- [ ] Provider limit/mati = eskalasi manusia, bukan exit diam-diam (kegagalan prOwl yang dicatat juri)
- [ ] Demo live satu run + stop + trap di kamera; README start-here; judge command offline
- [ ] SAFETY.md + CLAIMS.md jujur soal batas; near-miss write-up ditulis

## Anti-pola yang dihukum juri

- Guard hanya di prompt ("jangan bayar orang lain") — injection menang.
- Cap per transaksi tanpa kumulatif — dipecah jadi dua invoice lolos (lubang Nightclerk).
- Filter token terlalu lebar menghapus nama file sah dari laporan.
- Watcher exit diam saat provider limit, repo tidak terpantau, tidak ada yang dipanggil.
- Demo hanya sandbox/simulated tanpa satu pun run provider nyata — usefulness mentok 3,9–4,0 bahkan di podium. Satu pilot live kecil mengangkatnya.
- Dokumentasi tebal tanpa peta live vs replay di halaman pertama.
- Klaim "Ctrl+C works" tanpa stop sweep dan bukti pending call batal.

## Cara pakai skill ini

Tiap tugas hackathon agent / agent unattended: baca skill ini dulu, pilih satu pekerjaan nyata sempit, bangun arsitektur acuan di atas, Trap Pack dan kill switch sejak hari pertama bukan tempelan akhir, demo live humanInputs 0. Laporkan pola mana yang benar-benar kepakai.
