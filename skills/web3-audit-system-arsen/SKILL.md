---
name: web3-audit-system-arsen
description: Sistem audit keamanan Web3 dari thread Arsen (@arsen_bt, 16 Des 2026) — fondasi smart contract, workflow AI per arsitektur, fuzzing invariant terus-menerus, threat modeling realistis, desain sistem sederhana, OpSec full-stack. Pakai untuk audit bug bounty DeFi/Web3 Zulfan.
---

# Web3 Audit System — Arsen

Sumber: thread https://x.com/arsen_bt/status/2133229666886623460 (9 postingan, dibaca 17 Des 2026). Klaim penghasilan $120k+, 100+ audit, dan "fuzzing mengungkap 90% bug" TIDAK terverifikasi — jangan jadikan janji hasil.

## Urutan kerja tiap audit
1. **Fondasi dulu, jangan dilompati.** Pahami arsitektur + model akuntansi proyek sebelum cari bug: aset apa, siapa memegang, invariant apa yang tidak boleh rusak, kontrol akses siapa saja, pola aman yang dipakai. Tulis invariant list eksplisit.
2. **Audit manual + pengujian menyeluruh** terhadap invariant list itu, bukan baca kode acak.
3. **Workflow AI per arsitektur ("team of weapons")**: bangun prompt/toolchain AI yang disesuaikan arsitektur proyek ini — memeriksa setiap perubahan/commit, mencari bug, memverifikasi invariant, menghasilkan laporan terstruktur. AI mempercepat dan menangkap pola yang terlewat manusia; hasil AI wajib diverifikasi manual + PoC sebelum submit.
4. **Fuzzing scalable**: invariant penting jadi properti fuzz (Foundry invariant/Echidna/Medusa), jalankan terus-menerus selama audit, counterexample yang bisa ditindaklanjuti = kandidat temuan. Simpan corpus + seed agar bisa diulang.
5. **Threat model realistis**: asumsikan semua komponen bisa diretas. Petakan state, aset, asumsi, aktor (user, keeper, admin, oracle, laptop/server operator), kepercayaan, permukaan serangan. Prioritaskan risiko realistis yang bisa dieksploitasi, bukan teoretis.
6. **Kesederhanaan = fitur keamanan**: tiap integrasi, jalur upgrade, dan hak istimewa adalah permukaan serangan. Audit khusus titik-titik itu; kegagalan harus lokal, komponen terpisah.
7. **Full stack + OpSec**: keamanan bukan cuma kontrak — phishing, malware, kunci admin, keeper, frontend, RPC. Cek permukaan itu bila scope mengizinkan.

## Aturan Zulfan yang tetap mengikat
- Audit-only, akun tes sendiri, tanpa data user lain, tanpa DoS, form resmi, tanpa disclosure sebelum fix.
- Program gratis saja (tanpa fee/deposit); submit hanya sesudah Zulfan menyetujui draf persis + PoC.
- Temuan tanpa PoC yang jalan = bukan temuan. Jangan submit slop.
- Katakan jujur peluang uangnya; audit tanpa High/Critical layak = $0, jangan dipoles.

## Workshop
- Workshop gratis Arsen, Rabu 13 Januari 13.00 ET (konteks 2027) = 14 Januari 2027 01.00 WIB, via workshop.arsen.ac. Syarat/deadline daftar tidak disebut di thread.
