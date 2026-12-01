# How the run worked: FIXA100_78_105

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA100_78_105

Page: cote 78, scan 105. Written by tools/done.py from out/progress.log, 2026-12-01 15:48:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 42 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 46 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

42 places listed.

| by choice | places |
|---|---|
| a letter | 34 |
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SKELETON | 6 |
| STROKE | 29 |

| confidence | places |
|---|---|
| high | 35 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 11:04:32 UTC  PLACES  places=55 pictures=4 his=0 placed_by_map=0
2026-12-01 11:07:16 UTC  CROP  P01 P01_c01.jpg scan_box=690,8,981,95 size=700x209
2026-12-01 11:07:18 UTC  CROP  P04 P04_c01.jpg scan_box=500,122,1042,208 size=700x111
2026-12-01 11:07:19 UTC  CROP  P06 P06_c01.jpg scan_box=962,222,1347,324 size=700x185
2026-12-01 11:07:20 UTC  CROP  P08 P08_c01.jpg scan_box=410,455,521,575 size=648x700
2026-12-01 11:07:20 UTC  CROP  P08 P08_c02.jpg scan_box=572,455,810,520 size=700x191
2026-12-01 11:07:22 UTC  CROP  P10 P10_c01.jpg scan_box=328,537,422,619 size=700x611
2026-12-01 11:07:23 UTC  CROP  P11 P11_c01.jpg scan_box=437,537,528,660 size=518x700
2026-12-01 11:07:25 UTC  CROP  P11 P11_c02.jpg scan_box=576,549,832,639 size=700x246
2026-12-01 11:07:27 UTC  CROP  P15 P15_c01.jpg scan_box=515,728,699,824 size=700x365
2026-12-01 11:07:27 UTC  CROP  P16 P16_c01.jpg scan_box=696,753,961,827 size=700x195
2026-12-01 11:07:29 UTC  CROP  P18 P18_c01.jpg scan_box=633,803,772,887 size=700x423
2026-12-01 11:07:30 UTC  CROP  P19 P19_c01.jpg scan_box=998,791,1170,867 size=700x309
2026-12-01 11:07:38 UTC  CROP  P20 P20_c01.jpg scan_box=288,922,490,1034 size=700x388
2026-12-01 11:07:39 UTC  CROP  P21 P21_c01.jpg scan_box=530,931,660,1029 size=700x528
2026-12-01 11:07:40 UTC  CROP  P22 P22_c01.jpg scan_box=718,921,961,1029 size=700x311
2026-12-01 11:07:41 UTC  CROP  P24 P24_c01.jpg scan_box=1377,903,1626,1032 size=700x363
2026-12-01 11:07:42 UTC  CROP  P26 P26_c01.jpg scan_box=422,1031,523,1102 size=700x492
2026-12-01 11:07:46 UTC  CROP  P27 P27_c01.jpg scan_box=526,1059,749,1148 size=700x279
2026-12-01 11:07:46 UTC  CROP  P28 P28_c01.jpg scan_box=539,1097,748,1189 size=700x308
2026-12-01 11:07:51 UTC  CROP  P29 P29_c01.jpg scan_box=1018,1107,1329,1185 size=700x176
2026-12-01 11:07:51 UTC  CROP  P30 P30_c01.jpg scan_box=1275,1128,1589,1306 size=700x397 on=G02
2026-12-01 11:07:52 UTC  CROP  P36 P36_c01.jpg scan_box=288,1512,468,1586 size=700x288
2026-12-01 11:07:53 UTC  CROP  P37 P37_c01.jpg scan_box=472,1499,707,1588 size=700x265
2026-12-01 11:07:54 UTC  CROP  P41 P41_c01.jpg scan_box=997,1545,1528,1660 size=700x152
2026-12-01 11:08:00 UTC  CROP  P43 P43_c01.jpg scan_box=280,1809,407,1909 size=700x551 on=G04
2026-12-01 11:08:07 UTC  CROP  P44 P44_c01.jpg scan_box=1104,1777,1356,1848 size=700x197
2026-12-01 11:08:11 UTC  CROP  P45 P45_c01.jpg scan_box=281,1895,646,2001 size=700x203
2026-12-01 11:08:11 UTC  CROP  P46 P46_c01.jpg scan_box=898,1879,990,1963 size=700x639
2026-12-01 11:08:12 UTC  CROP  P47 P47_c01.jpg scan_box=970,1870,1207,1951 size=700x239
2026-12-01 11:08:12 UTC  CROP  P48 P48_c01.jpg scan_box=1190,1956,1296,2030 size=700x489
2026-12-01 11:08:13 UTC  CROP  P49 P49_c01.jpg scan_box=492,2033,710,2152 size=700x382
2026-12-01 11:08:14 UTC  CROP  P49 P49_c02.jpg scan_box=731,2028,930,2131 size=700x362
2026-12-01 11:08:15 UTC  CROP  P50 P50_c01.jpg scan_box=285,2161,515,2267 size=700x323
2026-12-01 11:08:22 UTC  CROP  P51 P51_c01.jpg scan_box=1294,2144,1386,2246 size=631x700
2026-12-01 11:08:23 UTC  CROP  P52 P52_c01.jpg scan_box=660,2230,870,2316 size=700x287
2026-12-01 11:08:24 UTC  CROP  P54 P54_c01.jpg scan_box=1155,2196,1382,2302 size=700x327
2026-12-01 11:08:25 UTC  CROP  P55 P55_c01.jpg scan_box=52,60,396,669 size=395x700 on=page.jpg
2026-12-01 15:05:37 UTC  PLACES  places=42 pictures=5 his=0 placed_by_map=42
2026-12-01 15:06:22 UTC  CROP  P05 P05_c01.jpg scan_box=250,232,669,340 size=700x180
2026-12-01 15:06:23 UTC  CROP  P13 P13_c01.jpg scan_box=542,647,949,729 size=700x141
2026-12-01 15:06:23 UTC  CROP  P15 P15_c02.jpg scan_box=394,718,1037,805 size=700x95
2026-12-01 15:06:24 UTC  CROP  P15 P15_c03.jpg scan_box=1003,709,1510,796 size=700x120
2026-12-01 15:06:24 UTC  CROP  P30 P30_c02.jpg scan_box=1319,1025,1570,1111 size=700x240
2026-12-01 15:06:25 UTC  CROP  P33 P33_c01.jpg scan_box=850,1399,929,1460 size=700x541
2026-12-01 15:06:25 UTC  CROP  P34 P34_c01.jpg scan_box=1057,1372,1181,1458 size=700x485
2026-12-01 15:06:25 UTC  CROP  P43 P43_c02.jpg scan_box=1419,1668,1631,1753 size=700x281
2026-12-01 15:06:26 UTC  CROP  P49 P49_c03.jpg scan_box=1006,2052,1132,2159 size=700x594
2026-12-01 15:07:17 UTC  READINGS  places=42 letters=59 seen_sha256=392c4d57a9ac0c51fb56bf4e9b1f6b9137468ec1b2bef760687ef7e94fb685d9
2026-12-01 15:07:43 UTC  CROP  P49 P49_c04.jpg scan_box=640,2073,754,2148 size=700x461
2026-12-01 15:07:45 UTC  CROP  P43 P43_c03.jpg scan_box=293,1842,428,1912 size=700x363
2026-12-01 15:07:46 UTC  CROP  P41 P41_c02.jpg scan_box=1419,1545,1539,1626 size=700x472
2026-12-01 15:07:48 UTC  CROP  P28 P28_c02.jpg scan_box=554,1098,722,1179 size=700x338
2026-12-01 15:09:13 UTC  APPLY  places=42 changed=8 page_sha256=c381f30a1ee90668df3100954a187d292dbe0a1ce15c82414f3f47a01aabf7f4 answers_sha256=5efd93cb70a20de214fc35464213e6b404f1079f05b88d4d9d6cb4cd30586b01 unknown_commands=0
2026-12-01 15:09:13 UTC  DONE  all conditions hold
2026-12-01 15:45:55 UTC  DONE  all conditions hold
2026-12-01 15:48:50 UTC  APPLY  places=42 changed=8 page_sha256=c381f30a1ee90668df3100954a187d292dbe0a1ce15c82414f3f47a01aabf7f4 answers_sha256=21a0880b08f0104cb0ba300e359aab4c6ee436d5f82d5fd88ef4da82a88c2ed0 unknown_commands=0
2026-12-01 15:48:50 UTC  DONE  all conditions hold
```
