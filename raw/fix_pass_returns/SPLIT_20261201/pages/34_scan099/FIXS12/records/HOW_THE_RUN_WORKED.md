# How the run worked: FIXS12_34_099

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run FIXS12_34_099

Page: cote 34, scan 99. Written by tools/done.py from out/progress.log, 2026-12-01 15:22:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SKELETON | 7 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 10 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:58:42 UTC  PLACES  places=23 pictures=5 his=0 placed_by_map=23
2026-12-01 10:59:42 UTC  CROP  P01 P01_c01.jpg scan_box=1551,104,1664,174 size=700x434
2026-12-01 10:59:45 UTC  CROP  P02 P02_c01.jpg scan_box=790,154,1520,271 size=700x112
2026-12-01 10:59:47 UTC  CROP  P03 P03_c01.jpg scan_box=1067,208,1118,267 size=605x700
2026-12-01 10:59:48 UTC  CROP  P03 P03_c02.jpg scan_box=869,169,917,227 size=579x700
2026-12-01 10:59:50 UTC  CROP  P04 P04_c01.jpg scan_box=1205,283,1353,374 size=700x430
2026-12-01 10:59:54 UTC  CROP  P04 P04_c02.jpg scan_box=1389,293,1640,384 size=700x254
2026-12-01 10:59:58 UTC  CROP  P05 P05_c01.jpg scan_box=460,376,702,481 size=700x304
2026-12-01 11:00:00 UTC  CROP  P06 P06_c01.jpg scan_box=963,517,1129,583 size=700x278
2026-12-01 11:00:02 UTC  CROP  P07 P07_c01.jpg scan_box=295,617,419,680 size=700x356
2026-12-01 11:00:03 UTC  CROP  P08 P08_c01.jpg scan_box=522,616,861,705 size=700x184
2026-12-01 11:00:07 UTC  CROP  P09 P09_c01.jpg scan_box=516,669,990,766 size=700x143
2026-12-01 11:00:11 UTC  CROP  P10 P10_c01.jpg scan_box=1163,704,1364,783 size=700x275
2026-12-01 11:00:13 UTC  CROP  P11 P11_c01.jpg scan_box=302,789,510,858 size=700x232
2026-12-01 11:00:17 UTC  CROP  P12 P12_c01.jpg scan_box=835,786,1097,857 size=700x190
2026-12-01 11:00:20 UTC  CROP  P13 P13_c01.jpg scan_box=1215,937,1437,1043 size=700x334
2026-12-01 11:00:22 UTC  CROP  P14 P14_c01.jpg scan_box=725,1061,939,1126 size=700x213
2026-12-01 11:00:27 UTC  CROP  P15 P15_c01.jpg scan_box=323,1184,665,1270 size=700x176
2026-12-01 11:00:32 UTC  CROP  P16 P16_c01.jpg scan_box=1012,1146,1299,1245 size=700x241
2026-12-01 11:00:36 UTC  CROP  P17 P17_c01.jpg scan_box=1586,1133,1664,1200 size=700x601
2026-12-01 11:00:43 UTC  CROP  P18 P18_c01.jpg scan_box=1228,1223,1428,1307 size=700x294
2026-12-01 11:00:47 UTC  CROP  P19 P19_c01.jpg scan_box=1554,1460,1665,1517 size=700x359
2026-12-01 11:00:51 UTC  CROP  P20 P20_c01.jpg scan_box=862,1516,1094,1575 size=700x178
2026-12-01 11:00:54 UTC  CROP  P23 P23_c01.jpg scan_box=1426,2025,1608,2097 size=700x277
2026-12-01 11:02:06 UTC  READINGS  places=23 letters=38 seen_sha256=d7ca9e3462c31d8182c2d55be5e561737a857a1939efc7583dc38d647a2d2add
2026-12-01 11:03:26 UTC  CROP  P11 P11_c02.jpg scan_box=308,801,391,845 size=700x371
2026-12-01 11:03:35 UTC  CROP  P16 P16_c02.jpg scan_box=1084,1143,1137,1189 size=700x608
2026-12-01 11:03:39 UTC  CROP  P04 P04_c03.jpg scan_box=1207,285,1269,346 size=700x689
2026-12-01 11:06:02 UTC  APPLY  places=23 changed=8 page_sha256=8b3e1d875c65452af9ba5e86811e1d4d39dab4e48819649987ed239a33f3cbd8 answers_sha256=01bba95b118e9a9cb37af789c8c46542b4daf834c20b92d886806d4523247f74 unknown_commands=0
2026-12-01 11:06:05 UTC  DONE  all conditions hold
2026-12-01 15:22:04 UTC  DONE  all conditions hold
```
