# Epic Seven Reference — untuk Hollow Crown Zulfan

Referensi pola, bukan salinan aset. Jangan pakai art, nama, ikon, atau screenshot Epic Seven di game. Ambil prinsip layout, grounding, hierarki, dan rasa premiumnya.

## Inti yang membuat Epic Seven terlihat bagus
1. **Playable animation 2D**: sprite anime hand-drawn, idle bernapas, attack pose, skill cut-in close-up, layar gelap saat ultimate.
2. **Satu figur konsisten**: lobby, kartu, poster tampak depan; battle tampak samping hadap-hadapan.
3. **Grounding**: kaki, kursi, meja kontak lantai, bayangan ellips gelap tepat di titik kontak, perspektif skala jauh kecil dekat besar.
4. **UI tepi, pusat bersih**: profil kiri atas, currency/setting kanan atas, menu kecil tepi, pusat untuk hero/scene. Tidak ada list hero menutupi tengah, tidak ada nama hero melayang di lobby.
5. **Warna**: latar gelap hangat, emas aksen, warna elemen jenuh, teks putih/bone, panel semi transparan gelap.
6. **Tipografi**: judul serif fantasy letterspaced foil emas, UI sans bersih kecil, angka tabular.

## Lobby
- Scene ruangan hidup: tavern/akademi, bar/rak buku latar, lilin, makanan/buku di meja.
- Empat hero formasi duduk melingkari meja bundar tengah, kursi tiap sisi, hero depan lebih besar, belakang lebih kecil.
- Kursi dan meja satu gaya lukisan dengan background, bukan vektor primitif terpisah. Kaki kursi/meja menyentuh lantai, bayangan kontak.
- Ganti formasi = hero duduk ikut ganti.
- Menu: kiri Sanctuary/Event/Shop kecil, kanan Episode/Battle/Summon/Shop, bawah Quick Menu favorit kecil.
- Tanpa nama hero, tanpa list hero tengah kanan.

## Battle
- Landscape, party kiri menghadap kanan, musuh kanan menghadap kiri, formasi depan/belakang.
- Kaki semua unit di garis lantai arena, origin sprite di kaki, trim transparan bawah, bayangan kontak.
- Turn order bar tepi, skill 3 tombol bawah, soul burn bar bawah, target tap musuh, AoE semua.
- Skill: cast pose, proyektil/efek elemen, impact sinkron damage, ultimate cut-in figur depan layar gelap.
- Label HP kecil di bawah unit, tidak bertumpuk.

## Formasi
- Grid depan/belakang, ketuk/seret tukar, preset, pratinjau musuh, tersimpan.
- Depan tank, tengah damage, belakang healer. Bonus posisi jelas.

## Kartu hero
- Potret tampak depan besar, frame rarity emas, bintang, ikon elemen + class, level, nama di kartu saja.
- Journal grid potret lingkaran, filter class kanan, progress koleksi.

## Summon
- Banner list kiri vertikal, art hero besar kanan/tengah, pity progress, tombol x1/x10 bawah kanan, currency atas.
- Animasi gacha flash, sinar rarity, flip kartu depan.

## Shop dan stage
- Shop grid medali ikon senjata/armor/item satu set, ring rarity, harga jelas.
- Stage/Episode list ilustrasi tiap stage, cerita mulai saat klik stage, reward threshold, tombol bawah.

## Checklist QC sebelum kirim ke Zulfan
- [ ] Lobby: 4 hero duduk melingkari meja, kursi bagus menyatu background, kaki kursi/meja napak, tanpa nama hero, tanpa list tengah kanan.
- [ ] Battle: kaki napak lantai, hadap-hadapan, formasi terbaca, skill sinkron impact.
- [ ] Kartu/poster/lobby depan, battle samping.
- [ ] Title poster full, logo utuh tidak terpotong portrait dan landscape.
- [ ] Loading premium, fade gelap sebelum lobby, cerita klik stage.
- [ ] UI tepi kecil, pusat bersih, profil kiri atas, setting kanan atas.
- [ ] Screenshot portrait + landscape + crop kaki, 0 console error.
- [ ] Standar bagus/perfect, bukan lumayan. Bila kursi masih primitif, cari/generate aset kursi lukisan.

Sumber pola: halaman resmi STOVE Epic Seven Origin update, App Store Epic Seven, screenshot publik lobby tavern/summon/journal. Aset berhak cipta tidak disalin.

## Pengukuran screenshot publik (15 Des 2026, 23 shot)
Referensi internal: `~/workspace/epic-seven-reference-shots/` (CONTACT-SHEET.jpg, ANALISIS-TERUKUR.md, MANIFEST.json). Jangan pakai screenshot/asetnya di game.

### Lobby — angka wajib
- Horizon ruangan 40–45% tinggi; lantai foreground ±55% bawah. Bila background jendela/dinding turun sampai >60% tinggi, geser/zoom background ke atas atau ganti background — hero akan selalu terasa raksasa menempel dinding.
- Hero duduk depan 0,28–0,32H landscape, 0,16–0,19H portrait; belakang 0,72× depan. Lebar hero depan ≤15% W landscape.
- Meja lebar 0,24–0,30W landscape; kelompok x 0,24–0,76; kaki depan 0,84–0,88H, belakang 0,70–0,74H.
- Kursi ≤55% tinggi hero duduk, warna kayu menyatu lantai; dilarang takhta/sofa besar.
- DILARANG disc/karpet/lingkaran rune berwarna kontras di bawah kelompok, termasuk bawaan background: bila background punya lingkaran rune ungu besar, tutup dengan lantai hangat, geser crop, atau ganti background. Bayangan kontak hanya cokelat-hitam alpha ≤0,26 berlapis tepi lunak, lebar ≤1,1× kursi, tanpa garis tepi.
- Tanpa senjata, tanpa nama hero, tanpa list hero di lobby (aturan Zulfan, lebih ketat dari E7).
- UI: menu kiri ≤9% W, menu kanan ≤16% W, pusat 55%×60% bebas panel.

### Layar lain — angka
- Battle: unit 12–20% H, lantai arena 50–60% bawah, skill bulat kanan bawah, turn order tepi.
- Summon: art hero 75–95% H, rail banner kanan 18–22% W, tombol x1/x10 hijau bawah art.
- Journal: grid tengah 52–58% W, sel portrait 6–8% W, nav kiri ±17%, filter class kanan ±15%.
- Shop: NPC kiri 20–24% W, daftar kanan 62–68%, baris 10–12% H, Buy hijau kanan.
- Stage: daftar episode kiri 20–24%, kartu stage ilustrasi mengikuti jalur peta.
- Formasi: hero 32–45% H, outline diamond emas hanya slot terpilih, roster kanan 16–20% W, CP besar kiri bawah.
- Loading/title: logo 42–52% W tengah, progress kecil di 92% H, tanpa panel.
- Warna: cokelat-hitam hangat + navy panel + emas frame; hijau hanya aksi positif; ungu hanya rarity/banner, tidak pernah bidang lantai.
