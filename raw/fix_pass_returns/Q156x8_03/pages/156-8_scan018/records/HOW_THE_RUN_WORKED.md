# How the run worked: Q156x8_03_156-8_018

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_03_156-8_018

Page: cote 156-8, scan 18. Written by tools/done.py from out/progress.log, 2026-12-03 09:30:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 34 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 38 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

34 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 15 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 8 |
| SKELETON | 10 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 26 |
| low | 4 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 26 |
| changed, without a close-up | 2 |
| kept, on a close-up | 8 |

Changed without a close-up: X01 (none (G05 x0.90)), X02 (none (G05 x0.90)).

## The log

```
2026-12-03 09:10:24 UTC  PLACES  places=34 pictures=6 his=0 placed_by_map=34
2026-12-03 09:11:40 UTC  CROP  P01 P01_c01.jpg scan_box=354,128,662,203 size=700x170
2026-12-03 09:11:40 UTC  CROP  P02 P02_c01.jpg scan_box=675,123,1050,199 size=700x142
2026-12-03 09:11:40 UTC  CROP  P03 P03_c01.jpg scan_box=974,119,1100,194 size=700x417
2026-12-03 09:11:41 UTC  CROP  P04 P04_c01.jpg scan_box=375,205,697,282 size=700x167
2026-12-03 09:11:41 UTC  CROP  P05 P05_c01.jpg scan_box=695,209,789,273 size=700x477
2026-12-03 09:11:41 UTC  CROP  P06 P06_c01.jpg scan_box=1290,200,1489,277 size=700x271
2026-12-03 09:11:41 UTC  CROP  P07 P07_c01.jpg scan_box=787,294,1040,378 size=700x232
2026-12-03 09:11:41 UTC  CROP  P09 P09_c01.jpg scan_box=827,398,897,464 size=700x660
2026-12-03 09:11:41 UTC  CROP  P10 P10_c01.jpg scan_box=1367,382,1453,457 size=700x610
2026-12-03 09:11:42 UTC  CROP  P11 P11_c01.jpg scan_box=1521,388,1665,460 size=700x350
2026-12-03 09:11:42 UTC  CROP  P12 P12_c01.jpg scan_box=1355,426,1665,510 size=700x190
2026-12-03 09:11:42 UTC  CROP  P13 P13_c01.jpg scan_box=881,479,1138,586 size=700x291
2026-12-03 09:11:42 UTC  CROP  P14 P14_c01.jpg scan_box=321,593,910,692 size=700x118
2026-12-03 09:11:42 UTC  CROP  P15 P15_c01.jpg scan_box=328,654,1089,780 size=700x116
2026-12-03 09:11:42 UTC  CROP  P16 P16_c01.jpg scan_box=579,708,862,798 size=700x223
2026-12-03 09:11:42 UTC  CROP  P17 P17_c01.jpg scan_box=1194,745,1466,836 size=700x234
2026-12-03 09:11:43 UTC  CROP  P18 P18_c01.jpg scan_box=312,872,687,967 size=700x177
2026-12-03 09:11:43 UTC  CROP  P19 P19_c01.jpg scan_box=586,1085,1110,1203 size=700x158
2026-12-03 09:11:43 UTC  CROP  P20 P20_c01.jpg scan_box=334,1312,578,1433 size=700x347
2026-12-03 09:11:43 UTC  CROP  P21 P21_c01.jpg scan_box=502,1317,636,1415 size=700x512
2026-12-03 09:11:43 UTC  CROP  P22 P22_c01.jpg scan_box=755,1263,867,1386 size=637x700
2026-12-03 09:11:43 UTC  CROP  P23 P23_c01.jpg scan_box=1067,1249,1379,1344 size=700x213
2026-12-03 09:11:43 UTC  CROP  P24 P24_c01.jpg scan_box=349,1412,507,1543 size=700x580
2026-12-03 09:11:44 UTC  CROP  P25 P25_c01.jpg scan_box=1318,1341,1471,1417 size=700x348
2026-12-03 09:11:44 UTC  CROP  P26 P26_c01.jpg scan_box=1346,1425,1644,1526 size=700x237
2026-12-03 09:11:44 UTC  CROP  P27 P27_c01.jpg scan_box=344,1642,568,1737 size=700x297
2026-12-03 09:11:44 UTC  CROP  P28 P28_c01.jpg scan_box=504,1617,628,1721 size=700x587
2026-12-03 09:11:44 UTC  CROP  P29 P29_c01.jpg scan_box=480,1735,647,1816 size=700x340
2026-12-03 09:11:44 UTC  CROP  P30 P30_c01.jpg scan_box=383,1919,699,2014 size=700x210
2026-12-03 09:11:44 UTC  CROP  P31 P31_c01.jpg scan_box=1221,1864,1474,1951 size=700x241
2026-12-03 09:11:45 UTC  CROP  P32 P32_c01.jpg scan_box=632,2159,910,2249 size=700x227
2026-12-03 09:11:45 UTC  CROP  P33 P33_c01.jpg scan_box=1075,2141,1218,2199 size=700x284
2026-12-03 09:11:45 UTC  CROP  P34 P34_c01.jpg scan_box=378,2298,563,2345 size=700x178
2026-12-03 09:11:45 UTC  CROP  P35 P35_c01.jpg scan_box=11,1710,337,2040 size=692x700
2026-12-03 09:11:45 UTC  CROP  P35 P35_c02.jpg scan_box=7,1510,395,1953 size=613x700 on=page.jpg
2026-12-03 09:11:45 UTC  CROP  P35 P35_c03.jpg scan_box=0,1829,518,2327 size=700x673 on=page.jpg
2026-12-03 09:13:40 UTC  CROP  P29 P29_c02.jpg scan_box=473,1786,604,1855 size=700x369
2026-12-03 09:13:40 UTC  CROP  P35 P35_c04.jpg scan_box=310,1621,721,2080 size=627x700 on=page.jpg
2026-12-03 09:15:39 UTC  READINGS  places=34 letters=59 seen_sha256=3cedaa16473c7fb205aa54fb8ffd4b36faef1a87d2d4acf85d8257aa89149636
2026-12-03 09:20:26 UTC  APPLY  places=34 changed=28 page_sha256=a02aaf3cd8cb8dcfcb2e0f32da28f440cd3a3145d34309290954d388cff58a94 answers_sha256=1f58d03d578f75ffde5e5139ec59cde13bccdc7cd8ea3036c7b5706ecdf3f749 unknown_commands=0
2026-12-03 09:20:27 UTC  DONE  all conditions hold
2026-12-03 09:30:12 UTC  DONE  all conditions hold
```
