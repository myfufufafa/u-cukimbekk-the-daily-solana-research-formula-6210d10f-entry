# CANDIDATES — The Daily Solana Research Formula (K1)

Gate keras: entry.txt 1–600 karakter. Semua kandidat di bawah diukur persis
(python len). Duel pairwise mengikuti urutan kriteria juri RULES.txt
(1 urutan praktis → 2 sumber bernama → 3 loop harian → 4 alerting → 5 dunia nyata).

## C1 — 06:55 UTC scored loop

06:55 UTC daily. 1 Jupiter: SOL price, 24h %chg, 7d range. 2 Birdeye: volume vs 30d median, flag >2x. 3 Helius: whale moves >$1M, new mints. 4 Solscan: active wallets vs 7d avg. Score 0-100: momentum 40, volume 30, on-chain 20, sentiment 10 (LunarCrush). Alert iff score>=70 and 2 signals agree. Telegram urgent; email digest 18:00 UTC. Dedup: hash(token+signal+day), 6h cooldown. Quiet day: thresholds x1.5. Move >8%: recheck hourly. Stale >15m or 3 API fails: HOLD, page operator, retry 5m backoff.

## C2 — Two-signal confirmation desk

Daily 06:55 UTC: Jupiter SOL price+24h change; Birdeye volume vs 30d median; Helius whale transfers >$1M; Solscan active addresses vs 7d avg; LunarCrush sentiment. Score each 0-25, total 0-100. BUY-watch if >=70, SELL-watch if <=30, else ignore. Alert needs 2 independent signals agreeing; one signal alone = watchlist only. Telegram for alerts, daily email digest 18:00. Dedup by event hash, 6h silence per token. Sunday: require score >=80. Crash >8%: hourly recheck. Missing data: skip source, log, retry 5m; 3 fails = HOLD + page.

## C3 — Regime-first (quiet vs violent) — PEMENANG

06:55 UTC: Jupiter SOL 24h move sets regime. Quiet (<2%): thresholds x1.5, digest 18:00 only. Active (>=2%): hourly checks. Each check: 1 Birdeye volume vs 30d median, flag >2x. 2 Helius whale moves >$1M + new mints. 3 Solscan active wallets vs 7d avg. 4 LunarCrush sentiment. Score 0-100 (40 momentum/30 volume/20 on-chain/10 sentiment); alert iff >=70 and 2 signals agree. Telegram urgent, email digest. Dedup: hash(token+signal+day), 6h cooldown. Cache 5m, backoff 5m; stale >15m or 3 fails: HOLD, page operator.

## C4 — 4x-daily desk loop

Four checks daily: 06:55, 12:00, 18:00, 22:00 UTC. Each: Jupiter SOL price/24h chg; Birdeye volume vs 30d median; Helius whales >$1M; Solscan active wallets vs 7d avg; LunarCrush sentiment. Score 0-100 (40/30/20/10). Alert >=70 with 2 signals; Telegram urgent, email digest 18:00. Dedup hash+6h. Sunday: single 06:55 run, thresholds x1.5. Move >8%: hourly. API fail: retry 5m backoff x3, then HOLD + page. Cache 5m; respect Helius rate limits.

## C5 — Cost-capped minimal

06:55 UTC, free-tier only. Jupiter price, Birdeye volume, Helius whales, Solscan wallets, LunarCrush sentiment — one call each, cached 5m, total <$0.10/day. Score 0-100; alert >=70, 2 signals. Telegram only; dedup 6h. Sunday: digest only. Crash: hourly. Fail: HOLD + page.

## C6 — Sentiment-gated contrarian

06:55 UTC: LunarCrush sentiment first — extreme greed/fear gates everything. Then Jupiter price, Birdeye volume >2x median, Helius whales >$1M, Solscan wallets. Score 0-100; alert >=70 + 2 signals; contrarian flag when sentiment and price diverge >20pts. Telegram urgent, email digest. Dedup 6h. Sunday x1.5. Crash hourly. Stale/fail: HOLD + page, retry 5m.

## Duel pairwise (ringkas)

- C1 vs C5: C1 menang — C5 terlalu tipis di kriteria 2 dan 5.
- C1 vs C6: C1 menang — sentiment-first (C6) praktik quant yang lemah vs seimbang (C1).
- C1 vs C4: C1 menang — 4x/hari boros karakter di jadwal, kalah kriteria 5 (biaya).
- C1 vs C2: C1 menang tipis — lebih padat; C2 boros pada dua arah skor.
- C1 vs C3: C3 menang — regime-first menjawab uji brief sebagai struktur utama; C1 mengubur quiet/violent di akhir.
- C3 vs C2: C3 menang — regime + bobot skor lebih operasional daripada BUY/SELL-watch.
- C3 vs C4: C3 menang — satu run + eskalasi per jam lebih murah dan lebih praktis (kriteria 5).
- C3 vs C6: C3 menang — seimbang di semua kriteria vs satu sudut sentiment.

Finalis: C3, C1, C2. Pemenang: **C3 Regime-first**.
Alasan menang: satu-satunya kandidat yang menjadikan uji "quiet Sunday vs violent day"
sebagai keputusan pertama; tetap memuat 4 sumber bernama + bobot skor + ambang nyata
+ konfirmasi 2 sinyal + routing + dedup + fail-safe dalam ≤600 karakter (5/5 kriteria juri).
