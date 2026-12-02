# How the run worked: Q55_02_55_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q55_02_55_007

Page: cote 55, scan 7. Written by tools/done.py from out/progress.log, 2026-12-02 09:08:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 30 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

30 places listed.

| by choice | places |
|---|---|
| a letter | 27 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 12 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 27 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 28 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:23:34 UTC  PLACES  places=30 pictures=5 his=0 placed_by_map=42
2026-12-02 08:24:57 UTC  CROP  P01 P01_c01.jpg scan_box=287,255,725,319 size=700x102
2026-12-02 08:24:57 UTC  CROP  P06 P06_c01.jpg scan_box=1139,308,1247,413 size=700x681
2026-12-02 08:24:57 UTC  CROP  P14 P14_c01.jpg scan_box=873,453,1273,517 size=700x112
2026-12-02 08:24:57 UTC  CROP  P14 P14_c02.jpg scan_box=1269,450,1705,518 size=700x109
2026-12-02 08:24:58 UTC  CROP  P15 P15_c01.jpg scan_box=1118,526,1243,585 size=700x330
2026-12-02 08:24:58 UTC  CROP  P16 P16_c01.jpg scan_box=454,592,901,677 size=700x133
2026-12-02 08:24:58 UTC  CROP  P17 P17_c01.jpg scan_box=959,591,1092,647 size=700x295
2026-12-02 08:24:58 UTC  CROP  P18 P18_c01.jpg scan_box=1475,598,1672,655 size=700x203
2026-12-02 08:24:58 UTC  CROP  P19 P19_c01.jpg scan_box=882,632,1290,686 size=700x93
2026-12-02 08:24:58 UTC  CROP  P20 P20_c01.jpg scan_box=1269,731,1340,790 size=700x582
2026-12-02 08:24:59 UTC  CROP  P21 P21_c01.jpg scan_box=288,801,643,872 size=700x140
2026-12-02 08:24:59 UTC  CROP  P22 P22_c01.jpg scan_box=286,864,359,927 size=700x604
2026-12-02 08:24:59 UTC  CROP  P23 P23_c01.jpg scan_box=1075,865,1454,936 size=700x131
2026-12-02 08:24:59 UTC  CROP  P24 P24_c01.jpg scan_box=1592,872,1672,923 size=700x446
2026-12-02 08:24:59 UTC  CROP  P25 P25_c01.jpg scan_box=286,1003,757,1055 size=700x77
2026-12-02 08:25:00 UTC  CROP  P30 P30_c01.jpg scan_box=1288,1129,1404,1189 size=700x362
2026-12-02 08:25:00 UTC  CROP  P31 P31_c01.jpg scan_box=716,1200,926,1252 size=700x173
2026-12-02 08:25:00 UTC  CROP  P32 P32_c01.jpg scan_box=287,1340,352,1397 size=700x614
2026-12-02 08:25:00 UTC  CROP  P33 P33_c01.jpg scan_box=572,1310,719,1389 size=700x376
2026-12-02 08:25:00 UTC  CROP  P34 P34_c01.jpg scan_box=734,1343,802,1386 size=700x443
2026-12-02 08:25:00 UTC  CROP  P35 P35_c01.jpg scan_box=806,1342,917,1394 size=700x328
2026-12-02 08:25:01 UTC  CROP  P36 P36_c01.jpg scan_box=1143,1342,1254,1387 size=700x284
2026-12-02 08:25:01 UTC  CROP  P37 P37_c01.jpg scan_box=1435,1475,1641,1518 size=700x146
2026-12-02 08:25:01 UTC  CROP  P38 P38_c01.jpg scan_box=1514,1540,1609,1592 size=700x383
2026-12-02 08:25:01 UTC  CROP  P39 P39_c01.jpg scan_box=410,1605,881,1670 size=700x97
2026-12-02 08:25:01 UTC  CROP  P40 P40_c01.jpg scan_box=928,1945,1027,2001 size=700x396
2026-12-02 08:25:01 UTC  CROP  P41 P41_c01.jpg scan_box=492,2008,600,2061 size=700x344
2026-12-02 08:25:02 UTC  CROP  P42 P42_c01.jpg scan_box=627,2077,774,2153 size=700x362
2026-12-02 08:25:02 UTC  CROP  P44 P44_c01.jpg scan_box=31,1023,306,1404 size=505x700
2026-12-02 08:25:02 UTC  CROP  P45 P45_c01.jpg scan_box=23,1843,404,2150 size=700x564
2026-12-02 08:25:02 UTC  CROP  P46 P46_c01.jpg scan_box=90,1996,306,2189 size=700x625
2026-12-02 08:26:32 UTC  READINGS  places=30 letters=58 seen_sha256=7d4cb13f52a94ba4a83c1010ef015cfb27ab583b5e836589556db7884b6c9429
2026-12-02 08:27:38 UTC  CROP  P45 P45_c02.jpg scan_box=51,1031,311,1348 size=574x700 on=G03
2026-12-02 08:27:39 UTC  CROP  P46 P46_c02.jpg scan_box=35,1827,444,2106 size=700x478 on=G05
2026-12-02 08:27:39 UTC  CROP  X01 X01_c01.jpg scan_box=454,1878,843,1939 size=700x110 on=G05
2026-12-02 08:28:31 UTC  CROP  X01 X01_c02.jpg scan_box=769,1888,841,1931 size=700x418 on=G05
2026-12-02 08:30:59 UTC  APPLY  places=30 changed=2 page_sha256=ecaa72ebfc5908724d51b2b408f122976c40b7901560da71b220f42be0296bd7 answers_sha256=fe885558c1a733c78ed14f931bda75f9087eb22de44f534b1b3771186bd604b2 unknown_commands=0
2026-12-02 08:30:59 UTC  DONE  all conditions hold
2026-12-02 09:01:50 UTC  DONE  all conditions hold
2026-12-02 09:08:34 UTC  DONE  all conditions hold
```
