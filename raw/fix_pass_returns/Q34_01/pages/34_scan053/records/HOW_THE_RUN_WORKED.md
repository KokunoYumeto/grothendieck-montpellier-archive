# How the run worked: Q34_01_34_053

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q34_01_34_053

Page: cote 34, scan 53. Written by tools/done.py from out/progress.log, 2026-12-02 09:01:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 28 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

28 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 9 |
| open | 11 |

| decided by | places |
|---|---|
| INK | 12 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 16 |
| low | 5 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 12 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:32:10 UTC  PLACES  places=28 pictures=7 his=0 placed_by_map=41
2026-12-02 08:33:10 UTC  CROP  P01 P01_c01.jpg scan_box=971,11,1175,65 size=700x185
2026-12-02 08:33:11 UTC  CROP  P02 P02_c01.jpg scan_box=1501,78,1654,133 size=700x252
2026-12-02 08:33:11 UTC  CROP  P03 P03_c01.jpg scan_box=550,125,1043,186 size=700x87
2026-12-02 08:33:11 UTC  CROP  P04 P04_c01.jpg scan_box=1583,178,1664,232 size=700x467
2026-12-02 08:33:11 UTC  CROP  P05 P05_c01.jpg scan_box=704,225,998,282 size=700x136
2026-12-02 08:33:11 UTC  CROP  P06 P06_c01.jpg scan_box=282,285,407,348 size=700x353
2026-12-02 08:33:12 UTC  CROP  P07 P07_c01.jpg scan_box=664,257,1150,329 size=700x104
2026-12-02 08:33:12 UTC  CROP  P09 P09_c01.jpg scan_box=1053,318,1582,403 size=700x112
2026-12-02 08:33:12 UTC  CROP  P09 P09_c02.jpg scan_box=637,402,1132,464 size=700x88
2026-12-02 08:33:12 UTC  CROP  P10 P10_c01.jpg scan_box=560,479,963,535 size=700x97
2026-12-02 08:33:12 UTC  CROP  P11 P11_c01.jpg scan_box=1454,402,1632,506 size=700x409
2026-12-02 08:33:12 UTC  CROP  P12 P12_c01.jpg scan_box=956,512,1060,559 size=700x316
2026-12-02 08:33:13 UTC  CROP  P13 P13_c01.jpg scan_box=224,639,283,719 size=516x700
2026-12-02 08:33:13 UTC  CROP  P16 P16_c01.jpg scan_box=335,760,503,852 size=700x383
2026-12-02 08:33:13 UTC  CROP  P16 P16_c02.jpg scan_box=876,743,1080,828 size=700x292
2026-12-02 08:33:13 UTC  CROP  P17 P17_c01.jpg scan_box=401,848,521,928 size=700x467
2026-12-02 08:33:13 UTC  CROP  P21 P21_c01.jpg scan_box=1171,966,1617,1040 size=700x116
2026-12-02 08:33:13 UTC  CROP  P22 P22_c01.jpg scan_box=960,1009,1637,1101 size=700x95
2026-12-02 08:33:14 UTC  CROP  P23 P23_c01.jpg scan_box=258,1198,363,1251 size=700x353
2026-12-02 08:33:14 UTC  CROP  P25 P25_c01.jpg scan_box=411,1212,600,1276 size=700x237
2026-12-02 08:33:14 UTC  CROP  P29 P29_c01.jpg scan_box=977,1273,1354,1366 size=700x173
2026-12-02 08:33:14 UTC  CROP  P30 P30_c01.jpg scan_box=509,1425,1066,1508 size=700x104
2026-12-02 08:33:14 UTC  CROP  P31 P31_c01.jpg scan_box=439,1528,590,1606 size=700x362
2026-12-02 08:33:14 UTC  CROP  P34 P34_c01.jpg scan_box=240,1650,722,1740 size=700x131
2026-12-02 08:33:14 UTC  CROP  P35 P35_c01.jpg scan_box=817,1731,956,1812 size=700x408
2026-12-02 08:33:15 UTC  CROP  P36 P36_c01.jpg scan_box=409,1814,800,1926 size=700x201
2026-12-02 08:33:15 UTC  CROP  P38 P38_c01.jpg scan_box=1059,1867,1286,1970 size=700x318
2026-12-02 08:33:15 UTC  CROP  P39 P39_c01.jpg scan_box=1271,1887,1509,1949 size=700x182
2026-12-02 08:33:15 UTC  CROP  P40 P40_c01.jpg scan_box=300,2039,426,2105 size=700x367
2026-12-02 08:34:32 UTC  READINGS  places=28 letters=55 seen_sha256=f61d9c7b429a5b004b798e447ed3953810dbbf127fbd88ed3ca8517c44168605
2026-12-02 08:35:56 UTC  CROP  X01 X01_c01.jpg scan_box=1492,455,1575,516 size=700x514 on=G03
2026-12-02 08:35:56 UTC  CROP  X02 X02_c01.jpg scan_box=385,44,651,123 size=700x208 on=G01
2026-12-02 08:37:24 UTC  APPLY  places=28 changed=17 page_sha256=8993c35c9f82a7982755cf22e4a654bf4341ed038a817fd3b05f0eb01facad9f answers_sha256=e3e194f54f8ed95459225d3cec3437700cb0c8c8d177a8250f9452e807674b0e unknown_commands=0
2026-12-02 08:37:24 UTC  DONE  all conditions hold
2026-12-02 09:01:02 UTC  DONE  all conditions hold
```
