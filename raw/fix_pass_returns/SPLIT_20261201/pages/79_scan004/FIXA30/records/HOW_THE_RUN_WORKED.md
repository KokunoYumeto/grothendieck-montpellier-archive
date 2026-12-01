# How the run worked: FIXA30_79_004

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA30_79_004

Page: cote 79, scan 4. Written by tools/done.py from out/progress.log, 2026-12-01 15:39:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 35 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 11:08:37 UTC  PLACES  places=22 pictures=4 his=0 placed_by_map=21
2026-12-01 11:10:02 UTC  CROP  P01 P01_c01.jpg scan_box=242,188,528,271 size=700x203
2026-12-01 11:10:02 UTC  CROP  P02 P02_c01.jpg scan_box=722,172,1091,264 size=700x175
2026-12-01 11:10:02 UTC  CROP  P03 P03_c01.jpg scan_box=350,251,780,357 size=700x173
2026-12-01 11:10:02 UTC  CROP  P04 P04_c01.jpg scan_box=256,379,364,435 size=700x363
2026-12-01 11:10:02 UTC  CROP  P06 P06_c01.jpg scan_box=649,514,807,620 size=700x470
2026-12-01 11:10:02 UTC  CROP  P06 P06_c02.jpg scan_box=1132,506,1326,608 size=700x368
2026-12-01 11:10:02 UTC  CROP  P06 P06_c03.jpg scan_box=1447,501,1678,617 size=700x352
2026-12-01 11:10:02 UTC  CROP  P07 P07_c01.jpg scan_box=936,723,1030,802 size=700x588
2026-12-01 11:10:02 UTC  CROP  P08 P08_c01.jpg scan_box=1494,810,1667,903 size=700x376
2026-12-01 11:10:02 UTC  CROP  P09 P09_c01.jpg scan_box=294,1022,505,1142 size=700x398
2026-12-01 11:10:02 UTC  CROP  P10 P10_c01.jpg scan_box=608,1036,895,1141 size=700x256
2026-12-01 11:10:02 UTC  CROP  P11 P11_c01.jpg scan_box=1029,1009,1132,1087 size=700x530
2026-12-01 11:10:02 UTC  CROP  P12 P12_c01.jpg scan_box=1462,992,1596,1097 size=700x549
2026-12-01 11:10:02 UTC  CROP  P13 P13_c01.jpg scan_box=689,1109,858,1197 size=700x364
2026-12-01 11:10:02 UTC  CROP  P14 P14_c01.jpg scan_box=1303,1090,1396,1188 size=664x700
2026-12-01 11:10:02 UTC  CROP  P15 P15_c01.jpg scan_box=307,1210,446,1307 size=700x488
2026-12-01 11:10:02 UTC  CROP  P16 P16_c01.jpg scan_box=486,1382,790,1515 size=700x306
2026-12-01 11:10:02 UTC  CROP  P16 P16_c02.jpg scan_box=787,1391,1068,1513 size=700x304
2026-12-01 11:10:02 UTC  CROP  P16 P16_c03.jpg scan_box=1185,1368,1472,1517 size=700x363
2026-12-01 11:10:02 UTC  CROP  P16 P16_c04.jpg scan_box=1466,1364,1672,1572 size=693x700
2026-12-01 11:10:02 UTC  CROP  P17 P17_c01.jpg scan_box=299,1589,438,1682 size=700x468
2026-12-01 11:10:03 UTC  CROP  P18 P18_c01.jpg scan_box=602,1698,760,1769 size=700x315
2026-12-01 11:10:03 UTC  CROP  P19 P19_c01.jpg scan_box=708,2005,875,2073 size=700x285
2026-12-01 11:10:03 UTC  CROP  P19 P19_c02.jpg scan_box=1084,1934,1258,2053 size=700x479
2026-12-01 11:10:03 UTC  CROP  P19 P19_c03.jpg scan_box=1191,1966,1545,2087 size=700x239
2026-12-01 11:10:03 UTC  CROP  P20 P20_c01.jpg scan_box=618,2151,747,2272 size=700x657
2026-12-01 11:10:03 UTC  CROP  P21 P21_c01.jpg scan_box=742,2236,863,2329 size=700x538
2026-12-01 11:10:03 UTC  CROP  P22 P22_c01.jpg scan_box=15,35,459,515 size=648x700 on=page.jpg
2026-12-01 11:10:03 UTC  CROP  P22 P22_c02.jpg scan_box=3,403,291,806 size=500x700 on=page.jpg
2026-12-01 15:05:43 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=14
2026-12-01 15:06:52 UTC  CROP  P22 P22_c03.jpg scan_box=207,11,510,236 size=700x520 on=page.jpg
2026-12-01 15:06:52 UTC  CROP  P22 P22_c04.jpg scan_box=115,367,463,623 size=700x515 on=page.jpg
2026-12-01 15:06:52 UTC  CROP  P05 P05_c01.jpg scan_box=272,454,415,530 size=700x372
2026-12-01 15:06:52 UTC  CROP  P03 P03_c02.jpg scan_box=350,251,427,310 size=700x536
2026-12-01 15:06:52 UTC  CROP  P14 P14_c02.jpg scan_box=1302,1089,1399,1181 size=700x664
2026-12-01 15:06:52 UTC  CROP  P16 P16_c05.jpg scan_box=1635,1486,1681,1555 size=467x700
2026-12-01 15:07:17 UTC  READINGS  places=15 letters=22 seen_sha256=ddccada722fe7f000c3ddd743a43320ec4b9a9ddfee754c47f189d50539735b4
2026-12-01 15:07:46 UTC  CROP  P16 P16_c06.jpg scan_box=1182,1417,1367,1512 size=700x359
2026-12-01 15:07:46 UTC  CROP  P22 P22_c05.jpg scan_box=3,171,431,611 size=681x700 on=page.jpg
2026-12-01 15:09:03 UTC  APPLY  places=15 changed=3 page_sha256=d14baf29b94cdc8d026cd374ff8178f4ab6dd7f5b7f7315c0bcb5c6efdc70705 answers_sha256=22926f99ad4e03425bf9e7ab7252bbffa89203509a0cddb56438c7ab503578ec unknown_commands=0
2026-12-01 15:09:06 UTC  DONE  all conditions hold
2026-12-01 15:39:45 UTC  DONE  all conditions hold
```
