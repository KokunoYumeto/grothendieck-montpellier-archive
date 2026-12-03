# How the run worked: Q29_06_29_203

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_06_29_203

Page: cote 29, scan 203. Written by tools/done.py from out/progress.log, 2026-12-03 09:11:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 42 place pictures, 13 `_his` pictures |
| step 2, cut with crop.py | 47 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

42 places listed.

| by choice | places |
|---|---|
| a letter | 20 |
| mine | 9 |
| open | 13 |

| decided by | places |
|---|---|
| INK | 13 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 6 |
| STROKE | 19 |

| confidence | places |
|---|---|
| high | 25 |
| low | 5 |
| medium | 12 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 24 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 09:01:15 UTC  PLACES  places=42 pictures=5 his=13 placed_by_map=59
2026-12-03 09:02:39 UTC  CROP  P02 P02_c01.jpg scan_box=1051,154,1270,256 size=700x326
2026-12-03 09:02:39 UTC  CROP  P03 P03_c01.jpg scan_box=213,248,609,331 size=700x147
2026-12-03 09:02:39 UTC  CROP  P06 P06_c01.jpg scan_box=403,332,633,403 size=700x216
2026-12-03 09:02:39 UTC  CROP  P07 P07_c01.jpg scan_box=893,328,1021,397 size=700x377
2026-12-03 09:02:40 UTC  CROP  P09 P09_c01.jpg scan_box=463,391,1081,472 size=700x92
2026-12-03 09:02:40 UTC  CROP  P10 P10_c01.jpg scan_box=1476,374,1667,447 size=700x268
2026-12-03 09:02:40 UTC  CROP  P13 P13_c01.jpg scan_box=1294,508,1659,571 size=700x121
2026-12-03 09:02:40 UTC  CROP  P13 P13_c02.jpg scan_box=175,585,413,665 size=700x235
2026-12-03 09:02:40 UTC  CROP  P14 P14_c01.jpg scan_box=516,578,638,651 size=700x419
2026-12-03 09:02:40 UTC  CROP  P15 P15_c01.jpg scan_box=871,571,1016,660 size=700x430
2026-12-03 09:02:40 UTC  CROP  P16 P16_c01.jpg scan_box=1254,579,1335,654 size=700x648
2026-12-03 09:02:41 UTC  CROP  P17 P17_c01.jpg scan_box=985,638,1225,696 size=700x169
2026-12-03 09:02:41 UTC  CROP  P18 P18_c01.jpg scan_box=567,704,833,767 size=700x166
2026-12-03 09:02:41 UTC  CROP  P19 P19_c01.jpg scan_box=267,782,550,840 size=700x143
2026-12-03 09:02:41 UTC  CROP  P20 P20_c01.jpg scan_box=898,759,998,826 size=700x469
2026-12-03 09:02:41 UTC  CROP  P21 P21_c01.jpg scan_box=996,764,1095,825 size=700x431
2026-12-03 09:02:41 UTC  CROP  P22 P22_c01.jpg scan_box=1344,706,1661,796 size=700x199
2026-12-03 09:02:41 UTC  CROP  P23 P23_c01.jpg scan_box=257,842,362,910 size=700x453
2026-12-03 09:02:42 UTC  CROP  P25 P25_c01.jpg scan_box=1010,793,1200,891 size=700x361
2026-12-03 09:02:42 UTC  CROP  P26 P26_c01.jpg scan_box=1147,826,1304,903 size=700x343
2026-12-03 09:02:42 UTC  CROP  P29 P29_c01.jpg scan_box=784,998,1032,1117 size=700x336
2026-12-03 09:02:42 UTC  CROP  P32 P32_c01.jpg scan_box=928,1181,1300,1245 size=700x120
2026-12-03 09:02:42 UTC  CROP  P33 P33_c01.jpg scan_box=1310,1140,1474,1223 size=700x354
2026-12-03 09:03:36 UTC  CROP  P34 P34_c01.jpg scan_box=603,1237,827,1321 size=700x262
2026-12-03 09:03:36 UTC  CROP  P36 P36_c01.jpg scan_box=787,1336,1097,1414 size=700x176
2026-12-03 09:03:36 UTC  CROP  P37 P37_c01.jpg scan_box=1081,1274,1168,1336 size=700x499
2026-12-03 09:03:36 UTC  CROP  P38 P38_c01.jpg scan_box=1110,1320,1611,1407 size=700x122
2026-12-03 09:03:36 UTC  CROP  P39 P39_c01.jpg scan_box=455,1423,611,1506 size=700x372
2026-12-03 09:03:36 UTC  CROP  P41 P41_c01.jpg scan_box=1248,1384,1562,1466 size=700x183
2026-12-03 09:03:36 UTC  CROP  P42 P42_c01.jpg scan_box=1394,1365,1490,1430 size=700x474
2026-12-03 09:03:36 UTC  CROP  P43 P43_c01.jpg scan_box=1115,1494,1230,1568 size=700x450
2026-12-03 09:03:37 UTC  CROP  P44 P44_c01.jpg scan_box=1263,1452,1536,1551 size=700x254
2026-12-03 09:03:37 UTC  CROP  P45 P45_c01.jpg scan_box=1466,1432,1595,1526 size=700x510
2026-12-03 09:03:37 UTC  CROP  P46 P46_c01.jpg scan_box=319,1605,653,1682 size=700x161
2026-12-03 09:03:37 UTC  CROP  P47 P47_c01.jpg scan_box=1158,1523,1307,1600 size=700x362
2026-12-03 09:03:37 UTC  CROP  P49 P49_c01.jpg scan_box=682,1655,862,1741 size=700x334
2026-12-03 09:03:37 UTC  CROP  P51 P51_c01.jpg scan_box=296,1749,706,1829 size=700x137 on=G05
2026-12-03 09:03:37 UTC  CROP  P52 P52_c01.jpg scan_box=721,1741,831,1805 size=700x407 on=G05
2026-12-03 09:03:38 UTC  CROP  P53 P53_c01.jpg scan_box=913,1694,1041,1757 size=700x345 on=G05
2026-12-03 09:03:38 UTC  CROP  P57 P57_c01.jpg scan_box=1037,1828,1186,1919 size=700x428
2026-12-03 09:03:38 UTC  CROP  P58 P58_c01.jpg scan_box=430,1950,907,2020 size=700x103
2026-12-03 09:03:38 UTC  CROP  P59 P59_c01.jpg scan_box=628,2013,771,2100 size=700x426
2026-12-03 09:03:38 UTC  CROP  P59 P59_c02.jpg scan_box=902,1997,1288,2126 size=700x234
2026-12-03 09:05:08 UTC  CROP  P29 P29_c02.jpg scan_box=545,996,698,1087 size=700x416
2026-12-03 09:05:08 UTC  CROP  P02 P02_c02.jpg scan_box=1148,161,1267,260 size=700x582
2026-12-03 09:05:08 UTC  CROP  P59 P59_c03.jpg scan_box=330,2027,425,2100 size=700x538
2026-12-03 09:05:08 UTC  CROP  P21 P21_c02.jpg scan_box=1560,1375,1637,1443 size=700x618 on=G04
2026-12-03 09:06:19 UTC  READINGS  places=42 letters=84 seen_sha256=413bd2fc9799162d5a1e4920ee5fc0d866da7213db903e3123c20b0e2ab79bdb
2026-12-03 09:11:09 UTC  APPLY  places=42 changed=17 page_sha256=d7d11bf526f3932b68c75bf4716c3fabe54cf941094b51b778499c8fe25a5404 answers_sha256=816fd96e586c43732b9c700910cf8077ebb63f3e3234e95951249ff5509918ed unknown_commands=0
2026-12-03 09:11:09 UTC  DONE  all conditions hold
```
