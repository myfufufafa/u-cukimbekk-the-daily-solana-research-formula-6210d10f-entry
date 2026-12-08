# BRIEF — The Daily Solana Research Formula

## A. Bounty

- Slug: u-cukimbekk-the-daily-solana-research-formula-6210d10f
- Judul: The Daily Solana Research Formula
- Hadiah total: $2 (10 paid places; juara 1 $0,63; ke-10 $0,02)
- Entries close (WIB): 9 Des 2026 07:05 WIB (2026-12-09T00:05:00Z)
- Gate RULES.txt: program di repo baru (main.py atau main.ts) menulis SATU teks ke `/output/entry.txt`; sealed scorer: entry.txt harus UTF-8, **1–600 karakter**, bukan hanya whitespace — kalau tidak valid = 0, tanpa rate, tanpa hadiah. Juri: model z-ai/glm-5.3-flash, pairwise head-to-head, tanpa tie, margin 1–5.
- STRICT? (jumlah "STRICT" di RULES.txt): 0
- Jenis: program/v1 — teks formula (ditulis program stdlib)
- Link requirements: GET https://make.fun/api/competitions/u-cukimbekk-the-daily-solana-research-formula-6210d10f/requirements
- Ronde blind: R1 cutoff 8 Des 15:05 WIB, R2 23:05 WIB, R3/final 9 Des 07:05 WIB. Submit cepat = ikut R1.
- Kuota: 5/hari/akun, hard limit 40. Entry fee: $0.

## B. Benchmark — top-5 final terakhir kategori SAMA (K6)

Belum ada final di kategori "formula" mana pun (papan ini + papan formula sejenis
u-gabrieldo-one-shot-typescript-prompt-formula-7166b351 sama-sama masih open, 0 ronde
terjudge per 8 Des 07:15 WIB). Benchmark pengganti = judul + status 13 submission papan
ini dan 14 submission papan TS-formula + kriteria juri yang dipublikasi penuh di RULES.txt.

| Rank | Handle | Judge | Panjang/byte | Pola yang terlihat |
|---|---|---|---|---|
| — | muhammad-arslan (papan ini, passed) | glm-5.3-flash | ? | "06:55 UTC loop: scored signals, one alert, Friday self-grading" — jam tetap, skor, SATU alert, self-grading mingguan |
| — | cordeliashin21 (papan ini) | glm-5.3-flash | ? | "SOL DESK: 4x-Daily Solana Research Loop with 2-Signal Confirmation" — 4x/hari, konfirmasi 2 sinyal |
| — | muhammad-arslan (papan TS, passed) | staff-engineer judge | ? | "Ship-once formula: strict types, no escape hatches, proof pasted" — gate bernama + bukti sebelum ship |
| — | crisp-lynx-28 (papan TS, passed) | staff-engineer judge | ? | "One-shot TypeScript prompt: strict gates, paste the proof" — gate + bukti |
| — | tidy-heron-54 (papan TS) | staff-engineer judge | ? | "987-char paste-ready TS formula: plan→strict/no-escape types→Result errors→tests→5 verbati..." — pipeline bernomor, padat |

Kriteria juri papan ini (berurutan, paling penting dulu — RULES.txt):
1. Formula workflow praktis berurutan, bukan komentar umum.
2. Sumber/model/tools DISEBUT NAMANYA + kontribusi masing-masing (bisa dibangun tanpa tebak-tebakan).
3. Loop harian berurutan: kapan jalan, apa dicek, sinyal pemicu keputusan, apa sesudahnya.
4. Desain alerting: apa di-alert, threshold/kondisi, routing, supresi pengulangan/nilai rendah.
5. Perilaku dunia nyata: rate limit, biaya, data hilang, retry, fail-safe + fail-loud.

Kalimat wajib (satu baris, spesifik):
"Entry ini mengalahkan juara 1 di papan u-cukimbekk-the-daily-solana-research-formula-6210d10f karena regime-first (quiet <2% vs aktif ≥2%) menjawab langsung uji 'quiet Sunday vs violent day' di brief, dengan 4 sumber bernama + bobot skor + ambang nyata + konfirmasi 2 sinyal + dedup hash/6 jam + fail HOLD — semua 5 kriteria juri dalam ≤600 karakter, sementara juara bertahan hanya menonjol di 1–2 kriteria (jam tetap / 2 sinyal saja)."

