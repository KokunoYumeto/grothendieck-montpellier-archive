# How the run worked: Q57_11_57_087

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_11_57_087

Page: cote 57, scan 87. Written by tools/done.py from out/progress.log, 2026-12-03 14:15:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 6 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 3 |
| SENSE | 4 |
| SKELETON | 5 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 14 |
| low | 6 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 12 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:08:48 UTC  PLACES  places=23 pictures=4 his=0 placed_by_map=29
2026-12-03 14:09:56 UTC  CROP  P01 P01_c01.jpg scan_box=418,99,492,149 size=700x473
2026-12-03 14:09:56 UTC  CROP  P04 P04_c01.jpg scan_box=42,291,293,374 size=700x231
2026-12-03 14:09:57 UTC  CROP  P04 P04_c02.jpg scan_box=254,290,565,356 size=700x149
2026-12-03 14:09:57 UTC  CROP  P05 P05_c01.jpg scan_box=1197,278,1569,361 size=700x156
2026-12-03 14:09:57 UTC  CROP  P07 P07_c01.jpg scan_box=278,428,610,550 size=700x257
2026-12-03 14:09:57 UTC  CROP  P08 P08_c01.jpg scan_box=1242,447,1364,526 size=700x453
2026-12-03 14:09:57 UTC  CROP  P09 P09_c01.jpg scan_box=247,580,471,656 size=700x238
2026-12-03 14:09:57 UTC  CROP  P10 P10_c01.jpg scan_box=1367,588,1516,648 size=700x282
2026-12-03 14:09:58 UTC  CROP  P11 P11_c01.jpg scan_box=802,681,872,748 size=700x670
2026-12-03 14:09:58 UTC  CROP  P13 P13_c01.jpg scan_box=1388,657,1534,714 size=700x273
2026-12-03 14:09:58 UTC  CROP  P14 P14_c01.jpg scan_box=283,766,423,888 size=700x610
2026-12-03 14:09:58 UTC  CROP  P14 P14_c02.jpg scan_box=415,728,790,836 size=700x202
2026-12-03 14:09:58 UTC  CROP  P16 P16_c01.jpg scan_box=421,924,689,1019 size=700x248
2026-12-03 14:09:58 UTC  CROP  P17 P17_c01.jpg scan_box=1068,964,1248,1044 size=700x311
2026-12-03 14:09:59 UTC  CROP  P18 P18_c01.jpg scan_box=279,1069,365,1131 size=700x505
2026-12-03 14:09:59 UTC  CROP  P19 P19_c01.jpg scan_box=1104,1055,1185,1098 size=700x372
2026-12-03 14:09:59 UTC  CROP  P20 P20_c01.jpg scan_box=812,1138,926,1194 size=700x344
2026-12-03 14:09:59 UTC  CROP  P21 P21_c01.jpg scan_box=280,1231,878,1337 size=700x124
2026-12-03 14:09:59 UTC  CROP  P22 P22_c01.jpg scan_box=1041,1227,1373,1323 size=700x202
2026-12-03 14:09:59 UTC  CROP  P25 P25_c01.jpg scan_box=1166,1677,1632,1784 size=700x161
2026-12-03 14:10:00 UTC  CROP  P25 P25_c02.jpg scan_box=1274,1633,1454,1732 size=700x385
2026-12-03 14:10:00 UTC  CROP  P26 P26_c01.jpg scan_box=814,1782,1148,1860 size=700x163
2026-12-03 14:10:00 UTC  CROP  P28 P28_c01.jpg scan_box=554,1983,947,2052 size=700x123
2026-12-03 14:10:00 UTC  CROP  P30 P30_c01.jpg scan_box=22,2078,88,2136 size=700x615 on=page.jpg
2026-12-03 14:10:45 UTC  CROP  P08 P08_c02.jpg scan_box=1044,441,1236,530 size=700x324
2026-12-03 14:10:45 UTC  CROP  P14 P14_c03.jpg scan_box=811,754,1228,851 size=700x163
2026-12-03 14:10:45 UTC  CROP  P17 P17_c02.jpg scan_box=609,964,827,1040 size=700x244
2026-12-03 14:10:46 UTC  CROP  P10 P10_c02.jpg scan_box=1250,586,1516,648 size=700x163
2026-12-03 14:10:46 UTC  CROP  P26 P26_c02.jpg scan_box=1145,1768,1458,1851 size=700x186
2026-12-03 14:11:55 UTC  READINGS  places=23 letters=44 seen_sha256=3f37bc8e19075baa92b121dfafcf72264706b007c0b58a94f2698527fd4c7930
2026-12-03 14:12:36 UTC  CROP  P30 P30_c02.jpg scan_box=88,635,147,696 size=677x700 on=G02
2026-12-03 14:12:36 UTC  CROP  P14 P14_c04.jpg scan_box=428,733,515,804 size=700x571
2026-12-03 14:12:36 UTC  CROP  P21 P21_c02.jpg scan_box=1466,1119,1582,1183 size=700x386
2026-12-03 14:15:44 UTC  APPLY  places=23 changed=9 page_sha256=130802b7c2d9c5ac0a82df8ba1c4fdc3d0fb47dafb98b30d87df9aeac0602457 answers_sha256=3677a75a244b8cfa24f943288410343519a8dcf3024d24d2e028fd45ca7ac3a8 unknown_commands=0
2026-12-03 14:15:44 UTC  DONE  all conditions hold
```
