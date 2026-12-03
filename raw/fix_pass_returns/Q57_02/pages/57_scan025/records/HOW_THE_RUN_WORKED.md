# How the run worked: Q57_02_57_025

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_02_57_025

Page: cote 57, scan 25. Written by tools/done.py from out/progress.log, 2026-12-03 14:17:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 22 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| PLAIN | 1 |
| SKELETON | 5 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 21 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 23 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:08:55 UTC  PLACES  places=26 pictures=6 his=0 placed_by_map=34
2026-12-03 14:11:02 UTC  CROP  P01 P01_c01.jpg scan_box=21,306,221,576 size=519x700 on=G02
2026-12-03 14:11:02 UTC  CROP  P02 P02_c01.jpg scan_box=962,20,1234,147 size=700x327
2026-12-03 14:11:02 UTC  CROP  P04 P04_c01.jpg scan_box=1020,142,1709,247 size=700x107
2026-12-03 14:11:03 UTC  CROP  P06 P06_c01.jpg scan_box=1467,235,1632,329 size=700x399
2026-12-03 14:11:03 UTC  CROP  P09 P09_c01.jpg scan_box=1356,442,1514,499 size=700x253
2026-12-03 14:11:03 UTC  CROP  P10 P10_c01.jpg scan_box=1309,501,1743,654 size=700x247
2026-12-03 14:11:03 UTC  CROP  P11 P11_c01.jpg scan_box=1478,551,1744,658 size=700x282
2026-12-03 14:11:03 UTC  CROP  P13 P13_c01.jpg scan_box=1067,616,1715,704 size=700x95
2026-12-03 14:11:03 UTC  CROP  P14 P14_c01.jpg scan_box=472,670,566,748 size=700x581
2026-12-03 14:11:04 UTC  CROP  P15 P15_c01.jpg scan_box=1109,670,1533,733 size=700x104
2026-12-03 14:11:04 UTC  CROP  P16 P16_c01.jpg scan_box=587,716,1360,771 size=700x50
2026-12-03 14:11:04 UTC  CROP  P18 P18_c01.jpg scan_box=362,769,593,823 size=700x164
2026-12-03 14:11:04 UTC  CROP  P19 P19_c01.jpg scan_box=688,753,990,816 size=700x146
2026-12-03 14:11:04 UTC  CROP  P20 P20_c01.jpg scan_box=462,951,679,1004 size=700x171
2026-12-03 14:11:04 UTC  CROP  P22 P22_c01.jpg scan_box=750,1126,1078,1226 size=700x213
2026-12-03 14:11:04 UTC  CROP  P23 P23_c01.jpg scan_box=1120,1249,1425,1335 size=700x197
2026-12-03 14:11:05 UTC  CROP  P24 P24_c01.jpg scan_box=744,1505,1147,1574 size=700x120
2026-12-03 14:11:05 UTC  CROP  P25 P25_c01.jpg scan_box=316,1561,962,1711 size=700x163
2026-12-03 14:11:05 UTC  CROP  P26 P26_c01.jpg scan_box=768,1548,944,1622 size=700x294
2026-12-03 14:11:05 UTC  CROP  P27 P27_c01.jpg scan_box=965,1637,1238,1713 size=700x195
2026-12-03 14:11:05 UTC  CROP  P28 P28_c01.jpg scan_box=1411,1641,1492,1699 size=700x501
2026-12-03 14:11:05 UTC  CROP  P30 P30_c01.jpg scan_box=727,1943,1125,2020 size=700x135
2026-12-03 14:11:06 UTC  CROP  P31 P31_c01.jpg scan_box=1234,1964,1720,2050 size=700x124
2026-12-03 14:11:06 UTC  CROP  P37 P37_c01.jpg scan_box=23,1595,297,1825 size=700x588
2026-12-03 14:11:06 UTC  CROP  P38 P38_c01.jpg scan_box=202,1826,297,1897 size=700x523
2026-12-03 14:11:40 UTC  CROP  P09 P09_c02.jpg scan_box=1123,425,1424,505 size=700x186
2026-12-03 14:11:41 UTC  CROP  P15 P15_c02.jpg scan_box=1197,680,1498,739 size=700x137
2026-12-03 14:11:41 UTC  CROP  P19 P19_c02.jpg scan_box=860,740,1014,803 size=700x286
2026-12-03 14:11:41 UTC  CROP  P35 P35_c01.jpg scan_box=11,2133,115,2208 size=700x505 on=page.jpg
2026-12-03 14:11:41 UTC  CROP  P38 P38_c02.jpg scan_box=87,1844,277,1959 size=700x424 on=page.jpg
2026-12-03 14:12:39 UTC  READINGS  places=26 letters=52 seen_sha256=841a21c6516577b8e759d609abb317310a528f02631a417dbe2bece6bb65fba6
2026-12-03 14:14:08 UTC  CROP  P22 P22_c02.jpg scan_box=888,1126,1049,1216 size=700x391
2026-12-03 14:14:09 UTC  CROP  P35 P35_c02.jpg scan_box=7,67,277,439 size=508x700 on=page.jpg
2026-12-03 14:17:06 UTC  APPLY  places=26 changed=3 page_sha256=92f3ed11f049d8127246726121187a76889b3788f6c9e4a2531628f1ccb572a5 answers_sha256=7ef12e5c11c3c29f06bc40a72d7e71aede46c832e92f24aade780e7826241080 unknown_commands=0
2026-12-03 14:17:07 UTC  DONE  all conditions hold
```
