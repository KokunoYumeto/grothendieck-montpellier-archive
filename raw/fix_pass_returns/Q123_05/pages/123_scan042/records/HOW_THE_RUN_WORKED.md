# How the run worked: Q123_05_123_042

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q123_05_123_042

Page: cote 123, scan 42. Written by tools/done.py from out/progress.log, 2026-12-03 08:48:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 52 place pictures, 14 `_his` pictures |
| step 2, cut with crop.py | 51 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

52 places listed.

| by choice | places |
|---|---|
| a letter | 21 |
| mine | 6 |
| open | 25 |

| decided by | places |
|---|---|
| INK | 16 |
| PAGE | 2 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 11 |
| STROKE | 21 |

| confidence | places |
|---|---|
| high | 27 |
| low | 7 |
| medium | 18 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 35 |
| kept, without a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:41:37 UTC  PLACES  places=52 pictures=6 his=14 placed_by_map=53
2026-12-03 08:42:56 UTC  CROP  P02 P02_c01.jpg scan_box=644,65,971,131 size=700x141
2026-12-03 08:42:57 UTC  CROP  P04 P04_c01.jpg scan_box=367,141,723,199 size=700x114
2026-12-03 08:42:57 UTC  CROP  P05 P05_c01.jpg scan_box=990,115,1099,182 size=700x430
2026-12-03 08:42:57 UTC  CROP  P06 P06_c01.jpg scan_box=1278,102,1566,173 size=700x173
2026-12-03 08:42:57 UTC  CROP  P07 P07_c01.jpg scan_box=1212,174,1303,230 size=700x431
2026-12-03 08:42:57 UTC  CROP  P08 P08_c01.jpg scan_box=1415,241,1609,292 size=700x184
2026-12-03 08:42:57 UTC  CROP  P10 P10_c01.jpg scan_box=755,369,818,448 size=558x700
2026-12-03 08:42:57 UTC  CROP  P12 P12_c01.jpg scan_box=906,449,1282,544 size=700x177
2026-12-03 08:42:58 UTC  CROP  P14 P14_c01.jpg scan_box=1014,533,1078,623 size=498x700 on=G01
2026-12-03 08:42:58 UTC  CROP  P15 P15_c01.jpg scan_box=580,594,1034,685 size=700x140
2026-12-03 08:42:58 UTC  CROP  P16 P16_c01.jpg scan_box=788,668,1284,758 size=700x127
2026-12-03 08:42:58 UTC  CROP  P17 P17_c01.jpg scan_box=372,790,482,872 size=700x522
2026-12-03 08:42:58 UTC  CROP  P18 P18_c01.jpg scan_box=468,786,767,872 size=700x201
2026-12-03 08:42:58 UTC  CROP  P19 P19_c01.jpg scan_box=796,772,988,851 size=700x288
2026-12-03 08:42:58 UTC  CROP  P20 P20_c01.jpg scan_box=1104,839,1198,895 size=700x417
2026-12-03 08:42:59 UTC  CROP  P21 P21_c01.jpg scan_box=617,847,896,920 size=700x183
2026-12-03 08:42:59 UTC  CROP  P22 P22_c01.jpg scan_box=264,927,472,1004 size=700x259 on=G03
2026-12-03 08:42:59 UTC  CROP  P23 P23_c01.jpg scan_box=634,914,848,978 size=700x209 on=G03
2026-12-03 08:42:59 UTC  CROP  P24 P24_c01.jpg scan_box=1261,887,1546,983 size=700x236 on=G03
2026-12-03 08:42:59 UTC  CROP  P25 P25_c01.jpg scan_box=695,1058,848,1105 size=700x215 on=G03
2026-12-03 08:42:59 UTC  CROP  P26 P26_c01.jpg scan_box=928,1006,1223,1095 size=700x211 on=G03
2026-12-03 08:42:59 UTC  CROP  P27 P27_c01.jpg scan_box=1441,994,1644,1059 size=700x224 on=G03
2026-12-03 08:43:00 UTC  CROP  P28 P28_c01.jpg scan_box=246,1217,382,1270 size=700x273 on=G03
2026-12-03 08:43:00 UTC  CROP  P29 P29_c01.jpg scan_box=480,1193,774,1264 size=700x169 on=G03
2026-12-03 08:43:00 UTC  CROP  P30 P30_c01.jpg scan_box=1434,1145,1558,1202 size=700x322 on=G03
2026-12-03 08:43:00 UTC  CROP  P31 P31_c01.jpg scan_box=1024,1193,1371,1261 size=700x137 on=G03
2026-12-03 08:43:00 UTC  CROP  P34 P34_c01.jpg scan_box=884,1345,1451,1403 size=700x72 on=G04
2026-12-03 08:43:00 UTC  CROP  P37 P37_c01.jpg scan_box=1058,1490,1607,1570 size=700x102 on=G04
2026-12-03 08:43:01 UTC  CROP  P39 P39_c01.jpg scan_box=948,1588,1182,1659 size=700x212
2026-12-03 08:43:01 UTC  CROP  P40 P40_c01.jpg scan_box=756,1654,898,1747 size=700x458
2026-12-03 08:43:01 UTC  CROP  P41 P41_c01.jpg scan_box=1099,1658,1168,1728 size=690x700
2026-12-03 08:43:01 UTC  CROP  P42 P42_c01.jpg scan_box=1352,1646,1418,1714 size=679x700
2026-12-03 08:43:01 UTC  CROP  P43 P43_c01.jpg scan_box=442,1755,653,1836 size=700x269
2026-12-03 08:43:01 UTC  CROP  P44 P44_c01.jpg scan_box=650,1760,747,1819 size=700x426
2026-12-03 08:43:02 UTC  CROP  P45 P45_c01.jpg scan_box=926,1803,1024,1873 size=700x500
2026-12-03 08:43:02 UTC  CROP  P46 P46_c01.jpg scan_box=1137,1786,1261,1855 size=700x390
2026-12-03 08:43:02 UTC  CROP  P47 P47_c01.jpg scan_box=680,1870,866,1942 size=700x271
2026-12-03 08:43:02 UTC  CROP  P48 P48_c01.jpg scan_box=687,1935,820,1996 size=700x321
2026-12-03 08:43:02 UTC  CROP  P49 P49_c01.jpg scan_box=475,1982,554,2048 size=700x585
2026-12-03 08:43:02 UTC  CROP  P50 P50_c01.jpg scan_box=887,1945,996,2031 size=700x552
2026-12-03 08:43:02 UTC  CROP  P51 P51_c01.jpg scan_box=1132,1938,1432,2019 size=700x189
2026-12-03 08:43:03 UTC  CROP  P52 P52_c01.jpg scan_box=1454,1942,1649,2025 size=700x298
2026-12-03 08:43:03 UTC  CROP  P53 P53_c01.jpg scan_box=308,2039,784,2130 size=700x134
2026-12-03 08:43:03 UTC  CROP  P54 P54_c01.jpg scan_box=17,28,148,630 size=152x700 on=G01
2026-12-03 08:43:03 UTC  CROP  P55 P55_c01.jpg scan_box=31,734,221,935 size=662x700 on=G02
2026-12-03 08:43:03 UTC  CROP  P57 P57_c01.jpg scan_box=23,1206,305,1606 size=494x700 on=M01
2026-12-03 08:43:30 UTC  CROP  P20 P20_c02.jpg scan_box=1371,759,1586,820 size=700x199 on=G02
2026-12-03 08:43:31 UTC  CROP  P24 P24_c02.jpg scan_box=1202,817,1640,921 size=700x166 on=G02
2026-12-03 08:43:31 UTC  CROP  P41 P41_c02.jpg scan_box=1264,1655,1342,1717 size=700x556 on=G04
2026-12-03 08:43:31 UTC  CROP  P15 P15_c02.jpg scan_box=1171,608,1380,687 size=700x265 on=G01
2026-12-03 08:43:31 UTC  CROP  P52 P52_c02.jpg scan_box=313,2037,550,2105 size=700x201 on=G05
2026-12-03 08:44:55 UTC  READINGS  places=52 letters=102 seen_sha256=8b2693bb29df3899da7c63523f73a4c02884154b7418a254de4ae8b57bb4acbf
2026-12-03 08:46:14 UTC  CROP  X01 X01_c01.jpg scan_box=823,128,998,195 size=700x268 on=G01
2026-12-03 08:46:14 UTC  CROP  P35 P35_c01.jpg scan_box=688,1453,1367,1521 size=700x70 on=G04
2026-12-03 08:48:19 UTC  APPLY  places=52 changed=13 page_sha256=27711785edf74cdeae5943473dbe89755e3eff2723652edb56a682f7b66af89f answers_sha256=4df4252eddf2ecfc142afe91aeca949ed9b86db480a65ec13c91a476e3a2baae unknown_commands=0
2026-12-03 08:48:19 UTC  DONE  all conditions hold
```