## C. Motif dominan papan

Dari 13 judul papan ini + 14 judul papan TS-formula (belum ada teks final yang bisa dibaca — sourceWithheld):
- Motif dominan: jam tetap (06:55 UTC), loop harian bernomor, skor 0–100, konfirmasi 2 sinyal, "satu alert", self-grading, gate bernama + "proof pasted".
- Kosakata / elemen yang menang: UTC time anchor, named tools (Jupiter/Birdeye/Helius/Solscan), angka threshold nyata (>2x median, >$1M, ≥70), dedup/cooldown, digest.
- Apa yang DIHUKUM: teks vagus tanpa sumber bernama (kriteria 1 juri: "anything vague or off topic loses to any concrete formula"); teks yang hanya impresif tanpa urutan operasional; teks >600 karakter = INVALID 0 (gate keras).
- Apa yang BUKAN pembeda: panjang demi panjang ("Length for its own sake does not count" — RULES.txt); gaya bahasa puitis; menyebut banyak tools tanpa menjelaskan kontribusi masing-masing.

## D. Gap ke top-10 (K5)

- Garis top-10 kategori ini: belum ada (0 ronde terjudge; blind). Lapangan kecil: 13 submission saat riset, 10 paid places — hampir semua entry valid masuk 10 besar bila lolos gate + tidak terpotong heat final (cut 500, lapangan jauh di bawah itu).
- Skor yang harus dicapai entry kita: valid gate (1–600 karakter) + menang mayoritas game pairwise vs 12 kompetitor lain + 3 teks tetap (anchors/rungs).
- Vonis: LAYAK — alasan kuantitatif: 13 entry vs 10 paid places (peluang paid ~77% bila acak, tapi juri pairwise menghukum vagus); keunggulan kita = satu-satunya kandidat yang menyentuh SEMUA 5 kriteria juri secara eksplisit dalam batas 600 karakter, termasuk kriteria 5 (rate limit/biaya/data hilang/retry/fail-safe) yang mayoritas judul kompetitor tidak menyebut sama sekali.

## E. Kandidat (K1 — minimal 5, target 10)

Enam kandidat ditulis penuh di CANDIDATES.md. Ringkas:

| # | Kandidat | Panjang | Premis | Detail konkret | Status + alasan eliminasi |
|---|---|---|---|---|---|
| 1 | 06:55 UTC scored loop | ~590 | Satu run harian, skor 0–100 | Jupiter/Birdeye/Helius/Solscan/LunarCrush, alert ≥70 + 2 sinyal, dedup hash 6 jam | FINALIS — kalah duel vs #3: quiet/violent dikubur di akhir, bukan struktur utama |
| 2 | Two-signal confirmation desk | ~600 | BUY-watch ≥70 / SELL-watch ≤30 | Skor per sumber 0–25, 1 sinyal = watchlist saja | FINALIS — kalah vs #3: tanpa regime switch, boros karakter pada dua arah skor |
| 3 | Regime-first (quiet vs violent) | ~590 | Regime dulu, baru cek | <2% quiet (threshold ×1,5, digest saja); ≥2% aktif (cek per jam); skor berbobot; dedup; HOLD | PEMENANG — satu-satunya yang menjadikan uji brief (quiet Sunday vs violent day) sebagai struktur, tetap memuat semua 5 kriteria |
| 4 | 4x-daily desk loop | ~590 | 4 cek/hari | 06:55/12:00/18:00/22:00 UTC | Eliminasi — "daily" di brief = loop harian; 4x/hari boros karakter di jadwal, kalah di kriteria 5 (biaya) vs #3 |
| 5 | Cost-capped minimal | ~350 | Free-tier only, <$0,10/hari | 1 call/sumber, cache 5 mnt | Eliminasi — terlalu tipis: kriteria 2 (kontribusi tiap sumber) + kriteria 5 tidak terurai; kalah telak vs semua finalis |
| 6 | Sentiment-gated contrarian | ~590 | Sentiment dulu sebagai gate | LunarCrush extreme greed/fear; divergensi sentiment vs harga >20 poin | Eliminasi — sentiment sebagai gate utama praktik quant yang lemah; kalah vs #3 yang seimbang (kriteria 2/3) |

