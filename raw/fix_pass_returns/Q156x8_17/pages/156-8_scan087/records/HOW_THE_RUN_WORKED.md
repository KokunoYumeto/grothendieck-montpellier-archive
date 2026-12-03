# How the run worked: Q156x8_17_156-8_087

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_17_156-8_087

Page: cote 156-8, scan 87. Written by tools/done.py from out/progress.log, 2026-12-03 14:19:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 13:46:44 UTC  PLACES  places=16 pictures=6 his=0 placed_by_map=21
2026-12-03 13:48:16 UTC  CROP  P02 P02_c01.jpg scan_box=1071,197,1283,290 size=700x307
2026-12-03 13:48:16 UTC  CROP  P02 P02_c02.jpg scan_box=1384,197,1532,296 size=700x468
2026-12-03 13:48:16 UTC  CROP  P03 P03_c01.jpg scan_box=558,388,834,563 size=700x444
2026-12-03 13:48:16 UTC  CROP  P03 P03_c02.jpg scan_box=921,393,1266,564 size=700x347
2026-12-03 13:48:17 UTC  CROP  P04 P04_c01.jpg scan_box=932,651,1496,741 size=700x112
2026-12-03 13:48:17 UTC  CROP  P08 P08_c01.jpg scan_box=417,1101,696,1195 size=700x236
2026-12-03 13:48:17 UTC  CROP  P09 P09_c01.jpg scan_box=1466,1085,1597,1165 size=700x427
2026-12-03 13:48:17 UTC  CROP  P10 P10_c01.jpg scan_box=368,1201,1197,1290 size=700x75
2026-12-03 13:48:17 UTC  CROP  P11 P11_c01.jpg scan_box=1283,1248,1590,1323 size=700x171
2026-12-03 13:48:17 UTC  CROP  P12 P12_c01.jpg scan_box=590,1375,1170,1474 size=700x119
2026-12-03 13:48:17 UTC  CROP  P12 P12_c02.jpg scan_box=610,1473,1353,1571 size=700x92
2026-12-03 13:48:18 UTC  CROP  P12 P12_c03.jpg scan_box=607,1572,724,1679 size=700x640
2026-12-03 13:48:18 UTC  CROP  P13 P13_c01.jpg scan_box=263,1749,731,1869 size=700x179
2026-12-03 13:48:18 UTC  CROP  P14 P14_c01.jpg scan_box=1205,1707,1437,1795 size=700x266
2026-12-03 13:48:18 UTC  CROP  P15 P15_c01.jpg scan_box=659,1795,939,1907 size=700x280
2026-12-03 13:48:18 UTC  CROP  P16 P16_c01.jpg scan_box=1352,1742,1634,1883 size=700x350
2026-12-03 13:48:18 UTC  CROP  P17 P17_c01.jpg scan_box=776,1924,887,2000 size=700x479
2026-12-03 13:48:18 UTC  CROP  P18 P18_c01.jpg scan_box=921,1915,1071,2025 size=700x513
2026-12-03 13:48:19 UTC  CROP  P19 P19_c01.jpg scan_box=288,1990,1157,2098 size=700x87
2026-12-03 13:48:19 UTC  CROP  P21 P21_c01.jpg scan_box=1377,2239,1662,2315 size=700x187
2026-12-03 13:48:19 UTC  CROP  X01 X01_c01.jpg scan_box=1300,778,1475,872 size=700x376 on=G02
2026-12-03 13:49:36 UTC  CROP  P10 P10_c02.jpg scan_box=667,1197,1206,1286 size=700x116
2026-12-03 13:57:57 UTC  READINGS  places=16 letters=31 seen_sha256=40efcb8e912461f6971e98fc1fdb2175beffe11d99c1181e004912934b60501b
2026-12-03 13:59:51 UTC  CROP  P22 P22_c01.jpg scan_box=1452,467,1661,577 size=700x368 on=G02
2026-12-03 14:01:20 UTC  APPLY  places=16 changed=9 page_sha256=24a06946d4924e10c2ab745f3bea6216dfb34d152af1f4aec1524e256b9f3810 answers_sha256=fb901b4ef66cb8144da4756563ce795413e7f423c448d6f6ac32ac32d4b875d4 unknown_commands=0
2026-12-03 14:01:20 UTC  DONE  all conditions hold
2026-12-03 14:19:51 UTC  DONE  all conditions hold
```
