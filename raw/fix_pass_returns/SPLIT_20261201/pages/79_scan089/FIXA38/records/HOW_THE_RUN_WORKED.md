# How the run worked: FIXA38_79_089

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA38_79_089

Page: cote 79, scan 89. Written by tools/done.py from out/progress.log, 2026-12-01 15:42:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 8 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 11 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:21:34 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=14
2026-12-01 15:22:03 UTC  CROP  P01 P01_c01.jpg scan_box=273,123,527,219 size=700x265
2026-12-01 15:22:05 UTC  CROP  P02 P02_c01.jpg scan_box=481,162,651,239 size=700x317
2026-12-01 15:22:06 UTC  CROP  P04 P04_c01.jpg scan_box=1084,146,1197,234 size=700x545
2026-12-01 15:22:09 UTC  CROP  P06 P06_c01.jpg scan_box=866,320,994,426 size=700x580
2026-12-01 15:22:11 UTC  CROP  P08 P08_c01.jpg scan_box=572,516,1026,617 size=700x156
2026-12-01 15:22:11 UTC  CROP  P08 P08_c02.jpg scan_box=592,701,1210,791 size=700x102
2026-12-01 15:22:12 UTC  CROP  P08 P08_c03.jpg scan_box=1317,673,1657,790 size=700x241
2026-12-01 15:22:13 UTC  CROP  P09 P09_c01.jpg scan_box=1320,861,1418,963 size=673x700
2026-12-01 15:22:13 UTC  CROP  P10 P10_c01.jpg scan_box=1166,942,1451,1036 size=700x231
2026-12-01 15:22:14 UTC  CROP  P13 P13_c01.jpg scan_box=1138,1038,1241,1142 size=693x700
2026-12-01 15:22:15 UTC  CROP  P16 P16_c01.jpg scan_box=944,1155,1173,1258 size=700x315
2026-12-01 15:22:16 UTC  CROP  P17 P17_c01.jpg scan_box=766,1443,998,1568 size=700x377
2026-12-01 15:22:17 UTC  CROP  P17 P17_c02.jpg scan_box=774,1544,1117,1742 size=700x404
2026-12-01 15:22:18 UTC  CROP  P17 P17_c03.jpg scan_box=1130,1412,1557,1529 size=700x192
2026-12-01 15:22:19 UTC  CROP  P18 P18_c01.jpg scan_box=685,1774,899,1916 size=700x464
2026-12-01 15:22:21 UTC  CROP  P18 P18_c02.jpg scan_box=996,1771,1239,1908 size=700x395
2026-12-01 15:22:22 UTC  CROP  P18 P18_c03.jpg scan_box=1298,1758,1516,1895 size=700x440
2026-12-01 15:22:23 UTC  CROP  P18 P18_c04.jpg scan_box=716,1921,995,2084 size=700x409
2026-12-01 15:22:25 UTC  CROP  P18 P18_c05.jpg scan_box=1049,1919,1275,2053 size=700x415
2026-12-01 15:22:26 UTC  CROP  P18 P18_c06.jpg scan_box=1342,1871,1641,2033 size=700x379
2026-12-01 15:22:26 UTC  CROP  P19 P19_c01.jpg scan_box=515,2091,934,2206 size=700x192
2026-12-01 15:22:27 UTC  CROP  P20 P20_c01.jpg scan_box=1398,2056,1647,2180 size=700x349
2026-12-01 15:22:28 UTC  CROP  P20 P20_c02.jpg scan_box=594,2176,827,2275 size=700x297
2026-12-01 15:22:28 UTC  CROP  P21 P21_c01.jpg scan_box=0,2124,678,2360 size=700x244
2026-12-01 15:23:01 UTC  READINGS  places=15 letters=23 seen_sha256=09a1b5446930aa6bc5068e416a2a6603478490203b5b25ea3d931e4bff324885
2026-12-01 15:23:30 UTC  CROP  P06 P06_c02.jpg scan_box=863,306,1318,422 size=700x178
2026-12-01 15:23:31 UTC  CROP  P14 P14_c01.jpg scan_box=1289,1040,1460,1147 size=700x438
2026-12-01 15:23:32 UTC  CROP  P17 P17_c04.jpg scan_box=296,1456,413,1554 size=700x586
2026-12-01 15:23:33 UTC  CROP  P08 P08_c04.jpg scan_box=1445,670,1662,778 size=700x348
2026-12-01 15:23:34 UTC  CROP  P18 P18_c07.jpg scan_box=1323,1777,1438,1878 size=700x615
2026-12-01 15:23:35 UTC  CROP  P19 P19_c02.jpg scan_box=720,2096,814,2176 size=700x596
2026-12-01 15:23:36 UTC  CROP  P20 P20_c03.jpg scan_box=295,2201,425,2286 size=700x458
2026-12-01 15:23:37 UTC  CROP  P21 P21_c02.jpg scan_box=1344,1832,1672,2120 size=700x615 on=page.jpg
2026-12-01 15:24:46 UTC  APPLY  places=15 changed=5 page_sha256=82116e38226caee099b3ac7c7e9af8bf04c12c7f6a63f6a307fdd982f13d5e11 answers_sha256=90385cd010147e5a5a83cd8cb03c2961aa63b1546f23473a66610571d5db483b unknown_commands=0
2026-12-01 15:24:48 UTC  DONE  all conditions hold
2026-12-01 15:42:13 UTC  DONE  all conditions hold
```
