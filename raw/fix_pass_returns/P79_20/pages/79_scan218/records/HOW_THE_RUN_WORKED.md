# How the run worked: P79_20_79_218

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_20_79_218

Page: cote 79, scan 218. Written by tools/done.py from out/progress.log, 2026-12-01 18:42:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 4 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 18:34:52 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=21
2026-12-01 18:36:20 UTC  CROP  P01 P01_c01.jpg scan_box=712,24,1026,149 size=700x279
2026-12-01 18:36:21 UTC  CROP  P02 P02_c01.jpg scan_box=459,183,794,280 size=700x203
2026-12-01 18:36:21 UTC  CROP  P02 P02_c02.jpg scan_box=478,439,826,523 size=700x169
2026-12-01 18:36:22 UTC  CROP  P03 P03_c01.jpg scan_box=1343,647,1467,741 size=700x531
2026-12-01 18:36:23 UTC  CROP  P06 P06_c01.jpg scan_box=1042,900,1503,1017 size=700x178
2026-12-01 18:36:24 UTC  CROP  P07 P07_c01.jpg scan_box=1092,1126,1264,1236 size=700x448
2026-12-01 18:36:24 UTC  CROP  P07 P07_c02.jpg scan_box=1318,1236,1664,1327 size=700x184
2026-12-01 18:36:25 UTC  CROP  P09 P09_c01.jpg scan_box=738,1441,1049,1521 size=700x180
2026-12-01 18:36:26 UTC  CROP  P10 P10_c01.jpg scan_box=233,1510,705,1595 size=700x126
2026-12-01 18:36:27 UTC  CROP  P15 P15_c01.jpg scan_box=1364,1702,1636,1816 size=700x293
2026-12-01 18:36:28 UTC  CROP  P19 P19_c01.jpg scan_box=807,1893,1221,1983 size=700x152
2026-12-01 18:36:29 UTC  CROP  P20 P20_c01.jpg scan_box=1381,2021,1663,2210 size=700x469
2026-12-01 18:36:31 UTC  CROP  P21 P21_c01.jpg scan_box=609,2206,1049,2311 size=700x167
2026-12-01 18:36:32 UTC  CROP  P22 P22_c01.jpg scan_box=579,1197,1079,1373 size=700x246
2026-12-01 18:36:33 UTC  CROP  P23 P23_c01.jpg scan_box=574,910,844,1188 size=680x700 on=G02
2026-12-01 18:36:34 UTC  CROP  P24 P24_c01.jpg scan_box=0,1764,412,2339 size=502x700 on=page.jpg
2026-12-01 18:36:35 UTC  CROP  P24 P24_c02.jpg scan_box=7,1377,443,1876 size=612x700 on=page.jpg
2026-12-01 18:37:24 UTC  CROP  P22 P22_c02.jpg scan_box=842,1209,1135,1365 size=700x373
2026-12-01 18:37:25 UTC  CROP  P07 P07_c03.jpg scan_box=1308,1205,1651,1296 size=700x186
2026-12-01 18:37:26 UTC  CROP  P23 P23_c02.jpg scan_box=41,1718,353,1984 size=700x597 on=G03
2026-12-01 18:38:24 UTC  READINGS  places=15 letters=29 seen_sha256=84b6e2b99bad35c946b48c1bf45fb9ff3f902469aeb401fac9eea0bb8e352503
2026-12-01 18:42:28 UTC  APPLY  places=15 changed=7 page_sha256=d34a50463153247a2e2b0b207f689c6d868489eeaf5d78c71d9bb9d06fb9649c answers_sha256=7617c77cbc3a59d3d1a3c0405ad5133fa568f41c4a608b9ddf29be600429bce6 unknown_commands=0
2026-12-01 18:42:28 UTC  DONE  all conditions hold
```
