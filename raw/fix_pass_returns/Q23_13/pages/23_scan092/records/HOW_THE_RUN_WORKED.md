# How the run worked: Q23_13_23_092

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q23_13_23_092

Page: cote 23, scan 92. Written by tools/done.py from out/progress.log, 2026-12-02 09:40:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 43 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 41 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

43 places listed.

| by choice | places |
|---|---|
| a letter | 26 |
| mine | 8 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 7 |
| SENSE | 5 |
| SKELETON | 6 |
| STROKE | 25 |

| confidence | places |
|---|---|
| high | 33 |
| low | 3 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 28 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:01:44 UTC  PLACES  places=43 pictures=5 his=0 placed_by_map=40
2026-12-02 09:03:08 UTC  CROP  P01 P01_c01.jpg scan_box=248,83,586,183 size=700x207
2026-12-02 09:03:08 UTC  CROP  P04 P04_c01.jpg scan_box=793,245,1351,324 size=700x99
2026-12-02 09:03:08 UTC  CROP  P05 P05_c01.jpg scan_box=760,309,1431,429 size=700x125 on=G02
2026-12-02 09:03:08 UTC  CROP  P07 P07_c01.jpg scan_box=1096,541,1292,609 size=700x243 on=G02
2026-12-02 09:03:09 UTC  CROP  P08 P08_c01.jpg scan_box=1095,589,1381,643 size=700x132
2026-12-02 09:03:09 UTC  CROP  P09 P09_c01.jpg scan_box=1366,586,1631,741 size=700x409
2026-12-02 09:03:09 UTC  CROP  P10 P10_c01.jpg scan_box=331,622,435,702 size=700x538
2026-12-02 09:03:09 UTC  CROP  P11 P11_c01.jpg scan_box=754,583,970,673 size=700x292
2026-12-02 09:03:09 UTC  CROP  P12 P12_c01.jpg scan_box=858,657,1364,720 size=700x87
2026-12-02 09:03:10 UTC  CROP  P13 P13_c01.jpg scan_box=571,701,683,750 size=700x306
2026-12-02 09:03:10 UTC  CROP  P14 P14_c01.jpg scan_box=682,703,1130,766 size=700x98
2026-12-02 09:03:10 UTC  CROP  P15 P15_c01.jpg scan_box=21,471,141,569 size=700x572
2026-12-02 09:03:10 UTC  CROP  P16 P16_c01.jpg scan_box=152,514,209,565 size=700x626
2026-12-02 09:03:10 UTC  CROP  P17 P17_c01.jpg scan_box=133,570,207,641 size=700x672
2026-12-02 09:03:11 UTC  CROP  P18 P18_c01.jpg scan_box=25,715,104,780 size=700x576
2026-12-02 09:03:11 UTC  CROP  P19 P19_c01.jpg scan_box=109,684,176,750 size=700x690
2026-12-02 09:03:11 UTC  CROP  P20 P20_c01.jpg scan_box=146,748,206,802 size=700x630
2026-12-02 09:03:11 UTC  CROP  P21 P21_c01.jpg scan_box=220,725,270,784 size=593x700
2026-12-02 09:03:11 UTC  CROP  P22 P22_c01.jpg scan_box=323,609,436,697 size=700x545
2026-12-02 09:03:12 UTC  CROP  P23 P23_c01.jpg scan_box=535,816,705,875 size=700x243
2026-12-02 09:03:12 UTC  CROP  P24 P24_c01.jpg scan_box=892,769,1219,886 size=700x250
2026-12-02 09:03:12 UTC  CROP  P25 P25_c01.jpg scan_box=309,899,1516,982 size=700x48
2026-12-02 09:03:12 UTC  CROP  P26 P26_c01.jpg scan_box=287,1015,578,1149 size=700x322
2026-12-02 09:03:12 UTC  CROP  P27 P27_c01.jpg scan_box=344,1186,694,1270 size=700x168
2026-12-02 09:03:12 UTC  CROP  P28 P28_c01.jpg scan_box=338,1370,722,1475 size=700x191
2026-12-02 09:03:13 UTC  CROP  P29 P29_c01.jpg scan_box=799,1402,870,1446 size=700x434
2026-12-02 09:03:13 UTC  CROP  P32 P32_c01.jpg scan_box=1219,1470,1404,1541 size=700x269
2026-12-02 09:03:13 UTC  CROP  P33 P33_c01.jpg scan_box=1428,1490,1546,1542 size=700x308
2026-12-02 09:03:13 UTC  CROP  P34 P34_c01.jpg scan_box=827,1529,1022,1602 size=700x262
2026-12-02 09:03:13 UTC  CROP  P35 P35_c01.jpg scan_box=1018,1536,1129,1609 size=700x460
2026-12-02 09:03:13 UTC  CROP  P38 P38_c01.jpg scan_box=1152,1610,1290,1681 size=700x360
2026-12-02 09:03:14 UTC  CROP  P39 P39_c01.jpg scan_box=1057,1692,1196,1764 size=700x363
2026-12-02 09:03:14 UTC  CROP  P40 P40_c01.jpg scan_box=24,1658,317,1833 size=700x418 on=M01
2026-12-02 09:03:14 UTC  CROP  P41 P41_c01.jpg scan_box=339,1797,651,1886 size=700x200
2026-12-02 09:03:14 UTC  CROP  P43 P43_c01.jpg scan_box=422,1907,773,1971 size=700x128
2026-12-02 09:03:14 UTC  CROP  P44 P44_c01.jpg scan_box=827,1888,985,1973 size=700x377
2026-12-02 09:03:14 UTC  CROP  P46 P46_c01.jpg scan_box=1511,1924,1622,1990 size=700x416
2026-12-02 09:03:14 UTC  CROP  P47 P47_c01.jpg scan_box=1010,1990,1105,2043 size=700x391
2026-12-02 09:03:15 UTC  CROP  P48 P48_c01.jpg scan_box=841,2052,1168,2137 size=700x182
2026-12-02 09:03:15 UTC  CROP  P49 P49_c01.jpg scan_box=17,1783,316,1949 size=700x389
2026-12-02 09:03:15 UTC  CROP  P50 P50_c01.jpg scan_box=29,1951,316,2122 size=700x417
2026-12-02 09:05:07 UTC  READINGS  places=43 letters=83 seen_sha256=e62c4e581bad4b81ed2c55a86f79155974bd9e65e65f59179f38e0b1639219e7
2026-12-02 09:06:32 UTC  CROP  P49 P49_c02.jpg scan_box=912,12,1277,91 size=700x152 on=G01
2026-12-02 09:06:32 UTC  CROP  P04 P04_c02.jpg scan_box=1304,177,1561,252 size=700x204
2026-12-02 09:06:33 UTC  CROP  P12 P12_c02.jpg scan_box=1088,673,1407,768 size=700x208
2026-12-02 09:06:33 UTC  CROP  P09 P09_c02.jpg scan_box=1446,620,1617,687 size=700x274
2026-12-02 09:06:33 UTC  CROP  P50 P50_c02.jpg scan_box=247,1869,514,2151 size=663x700 on=page.jpg
2026-12-02 09:06:33 UTC  CROP  P25 P25_c02.jpg scan_box=309,897,411,973 size=700x522
2026-12-02 09:10:04 UTC  APPLY  places=43 changed=13 page_sha256=3bc944ca870089b99432788c6ee706195ea7b980e84f69e45458f564680cc2cc answers_sha256=86baff6e42b3a74760d7ff4cd174b9b915b44ac611645d11a8e0ff956f4339e2 unknown_commands=0
2026-12-02 09:10:04 UTC  DONE  all conditions hold
2026-12-02 09:40:11 UTC  DONE  all conditions hold
```
