# How the run worked: FIXA81_77_070

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA81_77_070

Page: cote 77, scan 70. Written by tools/done.py from out/progress.log, 2026-12-01 15:44:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 42 |
| steps 3 and 4, cut with crop.py | 9 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 11 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 7.

## The log

```
2026-12-01 15:15:33 UTC  PLACES  places=18 pictures=6 his=0 placed_by_map=17
2026-12-01 15:16:17 UTC  CROP  P01 P01_c01.jpg scan_box=68,47,253,141 size=700x356
2026-12-01 15:16:17 UTC  CROP  P01 P01_c02.jpg scan_box=248,36,443,260 size=609x700
2026-12-01 15:16:17 UTC  CROP  P01 P01_c03.jpg scan_box=453,52,728,230 size=700x453
2026-12-01 15:16:17 UTC  CROP  P02 P02_c01.jpg scan_box=797,234,1165,322 size=700x167
2026-12-01 15:16:17 UTC  CROP  P02 P02_c02.jpg scan_box=648,312,1086,394 size=700x131
2026-12-01 15:16:17 UTC  CROP  P02 P02_c03.jpg scan_box=660,393,1056,478 size=700x150
2026-12-01 15:16:17 UTC  CROP  P02 P02_c04.jpg scan_box=995,493,1167,592 size=700x403
2026-12-01 15:16:18 UTC  CROP  P03 P03_c01.jpg scan_box=560,573,1072,700 size=700x174
2026-12-01 15:16:18 UTC  CROP  P03 P03_c02.jpg scan_box=660,692,958,794 size=700x240
2026-12-01 15:16:18 UTC  CROP  P03 P03_c03.jpg scan_box=946,698,1340,803 size=700x187
2026-12-01 15:16:18 UTC  CROP  P04 P04_c01.jpg scan_box=561,833,1058,951 size=700x166
2026-12-01 15:16:18 UTC  CROP  P04 P04_c02.jpg scan_box=566,932,923,1036 size=700x204
2026-12-01 15:16:18 UTC  CROP  P04 P04_c03.jpg scan_box=1156,928,1505,1039 size=700x223
2026-12-01 15:16:19 UTC  CROP  P04 P04_c04.jpg scan_box=220,1006,837,1128 size=700x138
2026-12-01 15:16:19 UTC  CROP  P04 P04_c05.jpg scan_box=502,1180,718,1289 size=700x353
2026-12-01 15:16:19 UTC  CROP  P04 P04_c06.jpg scan_box=706,1241,1152,1438 size=700x309
2026-12-01 15:16:19 UTC  CROP  P04 P04_c07.jpg scan_box=1117,1232,1543,1425 size=700x317
2026-12-01 15:16:19 UTC  CROP  P04 P04_c08.jpg scan_box=831,1407,1346,1535 size=700x174
2026-12-01 15:16:19 UTC  CROP  P05 P05_c01.jpg scan_box=1083,1054,1662,1151 size=700x117
2026-12-01 15:16:19 UTC  CROP  P06 P06_c01.jpg scan_box=227,1499,355,1560 size=700x334
2026-12-01 15:16:20 UTC  CROP  P07 P07_c01.jpg scan_box=362,1542,698,1655 size=700x235
2026-12-01 15:16:20 UTC  CROP  P07 P07_c02.jpg scan_box=769,1537,1007,1760 size=700x656
2026-12-01 15:16:20 UTC  CROP  P07 P07_c03.jpg scan_box=1010,1528,1537,1697 size=700x224
2026-12-01 15:16:20 UTC  CROP  P07 P07_c04.jpg scan_box=1129,1681,1620,1806 size=700x178
2026-12-01 15:16:20 UTC  CROP  P08 P08_c01.jpg scan_box=915,1813,1058,1893 size=700x392
2026-12-01 15:16:20 UTC  CROP  P09 P09_c01.jpg scan_box=559,1949,655,2014 size=700x474
2026-12-01 15:16:20 UTC  CROP  P10 P10_c01.jpg scan_box=887,1894,1528,2008 size=700x124
2026-12-01 15:16:20 UTC  CROP  P11 P11_c01.jpg scan_box=219,2042,397,2109 size=700x263
2026-12-01 15:16:20 UTC  CROP  P12 P12_c01.jpg scan_box=826,2003,1027,2104 size=700x352
2026-12-01 15:16:21 UTC  CROP  P13 P13_c01.jpg scan_box=963,2094,1173,2181 size=700x290
2026-12-01 15:16:21 UTC  CROP  P14 P14_c01.jpg scan_box=506,2178,918,2271 size=700x158
2026-12-01 15:16:21 UTC  CROP  P14 P14_c02.jpg scan_box=884,2172,1165,2278 size=700x264
2026-12-01 15:16:21 UTC  CROP  P15 P15_c01.jpg scan_box=1251,2200,1418,2258 size=700x243
2026-12-01 15:16:21 UTC  CROP  P16 P16_c01.jpg scan_box=190,2256,692,2346 size=700x125
2026-12-01 15:16:21 UTC  CROP  P17 P17_c01.jpg scan_box=1082,2243,1368,2321 size=700x191
2026-12-01 15:16:21 UTC  CROP  P18 P18_c01.jpg scan_box=31,1348,752,1540 size=700x186 on=page.jpg
2026-12-01 15:17:07 UTC  CROP  P03 P03_c04.jpg scan_box=758,565,873,679 size=700x694
2026-12-01 15:17:07 UTC  CROP  P03 P03_c05.jpg scan_box=1173,703,1337,804 size=700x431
2026-12-01 15:17:07 UTC  CROP  P04 P04_c09.jpg scan_box=864,1055,1199,1142 size=700x182
2026-12-01 15:17:07 UTC  CROP  P05 P05_c02.jpg scan_box=1492,1245,1674,1401 size=700x600
2026-12-01 15:17:07 UTC  CROP  P10 P10_c02.jpg scan_box=1190,1926,1506,2008 size=700x182
2026-12-01 15:17:07 UTC  CROP  P18 P18_c02.jpg scan_box=135,1396,736,1524 size=700x149 on=page.jpg
2026-12-01 15:17:12 UTC  READINGS  places=18 letters=30 seen_sha256=bc3289be1765e9101960d79ab18cde2f343f3c1d93506ead06c28dcbdbf8d355
2026-12-01 15:17:32 UTC  CROP  P16 P16_c02.jpg scan_box=292,2285,415,2338 size=700x302
2026-12-01 15:17:32 UTC  CROP  P16 P16_c03.jpg scan_box=500,2271,670,2339 size=700x280
2026-12-01 15:17:32 UTC  CROP  P04 P04_c10.jpg scan_box=1178,946,1348,1035 size=700x366
2026-12-01 15:17:32 UTC  CROP  P05 P05_c03.jpg scan_box=601,1276,946,1392 size=700x235
2026-12-01 15:17:32 UTC  CROP  P05 P05_c04.jpg scan_box=785,1402,1315,1525 size=700x162
2026-12-01 15:17:32 UTC  CROP  P07 P07_c05.jpg scan_box=771,1666,1601,1781 size=700x97
2026-12-01 15:17:32 UTC  CROP  P01 P01_c04.jpg scan_box=77,48,182,127 size=700x527
2026-12-01 15:17:32 UTC  CROP  P02 P02_c05.jpg scan_box=1087,309,1607,401 size=700x124
2026-12-01 15:17:32 UTC  CROP  P03 P03_c06.jpg scan_box=983,594,1071,675 size=700x644
2026-12-01 15:18:52 UTC  APPLY  places=18 changed=8 page_sha256=38e6bbc71990a1fff68c1fcb2747e8d4823e5ceacea1452c51a97ebfe515eb60 answers_sha256=b0913b87a284addeb83f2b5cc20116250910421823a7a1926e6264663b8138c1 unknown_commands=0
2026-12-01 15:19:17 UTC  DONE  all conditions hold
2026-12-01 15:44:43 UTC  DONE  all conditions hold
```
