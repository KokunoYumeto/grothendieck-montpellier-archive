# How the run worked: FIXA71_83_141

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA71_83_141

Page: cote 83, scan 141. Written by tools/done.py from out/progress.log, 2026-12-01 15:31:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SKELETON | 4 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 10 |
| low | 6 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:45:00 UTC  PLACES  places=18 pictures=8 his=0 placed_by_map=0
2026-12-01 10:46:05 UTC  CROP  P01 P01_c01.jpg scan_box=279,86,454,176 size=700x360
2026-12-01 10:46:05 UTC  CROP  P02 P02_c01.jpg scan_box=574,227,778,335 size=700x371 on=page.jpg
2026-12-01 10:46:05 UTC  CROP  P02 P02_c02.jpg scan_box=901,211,1089,339 size=700x477 on=page.jpg
2026-12-01 10:46:06 UTC  CROP  P02 P02_c03.jpg scan_box=1152,211,1408,347 size=700x372 on=page.jpg
2026-12-01 10:46:06 UTC  CROP  P03 P03_c01.jpg scan_box=446,477,614,578 size=700x421
2026-12-01 10:46:06 UTC  CROP  P04 P04_c01.jpg scan_box=1101,572,1217,696 size=655x700
2026-12-01 10:46:06 UTC  CROP  P05 P05_c01.jpg scan_box=530,729,1041,873 size=700x197 on=page.jpg
2026-12-01 10:46:07 UTC  CROP  P06 P06_c01.jpg scan_box=562,896,732,995 size=700x408
2026-12-01 10:46:07 UTC  CROP  P06 P06_c02.jpg scan_box=861,894,1365,989 size=700x132
2026-12-01 10:46:07 UTC  CROP  P07 P07_c01.jpg scan_box=559,1156,761,1256 size=700x347
2026-12-01 10:46:07 UTC  CROP  P07 P07_c02.jpg scan_box=847,1146,1119,1253 size=700x275
2026-12-01 10:46:08 UTC  CROP  P07 P07_c03.jpg scan_box=1200,1131,1518,1234 size=700x227
2026-12-01 10:46:08 UTC  CROP  P08 P08_c01.jpg scan_box=841,1274,1075,1377 size=700x308
2026-12-01 10:46:08 UTC  CROP  P09 P09_c01.jpg scan_box=1163,1280,1423,1363 size=700x223
2026-12-01 10:46:09 UTC  CROP  P10 P10_c01.jpg scan_box=757,1396,1009,1490 size=700x261
2026-12-01 10:46:09 UTC  CROP  P11 P11_c01.jpg scan_box=1103,1365,1463,1458 size=700x181
2026-12-01 10:46:19 UTC  CROP  P12 P12_c01.jpg scan_box=596,1589,913,1719 size=700x287
2026-12-01 10:46:20 UTC  CROP  P12 P12_c02.jpg scan_box=967,1564,1227,1738 size=700x468
2026-12-01 10:46:20 UTC  CROP  P12 P12_c03.jpg scan_box=1072,1573,1264,1725 size=700x554 on=page.jpg
2026-12-01 10:46:22 UTC  CROP  P13 P13_c01.jpg scan_box=252,1842,399,1965 size=700x586
2026-12-01 10:46:23 UTC  CROP  P14 P14_c01.jpg scan_box=522,1842,858,1905 size=700x131
2026-12-01 10:46:23 UTC  CROP  P15 P15_c01.jpg scan_box=1097,1804,1208,1893 size=700x561
2026-12-01 10:46:24 UTC  CROP  P16 P16_c01.jpg scan_box=265,1926,737,2076 size=700x222
2026-12-01 10:46:24 UTC  CROP  P17 P17_c01.jpg scan_box=963,1901,1405,1989 size=700x139
2026-12-01 10:46:26 UTC  CROP  P18 P18_c01.jpg scan_box=654,2131,1001,2251 size=700x242 on=page.jpg
2026-12-01 10:47:03 UTC  CROP  P17 P17_c02.jpg scan_box=1237,1903,1449,1986 size=700x274
2026-12-01 10:47:03 UTC  CROP  P01 P01_c02.jpg scan_box=469,84,629,185 size=700x442
2026-12-01 10:47:27 UTC  READINGS  places=18 letters=25 seen_sha256=702d82ac7a0908953fa8fdfe9325cfc4fd25328a0d8ab3d2712bf41ad703324e
2026-12-01 10:48:54 UTC  APPLY  places=18 changed=5 page_sha256=6553ba28e3b8ff7ce2656636f7d4af5795215b55087113fb7fd842866422d730 answers_sha256=448652a7fce90e221919f2ea0818d27cba520f526ff39d6755435ed2ed44f68f unknown_commands=0
2026-12-01 10:49:05 UTC  DONE  all conditions hold
2026-12-01 15:31:34 UTC  DONE  all conditions hold
```
