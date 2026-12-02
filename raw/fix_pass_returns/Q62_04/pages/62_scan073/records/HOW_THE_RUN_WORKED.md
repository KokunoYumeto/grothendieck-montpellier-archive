# How the run worked: Q62_04_62_073

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q62_04_62_073

Page: cote 62, scan 73. Written by tools/done.py from out/progress.log, 2026-12-02 13:26:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:58:17 UTC  PLACES  places=11 pictures=3 his=0 placed_by_map=14
2026-12-02 12:59:12 UTC  CROP  P01 P01_c01.jpg scan_box=499,56,594,132 size=700x560
2026-12-02 12:59:13 UTC  CROP  P01 P01_c02.jpg scan_box=629,59,919,135 size=700x183
2026-12-02 12:59:13 UTC  CROP  P02 P02_c01.jpg scan_box=376,240,499,336 size=700x546
2026-12-02 12:59:13 UTC  CROP  P02 P02_c02.jpg scan_box=647,236,948,340 size=700x242
2026-12-02 12:59:14 UTC  CROP  P03 P03_c01.jpg scan_box=1272,187,1412,390 size=483x700
2026-12-02 12:59:14 UTC  CROP  P04 P04_c01.jpg scan_box=979,450,1058,531 size=683x700
2026-12-02 12:59:14 UTC  CROP  P05 P05_c01.jpg scan_box=487,629,581,682 size=700x395
2026-12-02 12:59:14 UTC  CROP  P05 P05_c02.jpg scan_box=478,698,590,758 size=700x375
2026-12-02 12:59:15 UTC  CROP  P06 P06_c01.jpg scan_box=886,656,1126,737 size=700x236
2026-12-02 12:59:15 UTC  CROP  P07 P07_c01.jpg scan_box=668,911,905,997 size=700x254
2026-12-02 12:59:16 UTC  CROP  P07 P07_c02.jpg scan_box=570,1053,789,1128 size=700x240
2026-12-02 12:59:16 UTC  CROP  P11 P11_c01.jpg scan_box=1533,1124,1676,1209 size=700x416
2026-12-02 12:59:16 UTC  CROP  P12 P12_c01.jpg scan_box=172,1345,289,1526 size=452x700
2026-12-02 12:59:17 UTC  CROP  P12 P12_c02.jpg scan_box=1032,1403,1292,1573 size=700x458
2026-12-02 12:59:17 UTC  CROP  P14 P14_c01.jpg scan_box=620,1562,811,1654 size=700x337
2026-12-02 12:59:18 UTC  CROP  P14 P14_c02.jpg scan_box=922,1581,1339,1711 size=700x218
2026-12-02 12:59:18 UTC  CROP  P15 P15_c01.jpg scan_box=145,26,268,126 size=700x569 on=page.jpg
2026-12-02 12:59:18 UTC  CROP  P15 P15_c02.jpg scan_box=22,2049,145,2138 size=700x507 on=page.jpg
2026-12-02 13:00:34 UTC  CROP  P02 P02_c03.jpg scan_box=721,237,816,334 size=686x700
2026-12-02 13:00:34 UTC  CROP  P11 P11_c02.jpg scan_box=1360,1114,1572,1219 size=700x347
2026-12-02 13:00:34 UTC  CROP  P12 P12_c03.jpg scan_box=704,1369,811,1546 size=423x700
2026-12-02 13:01:17 UTC  READINGS  places=11 letters=20 seen_sha256=c7751659a43abc6dc4fcc41eac60951645864bd7262eff2c077214c8d57b58c8
2026-12-02 13:03:07 UTC  APPLY  places=11 changed=5 page_sha256=3db9360b741074d2a5eedb5f3473f5cc403669271926b71431cb99bb2564c466 answers_sha256=c282c44b307ff7f51efc5746a32758c4d45518e86b3711617c7fa7b4ef7a5832 unknown_commands=0
2026-12-02 13:03:08 UTC  DONE  all conditions hold
2026-12-02 13:26:54 UTC  DONE  all conditions hold
```
