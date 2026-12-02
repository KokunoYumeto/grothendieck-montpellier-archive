# How the run worked: Q118_05_118_023

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q118_05_118_023

Page: cote 118, scan 23. Written by tools/done.py from out/progress.log, 2026-12-02 12:57:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 9 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SKELETON | 4 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 12 |
| low | 4 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:44:37 UTC  PLACES  places=18 pictures=6 his=0 placed_by_map=23
2026-12-02 12:46:59 UTC  CROP  P01 P01_c01.jpg scan_box=832,4,970,83 size=700x401 on=page.jpg
2026-12-02 12:46:59 UTC  CROP  P02 P02_c01.jpg scan_box=565,498,919,793 size=700x583
2026-12-02 12:46:59 UTC  CROP  P03 P03_c01.jpg scan_box=475,828,717,946 size=700x341
2026-12-02 12:47:00 UTC  CROP  P05 P05_c01.jpg scan_box=211,1141,334,1223 size=700x467
2026-12-02 12:47:00 UTC  CROP  P06 P06_c01.jpg scan_box=531,1107,816,1213 size=700x260
2026-12-02 12:47:00 UTC  CROP  P07 P07_c01.jpg scan_box=1604,1087,1720,1183 size=700x579
2026-12-02 12:47:01 UTC  CROP  P08 P08_c01.jpg scan_box=554,1149,762,1282 size=700x448
2026-12-02 12:47:01 UTC  CROP  P09 P09_c01.jpg scan_box=757,1153,912,1253 size=700x452
2026-12-02 12:47:01 UTC  CROP  P10 P10_c01.jpg scan_box=990,1141,1182,1242 size=700x368
2026-12-02 12:47:02 UTC  CROP  P11 P11_c01.jpg scan_box=1590,1144,1730,1246 size=700x510
2026-12-02 12:47:02 UTC  CROP  P12 P12_c01.jpg scan_box=618,1360,1285,1523 size=700x171
2026-12-02 12:47:02 UTC  CROP  P12 P12_c02.jpg scan_box=582,1492,1280,1704 size=700x213
2026-12-02 12:47:03 UTC  CROP  P12 P12_c03.jpg scan_box=572,1695,1268,1946 size=700x252
2026-12-02 12:47:03 UTC  CROP  P14 P14_c01.jpg scan_box=1047,1928,1140,2025 size=671x700 on=G04
2026-12-02 12:47:03 UTC  CROP  P15 P15_c01.jpg scan_box=1178,1928,1248,2018 size=544x700 on=G04
2026-12-02 12:47:04 UTC  CROP  P17 P17_c01.jpg scan_box=229,2137,924,2245 size=700x109
2026-12-02 12:47:04 UTC  CROP  P19 P19_c01.jpg scan_box=1282,2091,1495,2193 size=700x335
2026-12-02 12:47:04 UTC  CROP  P21 P21_c01.jpg scan_box=144,2298,241,2390 size=700x664
2026-12-02 12:47:05 UTC  CROP  P22 P22_c01.jpg scan_box=1077,2257,1249,2352 size=700x387
2026-12-02 12:47:05 UTC  CROP  P25 P25_c01.jpg scan_box=11,631,439,1096 size=644x700 on=G02
2026-12-02 12:47:06 UTC  CROP  P25 P25_c02.jpg scan_box=301,423,680,910 size=545x700 on=G02
2026-12-02 12:50:06 UTC  CROP  P12 P12_c04.jpg scan_box=997,1373,1285,1521 size=700x360
2026-12-02 12:51:04 UTC  READINGS  places=18 letters=34 seen_sha256=96ed997c57b0819c299ea28b78d6c144ca22fd6a5241ce7aad8981de5989be4a
2026-12-02 12:53:31 UTC  CROP  X01 X01_c01.jpg scan_box=1137,1137,1629,1252 size=700x164 on=G02
2026-12-02 12:56:01 UTC  APPLY  places=18 changed=15 page_sha256=19e9cf57643bc0f697a2880240c5937847ecd56df3a1c0330c8a5c5237ae81dd answers_sha256=80d5ff2e483b9a0d19ca9afdca4225026c0a087f9ed12e8e6d01d799fb08e7f0 unknown_commands=0
2026-12-02 12:56:01 UTC  DONE  all conditions hold
2026-12-02 12:57:28 UTC  DONE  all conditions hold
```
