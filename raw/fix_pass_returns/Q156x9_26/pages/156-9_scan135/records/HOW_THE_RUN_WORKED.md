# How the run worked: Q156x9_26_156-9_135

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_26_156-9_135

Page: cote 156-9, scan 135. Written by tools/done.py from out/progress.log, 2026-12-03 14:46:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 3 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 11 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:39:45 UTC  PLACES  places=11 pictures=3 his=0 placed_by_map=13
2026-12-03 14:40:45 UTC  CROP  P01 P01_c01.jpg scan_box=485,117,729,242 size=700x359
2026-12-03 14:40:45 UTC  CROP  P03 P03_c01.jpg scan_box=273,499,394,599 size=700x579
2026-12-03 14:40:45 UTC  CROP  P05 P05_c01.jpg scan_box=779,782,986,885 size=700x348
2026-12-03 14:40:45 UTC  CROP  P06 P06_c01.jpg scan_box=516,1043,822,1167 size=700x284
2026-12-03 14:40:46 UTC  CROP  P07 P07_c01.jpg scan_box=708,1187,844,1270 size=700x427
2026-12-03 14:40:46 UTC  CROP  P08 P08_c01.jpg scan_box=908,1131,1081,1274 size=700x579
2026-12-03 14:40:46 UTC  CROP  P09 P09_c01.jpg scan_box=655,1399,1189,1507 size=700x142
2026-12-03 14:40:46 UTC  CROP  P10 P10_c01.jpg scan_box=1492,1496,1570,1566 size=700x628
2026-12-03 14:40:46 UTC  CROP  P11 P11_c01.jpg scan_box=418,1769,657,1854 size=700x249
2026-12-03 14:40:46 UTC  CROP  P12 P12_c01.jpg scan_box=1156,1729,1249,1840 size=586x700
2026-12-03 14:40:47 UTC  CROP  P13 P13_c01.jpg scan_box=297,1877,595,1994 size=700x275
2026-12-03 14:40:47 UTC  CROP  P12 P12_c02.jpg scan_box=693,2195,945,2339 size=700x400 on=page.jpg
2026-12-03 14:41:32 UTC  READINGS  places=11 letters=20 seen_sha256=17bf7ffd32e647284ffe406e949b0d1e48bedc789077b94a1d277b126965d66c
2026-12-03 14:41:59 UTC  CROP  P01 P01_c02.jpg scan_box=850,124,1316,240 size=700x174
2026-12-03 14:41:59 UTC  CROP  P05 P05_c02.jpg scan_box=610,766,729,873 size=700x629
2026-12-03 14:43:31 UTC  CROP  X01 X01_c01.jpg scan_box=994,285,1240,373 size=700x250 on=G01
2026-12-03 14:45:04 UTC  APPLY  places=11 changed=3 page_sha256=5fff051bad9d1e1feb0c1720e0547bedb38396a7b7b1b49fcebb6f54dbf77338 answers_sha256=084f0111c4fac76839130615953b5ebdff3155ff69b488249947ffa4e9e3a3b8 unknown_commands=0
2026-12-03 14:45:04 UTC  DONE  all conditions hold
2026-12-03 14:46:13 UTC  DONE  all conditions hold
```
