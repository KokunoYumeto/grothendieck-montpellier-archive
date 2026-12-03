# How the run worked: Q86_01_86_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q86_01_86_007

Page: cote 86, scan 7. Written by tools/done.py from out/progress.log, 2026-12-03 09:06:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 53 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 56 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

53 places listed.

| by choice | places |
|---|---|
| a letter | 50 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 12 |
| STROKE | 39 |

| confidence | places |
|---|---|
| high | 45 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 49 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:49:47 UTC  PLACES  places=53 pictures=5 his=0 placed_by_map=7
2026-12-03 08:51:15 UTC  CROP  P01 P01_c01.jpg scan_box=1313,18,1553,103 size=700x248
2026-12-03 08:51:15 UTC  CROP  P02 P02_c01.jpg scan_box=303,304,396,423 size=547x700
2026-12-03 08:51:16 UTC  CROP  P03 P03_c01.jpg scan_box=436,407,489,462 size=675x700
2026-12-03 08:51:16 UTC  CROP  P04 P04_c01.jpg scan_box=598,522,646,576 size=622x700
2026-12-03 08:51:16 UTC  CROP  P05 P05_c01.jpg scan_box=770,370,829,417 size=700x558
2026-12-03 08:51:16 UTC  CROP  P06 P06_c01.jpg scan_box=682,186,738,244 size=676x700
2026-12-03 08:51:16 UTC  CROP  P07 P07_c01.jpg scan_box=486,207,540,256 size=700x635
2026-12-03 08:51:16 UTC  CROP  P08 P08_c01.jpg scan_box=757,262,814,328 size=605x700
2026-12-03 08:51:17 UTC  CROP  P09 P09_c01.jpg scan_box=593,160,649,216 size=700x700
2026-12-03 08:51:17 UTC  CROP  P10 P10_c01.jpg scan_box=424,287,471,360 size=451x700
2026-12-03 08:51:17 UTC  CROP  P11 P11_c01.jpg scan_box=479,491,531,562 size=513x700
2026-12-03 08:51:17 UTC  CROP  P12 P12_c01.jpg scan_box=722,455,776,519 size=591x700
2026-12-03 08:51:17 UTC  CROP  P13 P13_c01.jpg scan_box=632,297,681,344 size=700x671
2026-12-03 08:51:17 UTC  CROP  P14 P14_c01.jpg scan_box=1181,260,1238,316 size=700x688 on=G02
2026-12-03 08:51:18 UTC  CROP  P15 P15_c01.jpg scan_box=1051,332,1102,389 size=626x700 on=G02
2026-12-03 08:51:18 UTC  CROP  P16 P16_c01.jpg scan_box=1087,522,1137,581 size=593x700 on=G02
2026-12-03 08:51:18 UTC  CROP  P17 P17_c01.jpg scan_box=1284,516,1337,582 size=562x700 on=G02
2026-12-03 08:51:18 UTC  CROP  P18 P18_c01.jpg scan_box=1303,342,1352,412 size=490x700 on=G02
2026-12-03 08:51:18 UTC  CROP  P19 P19_c01.jpg scan_box=1181,486,1229,535 size=686x700 on=G02
2026-12-03 08:51:18 UTC  CROP  P20 P20_c01.jpg scan_box=1254,426,1294,474 size=583x700 on=G02
2026-12-03 08:51:18 UTC  CROP  P21 P21_c01.jpg scan_box=1229,352,1274,398 size=685x700 on=G02
2026-12-03 08:51:19 UTC  CROP  P22 P22_c01.jpg scan_box=1138,344,1185,394 size=658x700 on=G02
2026-12-03 08:51:19 UTC  CROP  P23 P23_c01.jpg scan_box=1121,406,1162,454 size=598x700 on=G02
2026-12-03 08:51:19 UTC  CROP  P24 P24_c01.jpg scan_box=449,586,610,656 size=700x304
2026-12-03 08:51:19 UTC  CROP  P25 P25_c01.jpg scan_box=539,648,902,705 size=700x110
2026-12-03 08:51:19 UTC  CROP  P26 P26_c01.jpg scan_box=123,642,306,806 size=700x627
2026-12-03 08:51:19 UTC  CROP  P26 P26_c02.jpg scan_box=303,703,589,791 size=700x215
2026-12-03 08:51:50 UTC  CROP  P27 P27_c01.jpg scan_box=180,802,651,942 size=700x208
2026-12-03 08:51:51 UTC  CROP  P27 P27_c02.jpg scan_box=148,926,648,1131 size=700x287
2026-12-03 08:51:51 UTC  CROP  P27 P27_c03.jpg scan_box=187,1102,585,1307 size=700x361
2026-12-03 08:51:51 UTC  CROP  P28 P28_c01.jpg scan_box=767,915,893,1061 size=604x700 on=G04
2026-12-03 08:51:51 UTC  CROP  P29 P29_c01.jpg scan_box=984,643,1355,1035 size=662x700
2026-12-03 08:51:51 UTC  CROP  P30 P30_c01.jpg scan_box=1149,638,1225,698 size=700x553
2026-12-03 08:51:52 UTC  CROP  P31 P31_c01.jpg scan_box=978,775,1045,842 size=700x700
2026-12-03 08:51:52 UTC  CROP  P32 P32_c01.jpg scan_box=1029,969,1098,1037 size=700x690
2026-12-03 08:51:52 UTC  CROP  P33 P33_c01.jpg scan_box=1228,969,1290,1039 size=620x700
2026-12-03 08:51:52 UTC  CROP  P34 P34_c01.jpg scan_box=1285,780,1357,849 size=700x671
2026-12-03 08:51:52 UTC  CROP  P35 P35_c01.jpg scan_box=1134,903,1186,962 size=617x700
2026-12-03 08:51:52 UTC  CROP  P36 P36_c01.jpg scan_box=1212,848,1270,900 size=700x628
2026-12-03 08:51:53 UTC  CROP  P37 P37_c01.jpg scan_box=1204,776,1257,822 size=700x608
2026-12-03 08:51:53 UTC  CROP  P38 P38_c01.jpg scan_box=1091,772,1141,828 size=625x700
2026-12-03 08:51:53 UTC  CROP  P39 P39_c01.jpg scan_box=1060,848,1118,906 size=700x700
2026-12-03 08:51:53 UTC  CROP  P40 P40_c01.jpg scan_box=1181,552,1242,605 size=700x608
2026-12-03 08:51:53 UTC  CROP  P41 P41_c01.jpg scan_box=798,726,868,778 size=700x520
2026-12-03 08:51:54 UTC  CROP  P42 P42_c01.jpg scan_box=898,1125,967,1188 size=700x639
2026-12-03 08:51:54 UTC  CROP  P43 P43_c01.jpg scan_box=1389,1114,1460,1179 size=700x641
2026-12-03 08:51:54 UTC  CROP  P44 P44_c01.jpg scan_box=1476,727,1551,783 size=700x523
2026-12-03 08:51:54 UTC  CROP  P45 P45_c01.jpg scan_box=490,1445,742,1693 size=700x689 on=page.jpg
2026-12-03 08:51:54 UTC  CROP  P46 P46_c01.jpg scan_box=794,1325,1345,1933 size=634x700 on=page.jpg
2026-12-03 08:52:38 UTC  CROP  P47 P47_c01.jpg scan_box=1009,1345,1113,1438 size=700x626 on=page.jpg
2026-12-03 08:52:39 UTC  CROP  P48 P48_c01.jpg scan_box=1209,1709,1317,1793 size=700x544 on=page.jpg
2026-12-03 08:52:39 UTC  CROP  P50 P50_c01.jpg scan_box=997,1824,1101,1909 size=700x572 on=page.jpg
2026-12-03 08:52:39 UTC  CROP  P51 P51_c01.jpg scan_box=1241,1461,1329,1577 size=531x700 on=page.jpg
2026-12-03 08:52:39 UTC  CROP  P52 P52_c01.jpg scan_box=806,1457,898,1569 size=575x700 on=page.jpg
2026-12-03 08:52:39 UTC  CROP  P54 P54_c01.jpg scan_box=1017,1497,1101,1581 size=700x700 on=page.jpg
2026-12-03 08:52:39 UTC  CROP  P55 P55_c01.jpg scan_box=905,1653,986,1741 size=644x700 on=page.jpg
2026-12-03 08:54:26 UTC  READINGS  places=53 letters=106 seen_sha256=7bd14ececafb091a54cf3e79bf13eff27d3f2984af481d48d0fa89767fa40f7d
2026-12-03 08:56:11 UTC  CROP  X01 X01_c01.jpg scan_box=1221,1713,1313,1789 size=700x578 on=page.jpg
2026-12-03 08:56:11 UTC  CROP  X02 X02_c01.jpg scan_box=965,1565,1050,1641 size=700x626 on=page.jpg
2026-12-03 08:56:11 UTC  CROP  X03 X03_c01.jpg scan_box=1141,1665,1217,1741 size=700x700 on=page.jpg
2026-12-03 09:01:24 UTC  APPLY  places=53 changed=5 page_sha256=f48267c63458f697d6966b256f7a3f58fca31ced35acabf527d17e84d67a5c54 answers_sha256=cabd78115e9412ca49cf0975f3aa16fcf302d94778587a1da00880d180a93ecb unknown_commands=0
2026-12-03 09:01:24 UTC  DONE  all conditions hold
2026-12-03 09:06:42 UTC  DONE  all conditions hold
```
