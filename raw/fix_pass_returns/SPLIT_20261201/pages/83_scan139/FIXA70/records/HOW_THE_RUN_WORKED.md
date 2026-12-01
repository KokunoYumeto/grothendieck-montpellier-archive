# How the run worked: FIXA70_83_139

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA70_83_139

Page: cote 83, scan 139. Written by tools/done.py from out/progress.log, 2026-12-01 15:43:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 42 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 1 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 13 |
| medium | 3 |

Flags (out/flags.tsv): 5.

## The log

```
2026-12-01 15:32:09 UTC  PLACES  places=16 pictures=6 his=0 placed_by_map=16
2026-12-01 15:32:43 UTC  CROP  P01 P01_c01.jpg scan_box=825,77,989,167 size=700x384
2026-12-01 15:32:44 UTC  CROP  P04 P04_c01.jpg scan_box=1535,98,1636,158 size=700x416
2026-12-01 15:32:44 UTC  CROP  P05 P05_c01.jpg scan_box=397,174,655,258 size=700x228
2026-12-01 15:32:44 UTC  CROP  P06 P06_c01.jpg scan_box=902,165,997,269 size=639x700
2026-12-01 15:32:44 UTC  CROP  P07 P07_c01.jpg scan_box=519,279,744,360 size=700x252
2026-12-01 15:32:44 UTC  CROP  P07 P07_c02.jpg scan_box=826,272,1097,361 size=700x230
2026-12-01 15:32:44 UTC  CROP  P08 P08_c01.jpg scan_box=545,469,901,538 size=700x136
2026-12-01 15:32:44 UTC  CROP  P08 P08_c02.jpg scan_box=1027,443,1445,528 size=700x142
2026-12-01 15:32:44 UTC  CROP  P09 P09_c01.jpg scan_box=513,663,864,742 size=700x158
2026-12-01 15:32:44 UTC  CROP  P09 P09_c02.jpg scan_box=874,662,1203,741 size=700x168
2026-12-01 15:32:44 UTC  CROP  P09 P09_c03.jpg scan_box=1193,666,1533,743 size=700x159
2026-12-01 15:32:44 UTC  CROP  P10 P10_c01.jpg scan_box=421,873,771,978 size=700x210
2026-12-01 15:32:44 UTC  CROP  P10 P10_c02.jpg scan_box=771,876,1070,976 size=700x234
2026-12-01 15:32:44 UTC  CROP  P10 P10_c03.jpg scan_box=1067,872,1279,976 size=700x343
2026-12-01 15:32:44 UTC  CROP  P10 P10_c04.jpg scan_box=1273,862,1656,1036 size=700x318
2026-12-01 15:32:44 UTC  CROP  P14 P14_c01.jpg scan_box=418,1243,789,1326 size=700x157
2026-12-01 15:32:44 UTC  CROP  P14 P14_c02.jpg scan_box=887,1224,1230,1311 size=700x178
2026-12-01 15:32:44 UTC  CROP  P15 P15_c01.jpg scan_box=261,1341,381,1423 size=700x478
2026-12-01 15:32:44 UTC  CROP  P15 P15_c02.jpg scan_box=513,1322,875,1415 size=700x180
2026-12-01 15:32:44 UTC  CROP  P15 P15_c03.jpg scan_box=979,1321,1322,1409 size=700x180
2026-12-01 15:32:44 UTC  CROP  P18 P18_c01.jpg scan_box=646,1653,718,1781 size=394x700
2026-12-01 15:32:44 UTC  CROP  P18 P18_c02.jpg scan_box=704,1641,1297,1771 size=700x153
2026-12-01 15:32:44 UTC  CROP  P18 P18_c03.jpg scan_box=1317,1636,1676,1769 size=700x259
2026-12-01 15:32:44 UTC  CROP  P20 P20_c01.jpg scan_box=589,1824,1364,1916 size=700x83
2026-12-01 15:32:44 UTC  CROP  P21 P21_c01.jpg scan_box=630,1909,1310,1990 size=700x83
2026-12-01 15:32:44 UTC  CROP  P23 P23_c01.jpg scan_box=524,2079,728,2142 size=700x216
2026-12-01 15:32:44 UTC  CROP  P23 P23_c02.jpg scan_box=727,2059,1085,2133 size=700x145
2026-12-01 15:32:45 UTC  CROP  P23 P23_c03.jpg scan_box=1074,2058,1289,2132 size=700x241
2026-12-01 15:32:45 UTC  CROP  P24 P24_c01.jpg scan_box=528,2132,1174,2260 size=700x139
2026-12-01 15:32:45 UTC  CROP  P26 P26_c01.jpg scan_box=588,2246,1027,2324 size=700x124
2026-12-01 15:32:45 UTC  CROP  P26 P26_c02.jpg scan_box=1021,2236,1437,2330 size=700x158
2026-12-01 15:33:20 UTC  CROP  P18 P18_c04.jpg scan_box=651,1663,703,1763 size=364x700
2026-12-01 15:33:20 UTC  CROP  P18 P18_c05.jpg scan_box=1613,1538,1673,1793 size=165x700 on=page
2026-12-01 15:33:20 UTC  CROP  P26 P26_c03.jpg scan_box=588,2258,659,2320 size=700x611
2026-12-01 15:33:20 UTC  CROP  P26 P26_c04.jpg scan_box=1330,2245,1390,2301 size=700x653
2026-12-01 15:33:20 UTC  CROP  P23 P23_c04.jpg scan_box=640,2082,713,2133 size=700x489
2026-12-01 15:33:20 UTC  CROP  P23 P23_c05.jpg scan_box=964,2076,1016,2131 size=662x700
2026-12-01 15:33:20 UTC  CROP  P23 P23_c06.jpg scan_box=1239,2076,1305,2121 size=700x477
2026-12-01 15:33:20 UTC  CROP  P08 P08_c03.jpg scan_box=1169,440,1312,511 size=700x348
2026-12-01 15:33:20 UTC  CROP  P09 P09_c04.jpg scan_box=890,665,1186,727 size=700x147
2026-12-01 15:33:20 UTC  CROP  P15 P15_c04.jpg scan_box=1166,1326,1321,1394 size=700x307
2026-12-01 15:33:20 UTC  CROP  P01 P01_c02.jpg scan_box=1281,75,1425,165 size=700x437
2026-12-01 15:33:50 UTC  READINGS  places=16 letters=22 seen_sha256=fb0dc5e0f4bf6968764d85cfaf5b1bdd44fd2d19079170e27897e7294298c916
2026-12-01 15:34:28 UTC  CROP  P10 P10_c05.jpg scan_box=533,883,615,966 size=692x700
2026-12-01 15:34:28 UTC  CROP  P10 P10_c06.jpg scan_box=830,879,913,960 size=700x683
2026-12-01 15:34:28 UTC  CROP  P10 P10_c07.jpg scan_box=984,884,1062,958 size=700x664
2026-12-01 15:34:28 UTC  CROP  P10 P10_c08.jpg scan_box=314,828,1661,1020 size=700x100 on=page
2026-12-01 15:34:28 UTC  CROP  P09 P09_c05.jpg scan_box=1461,637,1657,761 size=700x443 on=page
2026-12-01 15:34:28 UTC  CROP  P18 P18_c06.jpg scan_box=1593,1617,1681,1781 size=376x700 on=page
2026-12-01 15:34:28 UTC  CROP-REFUSED  P01 used=48 cap=48
2026-12-01 15:36:09 UTC  APPLY  places=16 changed=5 page_sha256=065ca24d7c76a7da2460c9d8bd99dc9775098389dcee3ece209c15f1d6be204d answers_sha256=4dfaae3dad9d5ee672e8fa81534a4500beec2926fc93c63a13468b1b5e262866 unknown_commands=0
2026-12-01 15:36:09 UTC  DONE  all conditions hold
2026-12-01 15:43:52 UTC  DONE  all conditions hold
```