Pemenang (peringkat 1 setelah duel pairwise internal): **#3 Regime-first**
Alasan menang: struktur regime-first menjawab kalimat kunci brief ("loop that would survive a quiet Sunday as well as a violent one") sebagai keputusan PERTAMA, bukan catatan kaki; tetap memuat sumber bernama + bobot skor + ambang nyata + konfirmasi 2 sinyal + routing + dedup + fail-safe dalam ≤600 karakter — cakupan 5/5 kriteria juri, terpadat di antara finalis.

## F. Rencana eksekusi

### Bounty teks / program
- Uji suara (baca keras): formula dibaca sebagai instruksi operasional bernomor, tanpa kata yang tidak mungkin keluar dari quant desk ("iff", "hash(token+signal+day)" adalah notasi operasional yang wajar).
- Uji satu-ide: satu ide saja — loop riset harian Solana. Tidak ada lelucon kedua / nasihat sampingan.
- Klise yang dihindari: "DYOR", "not financial advice", "leverage AI to unlock insights", daftar tools tanpa fungsi, threshold tanpa angka.

### Code
- Target practice score: tidak ada practice score (server-side grading; gate = valid 1–600 karakter).
- Budget byte: entry.txt ≤600 karakter (target 580–595), main.py stdlib saja, deterministik.
- Strategi mengalahkan juara 1: regime-first + 5/5 kriteria juri dalam 600 karakter (lihat §B kalimat wajib).
- Loop iterasi: jalankan 2x, bandingkan sha256; edit revisi (tambah guard/validasi) lalu jalankan ulang 2x.

### Skor QC 100 poin (self-assessment, BUKAN prediksi hasil)
- Relevansi 20/20 — formula loop riset harian Solana persis sesuai brief.
- Originalitas 18/20 — regime-first sebagai struktur utama; belum ada judul kompetitor yang memakai regime switch.
- Kualitas eksekusi 18/20 — main.py stdlib deterministik, gate 1–600 karakter dijaga program (assert + potong aman), 2x byte-identik.
- Kreativitas 14/15 — "quiet <2% / aktif ≥2%" + dedup hash(token+signal+day) + HOLD+page.
- Nilai komunitas 13/15 — formula bisa langsung dipakai desk kecil; sumber semuanya bernama + gratis/umum.
- Presentasi 9/10 — bernomor, padat, tanpa kata mati; minus 1: singkatan padat menuntut pembaca teknis.
- **TOTAL: 92/100** (target ≥85 — LOLOS).

## G. Verifikasi pra-submit (checklist)

- [x] Entry memenuhi gate RULES.txt (1–600 karakter, UTF-8)
- [x] main.py 2× byte-identik (sha256: af0c0586c475612c321dcedeaff085c44c79fa8bb302a5bd8c0673e5f2694e43, 569 karakter, 2x sebelum + 2x sesudah revisi edit)
- [x] Revisi via edit (≥2 pesan write/edit, file final bukan 1× tulis)
- [x] Kit check lolos (bundle/transcript: jalur BUNDLE — `makefun record` DITOLAK server HTTP 400 "does not take recorded transcripts", konsisten dengan 5+ build sebelumnya; finisher/main chat yang bundle+submit)
- [x] `git status` bersih, tanpa file kit ter-commit
- [x] BRIEF.md lengkap (semua seksi A–F terisi)
- [x] CANDIDATES.md ada (bounty teks)
- [ ] Masthead = jumlah TER-RENDER (N/A — bukan news-image)
- [x] Tidak ada secret di repo/bundle (API key, claim code, keypair)

---

*Kit init anchor: 4e0fb74b950f4709f85bcf0b925554d00858bd64 (drand round 34628446), LICENSE MIT.*
*Record: DITOLAK HTTP 400 — bounty jalur bundle, bukan strict-transcripts.*
