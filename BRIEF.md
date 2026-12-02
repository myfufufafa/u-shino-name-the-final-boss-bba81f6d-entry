# BRIEF — u-shino-name-the-final-boss-bba81f6d: Name the Final Boss

## A. Bounty

- Slug: u-shino-name-the-final-boss-bba81f6d
- Judul: Name the Final Boss
- Hadiah total: $2 (1st $0.70, 2nd $0.40, 3rd $0.30, 4th–5th $0.20, 6th–7th $0.10)
- Entries close (WIB): 4 Des 2026 09:20 WIB (02:20 UTC). Ronde blind berikutnya: 3 Des 2026 09:20 WIB (02:20:30 UTC).
- Gate RULES.txt: program menulis `/output/entry.txt`; sealed scorer: UTF-8, 1–60 karakter, bukan hanya whitespace. Juri: nama 1–3 kata, tidak ada yang lain.
- STRICT? (jumlah "STRICT" di RULES.txt): 0
- Jenis: teks (nama) — program/v1, main.py di root, LICENSE OSI (MIT dari kit init).
- Link requirements: https://make.fun/api/competitions/u-shino-name-the-final-boss-bba81f6d/requirements
- Link bounty: https://make.fun/bounty/u-shino-name-the-final-boss-bba81f6d
- Entry fee: tidak ada. Kuota: 10 submission/hari (10/10 tersisa saat build).

## B. Benchmark — riset papan (2 Des 2026 ~22:15 WIB, via GET /api/competitions/<slug>)

Skor leaderboard TIDAK diekspos API (blind rounds, metricsWithheld) — tidak ada
garis top-10 numerik yang bisa dibaca. Yang bisa dibaca: 483 submission,
296 judul berbeda. Dev board top-500 masuk final heat; karena field 483
< 500 kursi, setiap entry valid praktis lolos ke final heat — permainan
murni pairwise judge (Swiss 3 ronde + playoff top-9) di final.

Judul paling sering muncul (duplikat = entry byte-identik berbagi satu rate,
receipt lebih awal menang tie — duplikasi nama populer itu jebakan):

| Judul | Jumlah |
|---|---|
| Name the Final Boss (junk — program menulis judul bounty) | 105 |
| The Hollow Choir | 14 |
| The Ninth Silence | 11 |
| The Unmaking | 9 |
| The Last Lullaby | 6 |
| The Pale Verdict | 5 |
| The Last Verdict | 5 |
| The Ninth Bell | 4 |
| The Last Silence | 4 |
| The Last Liturgy | 4 |

