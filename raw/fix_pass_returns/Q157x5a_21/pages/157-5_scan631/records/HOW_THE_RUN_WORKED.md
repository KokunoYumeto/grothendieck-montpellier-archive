# How the run worked: Q157x5a_21_157-5_631

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_21_157-5_631

Page: cote 157-5, scan 631. Written by tools/done.py from out/progress.log, 2026-12-03 15:39:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:32:05 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=27
2026-12-03 15:33:26 UTC  CROP  P02 P02_c01.jpg scan_box=796,171,982,272 size=700x380
2026-12-03 15:33:26 UTC  CROP  P03 P03_c01.jpg scan_box=326,411,673,518 size=700x216
2026-12-03 15:33:27 UTC  CROP  P05 P05_c01.jpg scan_box=725,521,815,595 size=700x576
2026-12-03 15:33:27 UTC  CROP  P07 P07_c01.jpg scan_box=1276,566,1487,676 size=700x365
2026-12-03 15:33:27 UTC  CROP  P13 P13_c01.jpg scan_box=1102,1092,1182,1184 size=609x700
2026-12-03 15:33:27 UTC  CROP  P16 P16_c01.jpg scan_box=965,1403,1193,1513 size=700x338
2026-12-03 15:33:28 UTC  CROP  P18 P18_c01.jpg scan_box=528,1481,875,1588 size=700x216
2026-12-03 15:33:28 UTC  CROP  P20 P20_c01.jpg scan_box=260,1629,567,1725 size=700x219
2026-12-03 15:33:28 UTC  CROP  P21 P21_c01.jpg scan_box=451,1823,584,1895 size=700x379
2026-12-03 15:33:29 UTC  CROP  P22 P22_c01.jpg scan_box=876,1754,982,1838 size=700x555
2026-12-03 15:33:29 UTC  CROP  P23 P23_c01.jpg scan_box=1165,1757,1648,1846 size=700x129
2026-12-03 15:33:29 UTC  CROP  P24 P24_c01.jpg scan_box=464,2048,736,2139 size=700x234
2026-12-03 15:33:29 UTC  CROP  P25 P25_c01.jpg scan_box=660,2090,907,2181 size=700x258
2026-12-03 15:33:30 UTC  CROP  P25 P25_c02.jpg scan_box=983,2041,1411,2169 size=700x209
2026-12-03 15:33:30 UTC  CROP  P27 P27_c01.jpg scan_box=556,2208,660,2296 size=700x592
2026-12-03 15:33:30 UTC  CROP  P29 P29_c01.jpg scan_box=27,2041,359,2345 size=700x641 on=page.jpg
2026-12-03 15:35:05 UTC  READINGS  places=15 letters=15 seen_sha256=7cab5745f8d344f8b1734bbf3ad4e63dc64d17065aa47a848efb75a1ed035e7c
2026-12-03 15:36:34 UTC  CROP  P28 P28_c01.jpg scan_box=145,1639,323,1825 size=670x700 on=G03
2026-12-03 15:38:16 UTC  CROP  X01 X01_c01.jpg scan_box=287,2123,525,2221 size=700x288 on=G03
2026-12-03 15:39:33 UTC  APPLY  places=15 changed=14 page_sha256=70970bb55976d9e1f7c1cd3a4425fc0cf61a38ce73b523d27fa4468d91367181 answers_sha256=a9cd284171bca9d1bf3ae97f4e63b9b22387624ae3f521f0ad6a89b0be398b4b unknown_commands=0
2026-12-03 15:39:33 UTC  DONE  all conditions hold
```
