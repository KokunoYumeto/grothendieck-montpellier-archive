# How the run worked: Q156x6_11_156-6_088

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x6_11_156-6_088

Page: cote 156-6, scan 88. Written by tools/done.py from out/progress.log, 2026-12-03 14:45:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 5 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| HIS | 1 |
| INK | 2 |
| PAGE | 3 |
| SKELETON | 4 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 13 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:36:27 UTC  PLACES  places=20 pictures=4 his=5 placed_by_map=29
2026-12-03 14:38:27 UTC  CROP  P01 P01_c01.jpg scan_box=404,55,677,148 size=700x238
2026-12-03 14:38:28 UTC  CROP  P02 P02_c01.jpg scan_box=697,175,1086,249 size=700x133
2026-12-03 14:38:28 UTC  CROP  P03 P03_c01.jpg scan_box=574,273,867,352 size=700x189
2026-12-03 14:38:28 UTC  CROP  P04 P04_c01.jpg scan_box=669,350,922,602 size=700x697
2026-12-03 14:38:28 UTC  CROP  P07 P07_c01.jpg scan_box=1226,751,1457,817 size=700x200
2026-12-03 14:38:28 UTC  CROP  P08 P08_c01.jpg scan_box=466,837,786,1113 size=700x604
2026-12-03 14:38:28 UTC  CROP  P08 P08_c02.jpg scan_box=503,841,610,937 size=700x628
2026-12-03 14:38:29 UTC  CROP  P09 P09_c01.jpg scan_box=604,1143,1138,1304 size=700x211
2026-12-03 14:38:29 UTC  CROP  P10 P10_c01.jpg scan_box=296,1329,486,1448 size=700x438
2026-12-03 14:38:29 UTC  CROP  P12 P12_c01.jpg scan_box=1213,1305,1319,1380 size=700x495
2026-12-03 14:38:29 UTC  CROP  P13 P13_c01.jpg scan_box=1330,1288,1467,1428 size=685x700
2026-12-03 14:38:29 UTC  CROP  P13 P13_c02.jpg scan_box=1490,1273,1631,1403 size=700x645
2026-12-03 14:38:29 UTC  CROP  P17 P17_c01.jpg scan_box=813,1928,919,2001 size=700x482
2026-12-03 14:38:29 UTC  CROP  P18 P18_c01.jpg scan_box=1118,1912,1188,1995 size=590x700
2026-12-03 14:38:30 UTC  CROP  P19 P19_c01.jpg scan_box=731,2017,918,2085 size=700x255
2026-12-03 14:38:30 UTC  CROP  P21 P21_c01.jpg scan_box=462,2108,628,2189 size=700x342
2026-12-03 14:38:30 UTC  CROP  P22 P22_c01.jpg scan_box=1550,2090,1655,2158 size=700x453
2026-12-03 14:38:30 UTC  CROP  P23 P23_c01.jpg scan_box=227,2184,352,2326 size=616x700
2026-12-03 14:38:30 UTC  CROP  P24 P24_c01.jpg scan_box=365,2186,510,2270 size=700x406
2026-12-03 14:38:30 UTC  CROP  P25 P25_c01.jpg scan_box=510,2189,717,2272 size=700x281
2026-12-03 14:38:30 UTC  CROP  P31 P31_c01.jpg scan_box=115,1688,328,1812 size=700x408 on=page.jpg
2026-12-03 14:38:31 UTC  CROP  P32 P32_c01.jpg scan_box=15,1891,508,2299 size=700x579 on=page.jpg
2026-12-03 14:40:16 UTC  READINGS  places=20 letters=37 seen_sha256=b8276a02a8f20653888c9a16db53e87da9954cb2b3495ec25f7afbfcf710169e
2026-12-03 14:41:41 UTC  CROP  P09 P09_c02.jpg scan_box=725,1202,802,1297 size=567x700
2026-12-03 14:41:41 UTC  CROP  P31 P31_c02.jpg scan_box=151,1915,504,2211 size=700x587 on=page.jpg
2026-12-03 14:41:41 UTC  CROP  P32 P32_c02.jpg scan_box=123,1692,320,1804 size=700x398 on=page.jpg
2026-12-03 14:45:50 UTC  APPLY  places=20 changed=11 page_sha256=36227d404b478d8fba354bc1b4f758152ab14e5df3d5a79091e6fd5a40d10535 answers_sha256=8e510507d9d30f9f20cd596482dd93325a79976481e00c341d05eefa6f750df1 unknown_commands=0
2026-12-03 14:45:50 UTC  DONE  all conditions hold
```
