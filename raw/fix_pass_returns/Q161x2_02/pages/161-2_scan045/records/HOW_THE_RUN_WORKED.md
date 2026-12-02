# How the run worked: Q161x2_02_161-2_045

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x2_02_161-2_045

Page: cote 161-2, scan 45. Written by tools/done.py from out/progress.log, 2026-12-02 10:29:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 32 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 36 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

32 places listed.

| by choice | places |
|---|---|
| a letter | 20 |
| mine | 6 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| PLAIN | 1 |
| SENSE | 5 |
| SKELETON | 5 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 18 |
| low | 3 |
| medium | 11 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 23 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:48:55 UTC  PLACES  places=32 pictures=6 his=0 placed_by_map=40
2026-12-02 08:50:10 UTC  CROP  P01 P01_c01.jpg scan_box=191,51,279,100 size=700x390
2026-12-02 08:50:10 UTC  CROP  P03 P03_c01.jpg scan_box=149,104,223,148 size=700x416
2026-12-02 08:50:10 UTC  CROP  P05 P05_c01.jpg scan_box=28,191,365,312 size=700x251
2026-12-02 08:50:10 UTC  CROP  P05 P05_c02.jpg scan_box=560,188,1125,332 size=700x178
2026-12-02 08:50:11 UTC  CROP  P07 P07_c01.jpg scan_box=612,369,812,430 size=700x214
2026-12-02 08:50:11 UTC  CROP  P09 P09_c01.jpg scan_box=981,352,1208,393 size=700x126
2026-12-02 08:50:11 UTC  CROP  P10 P10_c01.jpg scan_box=722,496,1208,581 size=700x122
2026-12-02 08:50:11 UTC  CROP  P12 P12_c01.jpg scan_box=1038,595,1188,636 size=700x191
2026-12-02 08:50:11 UTC  CROP  P13 P13_c01.jpg scan_box=841,649,1070,701 size=700x159
2026-12-02 08:50:11 UTC  CROP  P15 P15_c01.jpg scan_box=846,732,937,779 size=700x362
2026-12-02 08:50:11 UTC  CROP  P16 P16_c01.jpg scan_box=548,773,708,817 size=700x192
2026-12-02 08:50:12 UTC  CROP  P18 P18_c01.jpg scan_box=276,827,670,906 size=700x140
2026-12-02 08:50:12 UTC  CROP  P18 P18_c02.jpg scan_box=597,894,957,1016 size=700x237
2026-12-02 08:50:12 UTC  CROP  P19 P19_c01.jpg scan_box=335,1062,442,1137 size=700x491
2026-12-02 08:50:12 UTC  CROP  P20 P20_c01.jpg scan_box=591,1074,683,1116 size=700x320
2026-12-02 08:50:12 UTC  CROP  P21 P21_c01.jpg scan_box=927,1131,1044,1181 size=700x299
2026-12-02 08:50:12 UTC  CROP  P22 P22_c01.jpg scan_box=1026,1177,1228,1238 size=700x211
2026-12-02 08:50:12 UTC  CROP  P24 P24_c01.jpg scan_box=1145,1242,1239,1293 size=700x380
2026-12-02 08:50:13 UTC  CROP  P26 P26_c01.jpg scan_box=198,1394,295,1438 size=700x318
2026-12-02 08:50:13 UTC  CROP  P27 P27_c01.jpg scan_box=1077,1389,1228,1455 size=700x306
2026-12-02 08:50:13 UTC  CROP  P28 P28_c01.jpg scan_box=300,1436,518,1494 size=700x186
2026-12-02 08:50:13 UTC  CROP  P29 P29_c01.jpg scan_box=619,1435,974,1503 size=700x134
2026-12-02 08:50:13 UTC  CROP  P30 P30_c01.jpg scan_box=192,1495,415,1552 size=700x179
2026-12-02 08:50:13 UTC  CROP  P31 P31_c01.jpg scan_box=429,1494,585,1549 size=700x247
2026-12-02 08:50:14 UTC  CROP  P32 P32_c01.jpg scan_box=992,1483,1133,1546 size=700x313
2026-12-02 08:50:14 UTC  CROP  P33 P33_c01.jpg scan_box=1141,1458,1294,1520 size=700x284
2026-12-02 08:50:14 UTC  CROP  P34 P34_c01.jpg scan_box=772,1561,941,1616 size=700x228
2026-12-02 08:50:14 UTC  CROP  P35 P35_c01.jpg scan_box=1037,1547,1223,1612 size=700x245
2026-12-02 08:50:14 UTC  CROP  P36 P36_c01.jpg scan_box=390,1609,756,1684 size=700x143
2026-12-02 08:50:15 UTC  CROP  P37 P37_c01.jpg scan_box=1052,1616,1251,1679 size=700x222
2026-12-02 08:50:15 UTC  CROP  P38 P38_c01.jpg scan_box=966,1673,1045,1719 size=700x408
2026-12-02 08:50:15 UTC  CROP  P41 P41_c01.jpg scan_box=101,1528,222,1594 size=700x382 on=G06
2026-12-02 08:50:15 UTC  CROP  P42 P42_c01.jpg scan_box=20,1612,258,1746 size=700x394 on=G06
2026-12-02 08:50:48 UTC  CROP  P38 P38_c02.jpg scan_box=786,1667,909,1720 size=700x302
2026-12-02 08:50:48 UTC  CROP  P36 P36_c02.jpg scan_box=392,1612,502,1671 size=700x375
2026-12-02 08:50:48 UTC  CROP  P05 P05_c03.jpg scan_box=153,136,838,197 size=700x62
2026-12-02 08:51:45 UTC  READINGS  places=32 letters=64 seen_sha256=68ec8d68654e98cbfa107ccb7bff96c6d0b62bea60bd2465f13e7caaa4b9f884
2026-12-02 09:04:45 UTC  APPLY  places=32 changed=8 page_sha256=4c5ce99d187ae85e29af17257ba4ad48e97466bf4dc03b58b1fce458437bd1ed answers_sha256=f076f03bb77f1f5ebf59d6aa0511affdbbcc06de2718892d718594367dd3aab7 unknown_commands=0
2026-12-02 09:04:46 UTC  DONE  all conditions hold
2026-12-02 10:29:07 UTC  DONE  all conditions hold
```
