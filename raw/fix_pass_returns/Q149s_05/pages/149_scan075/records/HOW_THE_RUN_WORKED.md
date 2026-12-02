# How the run worked: Q149s_05_149_075

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q149s_05_149_075

Page: cote 149, scan 75. Written by tools/done.py from out/progress.log, 2026-12-02 15:59:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 11 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 6 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:52:49 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=23
2026-12-02 15:54:06 UTC  CROP  P01 P01_c01.jpg scan_box=541,39,881,124 size=700x175
2026-12-02 15:54:06 UTC  CROP  P02 P02_c01.jpg scan_box=1560,36,1662,140 size=687x700
2026-12-02 15:54:06 UTC  CROP  P03 P03_c01.jpg scan_box=727,149,843,236 size=700x525
2026-12-02 15:54:07 UTC  CROP  P04 P04_c01.jpg scan_box=496,275,701,366 size=700x311
2026-12-02 15:54:07 UTC  CROP  P05 P05_c01.jpg scan_box=873,250,963,338 size=700x684
2026-12-02 15:54:08 UTC  CROP  P06 P06_c01.jpg scan_box=1123,237,1245,336 size=700x568
2026-12-02 15:54:08 UTC  CROP  P10 P10_c01.jpg scan_box=778,605,1246,711 size=700x159
2026-12-02 15:54:08 UTC  CROP  P12 P12_c01.jpg scan_box=346,717,433,797 size=700x644
2026-12-02 15:54:09 UTC  CROP  P13 P13_c01.jpg scan_box=1187,807,1387,922 size=700x402
2026-12-02 15:54:09 UTC  CROP  P15 P15_c01.jpg scan_box=791,1098,1059,1208 size=700x287
2026-12-02 15:54:09 UTC  CROP  P16 P16_c01.jpg scan_box=437,1213,650,1289 size=700x250
2026-12-02 15:54:10 UTC  CROP  P19 P19_c01.jpg scan_box=951,1614,1232,1720 size=700x264
2026-12-02 15:54:10 UTC  CROP  P19 P19_c02.jpg scan_box=1225,1595,1620,1711 size=700x206
2026-12-02 15:54:11 UTC  CROP  P21 P21_c01.jpg scan_box=1480,1843,1581,1948 size=673x700
2026-12-02 15:54:11 UTC  CROP  P22 P22_c01.jpg scan_box=277,2123,540,2191 size=700x181
2026-12-02 15:54:12 UTC  CROP  P23 P23_c01.jpg scan_box=946,2237,1034,2309 size=700x573
2026-12-02 15:55:48 UTC  READINGS  places=16 letters=23 seen_sha256=7f33d80e2b01a9fb4e5c1536e1abb3ea293074502e4b0d0d53067c4a1b09bc21
2026-12-02 15:57:50 UTC  CROP  P01 P01_c02.jpg scan_box=643,60,712,113 size=700x538
2026-12-02 15:57:50 UTC  CROP  P02 P02_c02.jpg scan_box=266,138,331,244 size=429x700
2026-12-02 15:59:36 UTC  APPLY  places=16 changed=9 page_sha256=4778da4ca019a27b6ebc4cf5a6c4b38289726c545f262a520204a2cb96fbf0c5 answers_sha256=0a910e48342d4f0e0bf2a052dce6d97cd1fe4eb5eeaae5868355f9cd51cad1a6 unknown_commands=0
2026-12-02 15:59:36 UTC  DONE  all conditions hold
```