Frekuensi kata di field (dari 483 judul): final 141 (mayoritas dari junk
"Name the Final Boss"), hollow 35, last 41, king 28, choir 27, silence 23,
ninth 19, unmaking 15, verdict 15, end 15, mother 13, pale 12, bell 11,
sun 9, lullaby 7, hour 6, teeth 5, grave 5, crown 8, throne 3, saint 3,
beneath 3, widow 4, dark 2, requiem 2 ("The Last Requiem", "The Bone
Requiem"), iron 1 ("Iron Tithe"), night 0, psalm 0, dirge 0, warden 0.

Kalimat wajib: "Entry ini mengalahkan juara 1 di papan ini karena namanya
bukan varian ke-15 dari template 'The + Hollow/Pale/Last + Noun' yang
membanjiri field — ia memakai citra pemakaman (requiem) yang hanya muncul
2x di 483 entry, dengan bobot besi yang terdengar berat saat diucapkan,
dan tetap 3 kata yang langsung terbaca sebagai nama boss terakhir."

## C. Motif dominan papan

- Motif dominan: "The + [kata sifat suram] + [kata benda abstrak]" — Hollow /
  Pale / Last / Ninth / Quiet / Starving + Choir / Silence / Verdict /
  Dark / Sun / Bell / Lullaby. Varian kedua: "Mother of X" / "X of Suns" /
  "She Who Ends". Varian ketiga: satu kata ciptaan bergaya fantasy
  (Threnvok, GRAVOK, Malachar the Unmade, Vexhar the Unmade).
- Kosakata / elemen yang menang (menurut brief juri): kata yang berat saat
  diucapkan keras, mudah diingat berhari-hari, menyiratkan skala/kuasa/
  ancaman tanpa menjelaskan dirinya.
- Apa yang DIHUKUM: (1) bukan nama boss / kalimat / slogan — kalah dari nama
  boss apa pun (kriteria juri #1); (2) 105 entry "Name the Final Boss"
  harfiah — bukan nama sama sekali; (3) kriteria juri #5 menghukum
  "blend of familiar fantasy or sci-fi name parts" — persis template
  Hollow/Pale/Last + nama ciptaan ala Malachar/Vexhar; (4) entry
  byte-identik berbagi rate dan receipt awal menang — menyalin nama populer
  (The Hollow Choir x14) tidak bisa menang.
- Apa yang BUKAN pembeda: panjang demi panjang ("Length for its own sake
  does not count"); kata "Final" di judul (141x, hampir semua junk).

## D. Gap ke top-10

- Garis top-10 kategori ini (judge/skor): TIDAK TERBACA — blind rounds,
  skor tidak diekspos. Yang diketahui: final heat = 500 kursi dev board,
  field 483, jadi semua entry valid masuk final; playoff = top-9 setelah
  3 ronde Swiss; hadiah = 7 tempat teratas.
- Skor yang harus dicapai entry kita: menang cukup banyak game pairwise
  melawan field yang 60%+ memakai template yang sama — pembeda = orisinalitas
  + bobot suara + mudah diingat, sesuai urutan kriteria juri.
- Vonis: LAYAK. Alasan kuantitatif: field 483 tapi hanya ~296 nama berbeda
  dan ~105 junk; motif pemenang potensial (requiem/iron) muncul ≤2x; entry
  valid otomatis masuk final heat (483 < 500 kursi). Risiko utama: juri
  model GLM flash, verdict tidak deterministik — satu nama hanya dapat
  satu peluang, bukan prediksi skor.

## E. Kandidat (K1 — 10 kandidat, duel berpasangan)

| # | Kandidat | Panjang | Premis | Detail konkret | Status + alasan eliminasi |
|---|---|---|---|---|---|
| 1 | The Iron Requiem | 16 byte, 3 kata | Misa pemakaman berbobot besi — pemakaman dunia, bukan satu orang | Requiem cuma 2x di field (Last/Bone Requiem); Iron cuma 1x (Iron Tithe); kombinasi keduanya 0x; konsonan keras + vokal panjang, berat diucapkan | PEMENANG — lihat duel di bawah |
| 2 | Iron Requiem | 12 byte, 2 kata | Bentuk telanjang #1, lebih pendek (tie-break byte lebih kecil) | Tanpa "The": lebih segar, lebih pendek | ELIMINASI — kalah duel vs #1: "The" memberi efek title-card pengumuman boss; saat diucapkan keras "THE Iron Requiem" mendarat lebih berat (kriteria #2). Tie-break byte hanya berlaku bila win rate sama persis |
| 3 | The Iron Dirge | 14 byte, 3 kata | Lagu pemakaman yang lebih pendek/padat | Dirge 0x di field — paling segar dari semua kandidat | FINALIS — kalah duel vs #1: Requiem lebih dikenal/diingat (kriteria #3, mendahului #5); skala requiem (misa untuk yang mati = dunia) lebih besar dari dirge (ratapan satu orang); juri menilai kriteria berurutan, memorabilitas dulu |
| 4 | The Starving Saint | 18 byte, 3 kata | Paradoks: kesucian yang melahap | Saint 3x di field (Gallows Saint x2, Saint of Rust); "Starving" sudah ada (Starving Dark) | ELIMINASI — ancaman tidak langsung (saint yang lapar = pasif); "Starving" sudah dipakai motif lain; kalah fit boss terakhir (kriteria #4) vs #1 |
| 5 | The First Grave | 15 byte, 3 kata | Paradoks asal-muasal: kuburan pertama = tempat kematian bermula | Grave 5x di field (Gravemother, Gravechoir x2, Grave Choir, Gravewaltz) | ELIMINASI — kuburan itu pasif, bukan ancaman; tidak menyiratkan kuasa (kriteria #4); kalah bobot suara vs #1 |
| 6 | The God Beneath | 15 byte, 3 kata | Ancaman di bawah dunia | Beneath 3x di field; "God" generik | ELIMINASI — "God" = bagian nama fantasy yang familier, dihukum kriteria #5; ancaman samar, kurang mudah diingat vs #1 |
| 7 | The Widow's Requiem | 19 byte, 3 kata | Karakter + lagu pemakaman | Widow 4x di field (Widow of Gravity/God/Everything, Widowed Sun) | ELIMINASI — berbagi kata "Requiem" dengan #1 tapi bentuk posesif melembutkan judul; lebih panjang; kalah memorabilitas vs #1 |
| 8 | The Final Psalm | 15 byte, 3 kata | Lagu suci penutup | Psalm 0x di field — kata sepenuhnya segar | ELIMINASI — psalm = lagu pujian, bukan untuk yang mati: fit boss terakhir lemah (kriteria #4); kata "Final" menjelaskan dirinya sendiri (melanggar "without explaining itself") |
| 9 | Warden of Ends | 14 byte, 3 kata | Penjaga segala akhir | Warden 0x, Ends segar | ELIMINASI — "Ends" abstrak, tidak konkret/diucapkan seberat "Requiem"; citra penjara akhir kurang epik vs #1 |
| 10 | The Longest Night | 17 byte, 3 kata | Malam terpanjang = akhir zaman | Night 0x di field | ELIMINASI — frasa dikenal (solstis musim dingin), kurang orisinal sebagai nama; ancaman menyebar/tidak terarah (kriteria #4) vs #1 |

Duel (kriteria juri berurutan: orisinal 1–3 kata → epik diucapkan → mudah
diingat → fit boss terakhir → segar):
- #1 vs #2: #1 menang (bobot ucapan, kriteria #2).
- #1 vs #3: #1 menang (memorabilitas kriteria #3 mendahului kesegaran #5;
  skala requiem > dirge).
- #1 vs #8: #1 menang (fit: requiem = untuk yang mati; psalm = pujian).
- #1 vs #4: #1 menang (fit kriteria #4: pemakaman dunia vs saint lapar).
- #1 vs #5: #1 menang (ancaman aktif vs kuburan pasif).
- #1 vs #6: #1 menang (kesegaran kriteria #5: "God" generik).
- #1 vs #7: #1 menang (bentuk sederhana lebih mudah diingat).
- #1 vs #9: #1 menang (konkret + epik vs abstrak).
- #1 vs #10: #1 menang (ancaman terarah vs menyebar).

Pemenang (peringkat 1 setelah duel pairwise internal): **The Iron Requiem**
Alasan menang: satu-satunya kandidat yang kuat di SEMUA kriteria berurutan
— 3 kata orisinal; "Iron" + "Requiem" berat diucapkan; kata "Requiem"
dikenal luas (mudah diingat berhari-hari); misa pemakaman = skala akhir
tanpa menjelaskan dirinya; kombinasi Iron+Requiem 0x di 483 entry dan
masing-masing kata ≤2x — segar tanpa jadi kata ciptaan fantasy generik.

## F. Rencana eksekusi (bounty teks)

- Uji suara (baca keras): "The Iron Requiem" — THE (tekanan) + EYE-ern
  (konsonan keras) + REK-wee-em (gulung, berakhir lembut tapi berat).
  Tidak ada kata yang tidak mungkin keluar dari mulut.
- Uji satu-ide: satu ide saja — pemakaman berbobot besi. Tidak ada lelucon
  kedua / nasihat / penjelasan.
- Klise yang dihindari (cek satu-satu): Hollow ✗, Pale ✗, Last ✗, Ninth ✗,
  Silence ✗, Verdict ✗, Dark ✗, Choir ✗, King ✗, Mother of ✗, nama ciptaan
  fantasy (-ar/-ok) ✗, kata "Final" ✗, judul bounty harfiah ✗.
- Program: main.py (stdlib saja) menulis "The Iron Requiem" (16 karakter,
  3 kata, dalam gate 1–60) ke /output/entry.txt, deterministik.
- README: 3 badge make.fun + link bounty (wajib — submit repo-based
  DITOLAK 422 repo_readme bila tidak ada).
- .makefun/owner.json: {"wallet": "Fb1C6vnJnmfA8UPjyecDw1rummeMGcBGwCEJkNg5d8b1"}
  (claim file, karena belum pasti GitHub login ter-link ke akun make.fun).

### Skor QC internal (rubrik 100 poin — self-assessment, BUKAN prediksi hasil)

- Relevansi 20/20 — tepat: nama boss terakhir 3 kata, dalam gate 1–60 char.
- Originalitas 20/20 — kombinasi Iron+Requiem 0x di 483 entry; bukan
  varian template dominan.
- Kualitas eksekusi 18/20 — program stdlib deterministik, gate lokal
  mirror RULES.txt, 2x byte-identik terverifikasi (sha256 di §G).
- Kreativitas 14/15 — citra pemakaman besi segar; dikurangi 1 karena kata
  "Requiem" sendiri muncul 2x di field.
- Nilai komunitas 13/15 — nama yang bisa dipakai/dibicarakan pemain;
  dikurangi 2 karena hadiah total hanya $2 (nilai komunitas papan kecil).
- Presentasi 10/10 — README 3 badge + link bounty + alasan + cara run.
- **TOTAL: 95/100** (target ≥85 — LOLOS).

## G. Verifikasi pra-submit

- [x] Entry memenuhi gate RULES.txt (16 karakter, 3 kata, UTF-8, bukan whitespace)
- [x] main.py 2x byte-identik (sha256: 44780e8164646014dbef654ca6d031d43525f36e4d2e42ea83aafd4fec3d2253)
- [x] Revisi via edit (≥2 pesan write/edit)
- [ ] Kit check lolos (dijalankan chat utama saat bundle/submit — bukan tugas builder)
- [x] BRIEF.md lengkap (semua seksi A–F terisi)
- [x] CANDIDATES.md ada
- [x] Tidak ada secret di repo/bundle (API key, claim code, keypair)

Catatan keamanan: satu hasil exec saat unpack kit kena flag keamanan sistem
(ADVISORY, bukan blokir — sesuai aturan make.fun tercatat: catat dan
lanjutkan). `makefun record` DITOLAK server HTTP 400: bounty ini tidak
menerima recorded transcripts — entry-nya upload bundle/loose transcripts
sesuai requirements; bundle dibuat chat utama saat submit (subagent tidak
bisa attach muse-usage sendiri).
