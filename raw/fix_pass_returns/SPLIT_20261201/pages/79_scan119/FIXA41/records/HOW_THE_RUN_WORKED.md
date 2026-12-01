# How the run worked: FIXA41_79_119

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA41_79_119

Page: cote 79, scan 119. Written by tools/done.py from out/progress.log, 2026-12-01 15:43:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 13 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 13 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:26:03 UTC  PLACES  places=16 pictures=6 his=0 placed_by_map=15
2026-12-01 15:26:25 UTC  CROP  P01 P01_c01.jpg scan_box=1214,59,1325,161 size=700x643
2026-12-01 15:26:25 UTC  CROP  P03 P03_c01.jpg scan_box=324,262,530,329 size=700x228
2026-12-01 15:26:25 UTC  CROP  P04 P04_c01.jpg scan_box=560,335,710,429 size=700x439
2026-12-01 15:26:25 UTC  CROP  P04 P04_c02.jpg scan_box=710,335,1061,542 size=700x413
2026-12-01 15:26:25 UTC  CROP  P04 P04_c03.jpg scan_box=953,338,1427,428 size=700x133
2026-12-01 15:26:25 UTC  CROP  P05 P05_c01.jpg scan_box=1140,546,1283,638 size=700x450
2026-12-01 15:26:25 UTC  CROP  P06 P06_c01.jpg scan_box=911,629,1013,736 size=667x700
2026-12-01 15:26:26 UTC  CROP  P07 P07_c01.jpg scan_box=871,740,977,850 size=675x700
2026-12-01 15:26:26 UTC  CROP  P09 P09_c01.jpg scan_box=1112,938,1216,1033 size=700x639
2026-12-01 15:26:26 UTC  CROP  P11 P11_c01.jpg scan_box=403,1096,508,1217 size=607x700
2026-12-01 15:26:26 UTC  CROP  P12 P12_c01.jpg scan_box=254,1353,404,1501 size=700x691
2026-12-01 15:26:26 UTC  CROP  P12 P12_c02.jpg scan_box=443,1371,609,1483 size=700x472
2026-12-01 15:26:26 UTC  CROP  P12 P12_c03.jpg scan_box=658,1355,830,1538 size=658x700
2026-12-01 15:26:26 UTC  CROP  P12 P12_c04.jpg scan_box=1386,1409,1493,1509 size=700x654
2026-12-01 15:26:26 UTC  CROP  P13 P13_c01.jpg scan_box=946,1555,1053,1642 size=700x569
2026-12-01 15:26:26 UTC  CROP  P14 P14_c01.jpg scan_box=273,1751,360,1848 size=628x700
2026-12-01 15:26:26 UTC  CROP  P15 P15_c01.jpg scan_box=1243,1636,1337,1730 size=700x700
2026-12-01 15:26:26 UTC  CROP  P17 P17_c01.jpg scan_box=242,2064,347,2144 size=700x533
2026-12-01 15:26:26 UTC  CROP  P17 P17_c02.jpg scan_box=619,2008,870,2107 size=700x276
2026-12-01 15:26:26 UTC  CROP  P17 P17_c03.jpg scan_box=900,1961,1313,2073 size=700x190
2026-12-01 15:26:26 UTC  CROP  P18 P18_c01.jpg scan_box=1084,2079,1334,2166 size=700x244
2026-12-01 15:26:26 UTC  CROP  P19 P19_c01.jpg scan_box=288,2206,574,2305 size=700x242
2026-12-01 15:26:26 UTC  CROP  P22 P22_c01.jpg scan_box=23,1166,563,1669 size=700x652 on=page.jpg
2026-12-01 15:26:26 UTC  CROP  P22 P22_c02.jpg scan_box=27,1545,503,2001 size=700x671 on=page.jpg
2026-12-01 15:29:23 UTC  CROP  P22 P22_c03.jpg scan_box=11,1170,695,1653 size=700x494 on=page.jpg
2026-12-01 15:29:23 UTC  CROP  P22 P22_c04.jpg scan_box=0,1437,607,2021 size=700x673 on=page.jpg
2026-12-01 15:29:23 UTC  CROP  P04 P04_c04.jpg scan_box=1462,328,1667,432 size=700x355 on=G01
2026-12-01 15:30:00 UTC  READINGS  places=16 letters=22 seen_sha256=1b9452b1db4ce6bc07fbdd1605cc1666b4f89b834af7788c4825f86df4a5a784
2026-12-01 15:30:10 UTC  CROP  P03 P03_c02.jpg scan_box=1455,156,1589,234 size=700x407 on=G01
2026-12-01 15:30:10 UTC  CROP  P03 P03_c03.jpg scan_box=323,257,534,338 size=700x269 on=G01
2026-12-01 15:30:10 UTC  CROP  P22 P22_c05.jpg scan_box=36,1863,100,1934 size=631x700 on=M01
2026-12-01 15:31:28 UTC  APPLY-STOPPED  row P03: decided_by is 'OPEN MARK initial upright has a left hook and no distinct right cross; next tout has two ordinary t crosses | A invents cancellation, B omits two visible words; MATH Qualifies 
2026-12-01 15:31:38 UTC  APPLY  places=16 changed=5 page_sha256=11af202c52b11fbbfcefe879f92d50b322efd9477def40680f266076ecc4c6c7 answers_sha256=f9a9a3459f8412d33bf7e70a3e224773cb843643e43c53febf8742835abe8f9f unknown_commands=0
2026-12-01 15:31:49 UTC  DONE  all conditions hold
2026-12-01 15:43:50 UTC  DONE  all conditions hold
```
