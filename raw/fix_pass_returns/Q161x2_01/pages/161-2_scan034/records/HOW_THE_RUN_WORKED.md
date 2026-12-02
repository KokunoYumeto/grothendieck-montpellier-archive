# How the run worked: Q161x2_01_161-2_034

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x2_01_161-2_034

Page: cote 161-2, scan 34. Written by tools/done.py from out/progress.log, 2026-12-02 09:14:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 42 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 59 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

42 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 7 |
| open | 22 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 33 |

| confidence | places |
|---|---|
| high | 20 |
| low | 7 |
| medium | 15 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 25 |
| kept, on a close-up | 18 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:29:12 UTC  PLACES  places=42 pictures=9 his=0 placed_by_map=42
2026-12-02 08:30:25 UTC  CROP  P01 P01_c01.jpg scan_box=571,46,884,129 size=700x186
2026-12-02 08:30:25 UTC  CROP  P01 P01_c02.jpg scan_box=940,23,1357,169 size=700x245
2026-12-02 08:30:26 UTC  CROP  P02 P02_c01.jpg scan_box=1018,111,1141,165 size=700x307
2026-12-02 08:30:26 UTC  CROP  P05 P05_c01.jpg scan_box=1324,211,1481,275 size=700x285
2026-12-02 08:30:26 UTC  CROP  P06 P06_c01.jpg scan_box=710,271,951,336 size=700x189
2026-12-02 08:30:26 UTC  CROP  P06 P06_c02.jpg scan_box=1062,269,1238,336 size=700x266
2026-12-02 08:30:26 UTC  CROP  P07 P07_c01.jpg scan_box=172,311,724,424 size=700x143
2026-12-02 08:30:26 UTC  CROP  P07 P07_c02.jpg scan_box=230,386,720,612 size=700x323
2026-12-02 08:30:27 UTC  CROP  P08 P08_c01.jpg scan_box=849,479,914,535 size=700x603
2026-12-02 08:30:27 UTC  CROP  P09 P09_c01.jpg scan_box=930,475,1292,554 size=700x153
2026-12-02 08:30:27 UTC  CROP  P10 P10_c01.jpg scan_box=854,561,910,611 size=700x625
2026-12-02 08:30:27 UTC  CROP  P11 P11_c01.jpg scan_box=947,551,1062,606 size=700x335
2026-12-02 08:30:27 UTC  CROP  P12 P12_c01.jpg scan_box=1040,554,1310,612 size=700x150
2026-12-02 08:30:27 UTC  CROP  P13 P13_c01.jpg scan_box=836,622,904,679 size=700x587
2026-12-02 08:30:27 UTC  CROP  P14 P14_c01.jpg scan_box=943,601,1656,690 size=700x87
2026-12-02 08:30:28 UTC  CROP  P15 P15_c01.jpg scan_box=886,690,1133,756 size=700x187
2026-12-02 08:30:28 UTC  CROP  P16 P16_c01.jpg scan_box=809,771,869,830 size=700x688
2026-12-02 08:30:28 UTC  CROP  P17 P17_c01.jpg scan_box=876,766,1187,902 size=700x306
2026-12-02 08:30:28 UTC  CROP  P18 P18_c01.jpg scan_box=187,687,622,795 size=700x174 on=G03
2026-12-02 08:30:28 UTC  CROP  P19 P19_c01.jpg scan_box=175,931,413,1230 size=557x700
2026-12-02 08:30:28 UTC  CROP  P21 P21_c01.jpg scan_box=549,1175,697,1242 size=700x317
2026-12-02 08:30:29 UTC  CROP  P20 P20_c01.jpg scan_box=860,978,1210,1062 size=700x168
2026-12-02 08:30:29 UTC  CROP  P22 P22_c01.jpg scan_box=683,1063,921,1190 size=700x374
2026-12-02 08:30:29 UTC  CROP  P23 P23_c01.jpg scan_box=850,1125,1218,1399 size=700x521
2026-12-02 08:30:29 UTC  CROP  P24 P24_c01.jpg scan_box=631,1253,863,1455 size=700x609
2026-12-02 08:30:29 UTC  CROP  P25 P25_c01.jpg scan_box=1294,1371,1481,1632 size=502x700
2026-12-02 08:30:29 UTC  CROP  P26 P26_c01.jpg scan_box=49,1383,433,1651 size=700x489
2026-12-02 08:30:29 UTC  CROP  P27 P27_c01.jpg scan_box=843,1469,1259,1632 size=700x274
2026-12-02 08:30:30 UTC  CROP  P28 P28_c01.jpg scan_box=21,1674,390,1821 size=700x279
2026-12-02 08:30:30 UTC  CROP  P29 P29_c01.jpg scan_box=503,1641,736,1712 size=700x213
2026-12-02 08:30:30 UTC  CROP  P30 P30_c01.jpg scan_box=822,1678,925,1741 size=700x428
2026-12-02 08:30:30 UTC  CROP  P31 P31_c01.jpg scan_box=1033,1709,1206,1788 size=700x320
2026-12-02 08:30:30 UTC  CROP  P32 P32_c01.jpg scan_box=1558,1690,1637,1746 size=700x496
2026-12-02 08:30:30 UTC  CROP  P33 P33_c01.jpg scan_box=1120,1861,1190,1912 size=700x510
2026-12-02 08:30:30 UTC  CROP  P34 P34_c01.jpg scan_box=1299,1833,1517,1917 size=700x270
2026-12-02 08:30:31 UTC  CROP  P35 P35_c01.jpg scan_box=1104,1961,1182,2022 size=700x547
2026-12-02 08:30:31 UTC  CROP  P36 P36_c01.jpg scan_box=69,1931,645,2062 size=700x159
2026-12-02 08:30:31 UTC  CROP  P36 P36_c02.jpg scan_box=95,2047,836,2120 size=700x69
2026-12-02 08:30:31 UTC  CROP  P37 P37_c01.jpg scan_box=95,2134,830,2221 size=700x83
2026-12-02 08:30:31 UTC  CROP  P38 P38_c01.jpg scan_box=1030,2071,1461,2212 size=700x229
2026-12-02 08:30:31 UTC  CROP  P38 P38_c02.jpg scan_box=981,2296,1474,2520 size=700x318
2026-12-02 08:30:32 UTC  CROP  P39 P39_c01.jpg scan_box=242,2235,644,2379 size=700x251
2026-12-02 08:30:32 UTC  CROP  P40 P40_c01.jpg scan_box=92,2590,440,2801 size=700x424
2026-12-02 08:30:32 UTC  CROP  P41 P41_c01.jpg scan_box=549,2571,841,2788 size=700x520
2026-12-02 08:30:32 UTC  CROP  P42 P42_c01.jpg scan_box=594,2470,852,2614 size=700x391
2026-12-02 08:30:32 UTC  CROP  P43 P43_c01.jpg scan_box=569,2592,852,2780 size=700x465
2026-12-02 08:30:32 UTC  CROP  P44 P44_c01.jpg scan_box=571,2456,854,2614 size=700x391
2026-12-02 08:31:06 UTC  CROP  P01 P01_c03.jpg scan_box=940,19,1106,123 size=700x439
2026-12-02 08:31:06 UTC  CROP  P09 P09_c02.jpg scan_box=1200,476,1293,543 size=700x504
2026-12-02 08:31:06 UTC  CROP  P14 P14_c02.jpg scan_box=1139,600,1294,680 size=700x361
2026-12-02 08:31:06 UTC  CROP  P18 P18_c02.jpg scan_box=459,689,602,779 size=700x441 on=G03
2026-12-02 08:31:06 UTC  CROP  P20 P20_c02.jpg scan_box=860,983,990,1053 size=700x377
2026-12-02 08:31:07 UTC  CROP  P22 P22_c02.jpg scan_box=1237,1093,1537,1170 size=700x180
2026-12-02 08:31:07 UTC  CROP  P23 P23_c02.jpg scan_box=1155,1178,1521,1283 size=700x201
2026-12-02 08:31:07 UTC  CROP  P26 P26_c02.jpg scan_box=49,1491,411,1627 size=700x263
2026-12-02 08:31:07 UTC  CROP  P36 P36_c03.jpg scan_box=84,1972,341,2073 size=700x275
2026-12-02 08:31:07 UTC  CROP  P40 P40_c02.jpg scan_box=279,2599,427,2664 size=700x307
2026-12-02 08:31:08 UTC  CROP  P41 P41_c02.jpg scan_box=553,2621,653,2717 size=700x672
2026-12-02 08:31:08 UTC  CROP  P42 P42_c02.jpg scan_box=671,2519,756,2584 size=700x535
2026-12-02 08:32:39 UTC  READINGS  places=42 letters=82 seen_sha256=65c9b4ef92cd112dd5ddf2efd2564b7ba32b6759d15ec9660a6bbc2c0247850d
2026-12-02 08:33:06 UTC  CROP  P43 P43_c02.jpg scan_box=1195,694,1473,896 size=700x509 on=G03
2026-12-02 08:33:06 UTC  CROP  P44 P44_c02.jpg scan_box=1219,1084,1549,1275 size=700x405 on=G04
2026-12-02 08:33:06 UTC  CROP  X01 X01_c01.jpg scan_box=279,2414,549,2576 size=700x420 on=G08
2026-12-02 08:33:07 UTC  CROP  P26 P26_c03.jpg scan_box=233,1559,429,1640 size=700x289 on=G04
2026-12-02 08:36:39 UTC  APPLY  places=42 changed=25 page_sha256=a46d96e44a9977248074e243bf0b3dfe0c6746e89fde89997d52eee0681f7b19 answers_sha256=eb07aa6dbedf6d12b461069a6bdc27a263b4005be350714a5b092fd058ba1919 unknown_commands=0
2026-12-02 08:36:39 UTC  DONE  all conditions hold
2026-12-02 09:14:07 UTC  DONE  all conditions hold
```
