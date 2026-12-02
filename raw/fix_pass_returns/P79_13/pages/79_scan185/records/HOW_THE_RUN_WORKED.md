# How the run worked: P79_13_79_185

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_13_79_185

Page: cote 79, scan 185. Written by tools/done.py from out/progress.log, 2026-12-02 08:36:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 1 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 6 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-01 18:42:30 UTC  PLACES  places=13 pictures=6 his=0 placed_by_map=16
2026-12-01 18:43:51 UTC  CROP  P01 P01_c01.jpg scan_box=597,142,934,261 size=700x247
2026-12-01 18:43:52 UTC  CROP  P05 P05_c01.jpg scan_box=671,726,933,848 size=700x326
2026-12-01 18:43:53 UTC  CROP  P06 P06_c01.jpg scan_box=647,935,956,1030 size=700x215
2026-12-01 18:43:53 UTC  CROP  P06 P06_c02.jpg scan_box=979,951,1307,1193 size=700x516
2026-12-01 18:43:54 UTC  CROP  P07 P07_c01.jpg scan_box=518,1235,726,1373 size=700x464
2026-12-01 18:43:55 UTC  CROP  P07 P07_c02.jpg scan_box=1281,1207,1640,1327 size=700x234
2026-12-01 18:43:55 UTC  CROP  P08 P08_c01.jpg scan_box=762,1458,1034,1599 size=700x363
2026-12-01 18:43:56 UTC  CROP  P08 P08_c02.jpg scan_box=1147,1453,1424,1543 size=700x227
2026-12-01 18:43:56 UTC  CROP  P09 P09_c01.jpg scan_box=1198,1595,1540,1744 size=700x305
2026-12-01 18:43:57 UTC  CROP  P11 P11_c01.jpg scan_box=1326,1810,1631,1916 size=700x243
2026-12-01 18:43:57 UTC  CROP  P12 P12_c01.jpg scan_box=545,1972,923,2154 size=700x337 on=G05
2026-12-01 18:43:58 UTC  CROP  P12 P12_c02.jpg scan_box=924,1936,1120,2134 size=693x700 on=G05
2026-12-01 18:43:58 UTC  CROP  P13 P13_c01.jpg scan_box=86,1904,306,2218 size=490x700 on=G05
2026-12-01 18:43:58 UTC  CROP  P14 P14_c01.jpg scan_box=1216,2085,1426,2179 size=700x313
2026-12-01 18:43:59 UTC  CROP  P15 P15_c01.jpg scan_box=523,2189,717,2276 size=700x314
2026-12-01 18:43:59 UTC  CROP  P15 P15_c02.jpg scan_box=943,2167,1299,2275 size=700x212
2026-12-01 18:43:59 UTC  CROP  P16 P16_c01.jpg scan_box=495,2263,836,2351 size=700x181
2026-12-01 18:44:00 UTC  CROP  P16 P16_c02.jpg scan_box=924,2228,1597,2350 size=700x127
2026-12-01 18:44:00 UTC  CROP  P17 P17_c01.jpg scan_box=7,1062,451,1661 size=519x700 on=page.jpg
2026-12-01 18:44:01 UTC  CROP  P04 P04_c01.jpg scan_box=568,541,1168,649 size=700x126
2026-12-02 08:05:59 UTC  READINGS  places=13 letters=26 seen_sha256=b9d477c5d1f220e768c5971ebd1b896830c6b60dfe0bf52b122b5f89ad567548
2026-12-02 08:09:55 UTC  APPLY  places=13 changed=3 page_sha256=b32b3397a418e2b9a0f86bbc947187cca3e640b90314ade0993bb3bf506cd4ed answers_sha256=5771962a0b74fa4ce78bf481a3dfbace1e3ef89832f371479450ede84e068f8f unknown_commands=0
2026-12-02 08:09:55 UTC  DONE  all conditions hold
2026-12-02 08:36:30 UTC  DONE  all conditions hold
```
