# How the run worked: Q156x9_11_156-9_054

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_11_156-9_054

Page: cote 156-9, scan 54. Written by tools/done.py from out/progress.log, 2026-12-03 12:56:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 9 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 8 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 23 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:51:44 UTC  PLACES  places=27 pictures=7 his=0 placed_by_map=30
2026-12-03 12:52:38 UTC  CROP  P01 P01_c01.jpg scan_box=504,51,1107,196 size=700x168
2026-12-03 12:52:39 UTC  CROP  P02 P02_c01.jpg scan_box=288,315,469,394 size=700x306
2026-12-03 12:52:39 UTC  CROP  P03 P03_c01.jpg scan_box=266,514,477,582 size=700x226
2026-12-03 12:52:39 UTC  CROP  P04 P04_c01.jpg scan_box=449,572,843,683 size=700x197
2026-12-03 12:52:39 UTC  CROP  P05 P05_c01.jpg scan_box=753,682,821,766 size=567x700
2026-12-03 12:52:39 UTC  CROP  P06 P06_c01.jpg scan_box=1371,790,1650,894 size=700x261 on=G04
2026-12-03 12:52:39 UTC  CROP  P07 P07_c01.jpg scan_box=1011,884,1394,975 size=700x166
2026-12-03 12:52:40 UTC  CROP  P08 P08_c01.jpg scan_box=1089,892,1535,996 size=700x163
2026-12-03 12:52:40 UTC  CROP  P09 P09_c01.jpg scan_box=575,1015,948,1079 size=700x120
2026-12-03 12:52:40 UTC  CROP  P10 P10_c01.jpg scan_box=1158,981,1432,1060 size=700x202
2026-12-03 12:52:40 UTC  CROP  P11 P11_c01.jpg scan_box=300,1063,968,1139 size=700x80
2026-12-03 12:52:40 UTC  CROP  P13 P13_c01.jpg scan_box=935,1081,1606,1160 size=700x82
2026-12-03 12:52:41 UTC  CROP  P14 P14_c01.jpg scan_box=309,1146,1066,1221 size=700x69
2026-12-03 12:52:41 UTC  CROP  P15 P15_c01.jpg scan_box=921,1166,1225,1241 size=700x173
2026-12-03 12:52:41 UTC  CROP  P16 P16_c01.jpg scan_box=1323,1147,1457,1219 size=700x376
2026-12-03 12:52:41 UTC  CROP  P17 P17_c01.jpg scan_box=862,1237,956,1330 size=700x693
2026-12-03 12:52:41 UTC  CROP  P18 P18_c01.jpg scan_box=303,1390,659,1473 size=700x163
2026-12-03 12:52:41 UTC  CROP  P19 P19_c01.jpg scan_box=1292,1403,1577,1513 size=700x270
2026-12-03 12:52:42 UTC  CROP  P20 P20_c01.jpg scan_box=306,1604,401,1667 size=700x464
2026-12-03 12:52:42 UTC  CROP  P21 P21_c01.jpg scan_box=1061,1529,1197,1617 size=700x453
2026-12-03 12:52:42 UTC  CROP  P22 P22_c01.jpg scan_box=1324,1528,1383,1602 size=558x700
2026-12-03 12:52:42 UTC  CROP  P23 P23_c01.jpg scan_box=1425,1524,1598,1609 size=700x344
2026-12-03 12:52:42 UTC  CROP  P24 P24_c01.jpg scan_box=436,1673,514,1746 size=700x655
2026-12-03 12:52:42 UTC  CROP  P26 P26_c01.jpg scan_box=580,1743,651,1816 size=681x700
2026-12-03 12:52:43 UTC  CROP  P27 P27_c01.jpg scan_box=387,1856,560,1933 size=700x312
2026-12-03 12:52:43 UTC  CROP  P28 P28_c01.jpg scan_box=1477,1809,1599,1893 size=700x482
2026-12-03 12:52:43 UTC  CROP  P28 P28_c02.jpg scan_box=307,1941,453,2027 size=700x412
2026-12-03 12:52:43 UTC  CROP  P30 P30_c01.jpg scan_box=1377,2119,1488,2200 size=700x511
2026-12-03 12:52:43 UTC  CROP  P30 P30_c02.jpg scan_box=308,2218,607,2318 size=700x234
2026-12-03 12:53:55 UTC  CROP  P13 P13_c02.jpg scan_box=1111,1093,1278,1149 size=700x235
2026-12-03 12:54:24 UTC  READINGS  places=27 letters=53 seen_sha256=a4ee82ed21855d696b350ba7744f339965a933e2bf2837598acd660b38c0bece
2026-12-03 12:55:30 UTC  CROP  P05 P05_c02.jpg scan_box=804,839,914,931 size=700x585
2026-12-03 12:56:55 UTC  APPLY  places=27 changed=15 page_sha256=2d052310f734d678cef4ef042fe6ceb5fa16ee70ef33e4ab576c5e1a6405d7a1 answers_sha256=9c77999e98df5ef90b87891b9b2b827a64273363c3d145d3b08f9afa892c3c91 unknown_commands=0
2026-12-03 12:56:55 UTC  DONE  all conditions hold
```
