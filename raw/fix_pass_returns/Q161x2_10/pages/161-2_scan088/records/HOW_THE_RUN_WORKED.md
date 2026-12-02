# How the run worked: Q161x2_10_161-2_088

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x2_10_161-2_088

Page: cote 161-2, scan 88. Written by tools/done.py from out/progress.log, 2026-12-02 09:03:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 40 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 46 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

40 places listed.

| by choice | places |
|---|---|
| a letter | 21 |
| mine | 7 |
| open | 12 |

| decided by | places |
|---|---|
| INK | 13 |
| PAGE | 1 |
| SENSE | 5 |
| SKELETON | 7 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 27 |
| low | 7 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 23 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:31:05 UTC  PLACES  places=40 pictures=6 his=0 placed_by_map=53
2026-12-02 08:32:48 UTC  CROP  P01 P01_c01.jpg scan_box=156,176,564,253 size=700x132
2026-12-02 08:32:48 UTC  CROP  P03 P03_c01.jpg scan_box=836,247,1268,319 size=700x117
2026-12-02 08:32:48 UTC  CROP  P04 P04_c01.jpg scan_box=1398,249,1463,319 size=650x700
2026-12-02 08:32:49 UTC  CROP  P06 P06_c01.jpg scan_box=1483,291,1621,343 size=700x264
2026-12-02 08:32:49 UTC  CROP  P07 P07_c01.jpg scan_box=493,311,676,384 size=700x279
2026-12-02 08:32:49 UTC  CROP  P08 P08_c01.jpg scan_box=1256,316,1478,379 size=700x199
2026-12-02 08:32:49 UTC  CROP  P12 P12_c01.jpg scan_box=131,491,301,576 size=700x350
2026-12-02 08:32:49 UTC  CROP  P14 P14_c01.jpg scan_box=463,537,751,602 size=700x158
2026-12-02 08:32:49 UTC  CROP  P15 P15_c01.jpg scan_box=1023,507,1499,581 size=700x109
2026-12-02 08:32:50 UTC  CROP  P16 P16_c01.jpg scan_box=493,588,713,660 size=700x229
2026-12-02 08:32:50 UTC  CROP  P17 P17_c01.jpg scan_box=279,694,377,788 size=700x671
2026-12-02 08:32:50 UTC  CROP  P18 P18_c01.jpg scan_box=913,709,1133,781 size=700x229
2026-12-02 08:32:50 UTC  CROP  P19 P19_c01.jpg scan_box=1405,638,1704,785 size=700x344
2026-12-02 08:32:50 UTC  CROP  P20 P20_c01.jpg scan_box=1074,793,1519,868 size=700x118
2026-12-02 08:32:50 UTC  CROP  P21 P21_c01.jpg scan_box=371,846,737,922 size=700x145
2026-12-02 08:32:50 UTC  CROP  P22 P22_c01.jpg scan_box=1060,858,1283,934 size=700x239
2026-12-02 08:32:51 UTC  CROP  P24 P24_c01.jpg scan_box=885,901,1129,977 size=700x218
2026-12-02 08:32:51 UTC  CROP  P25 P25_c01.jpg scan_box=631,997,834,1056 size=700x203
2026-12-02 08:32:51 UTC  CROP  P26 P26_c01.jpg scan_box=233,1063,778,1126 size=700x81
2026-12-02 08:32:51 UTC  CROP  P27 P27_c01.jpg scan_box=733,1063,1120,1128 size=700x118
2026-12-02 08:32:51 UTC  CROP  P29 P29_c01.jpg scan_box=1036,1108,1254,1157 size=700x157
2026-12-02 08:32:51 UTC  CROP  P31 P31_c01.jpg scan_box=503,1181,1044,1272 size=700x118
2026-12-02 08:32:52 UTC  CROP  P31 P31_c02.jpg scan_box=896,1357,1488,1461 size=700x123
2026-12-02 08:32:52 UTC  CROP  P32 P32_c01.jpg scan_box=513,1427,1015,1521 size=700x131
2026-12-02 08:32:52 UTC  CROP  P33 P33_c01.jpg scan_box=973,1505,1311,1598 size=700x193
2026-12-02 08:32:52 UTC  CROP  P34 P34_c01.jpg scan_box=1257,1508,1502,1606 size=700x280
2026-12-02 08:32:52 UTC  CROP  P35 P35_c01.jpg scan_box=1108,1610,1259,1684 size=700x343
2026-12-02 08:32:52 UTC  CROP  P36 P36_c01.jpg scan_box=1408,1602,1612,1694 size=700x316
2026-12-02 08:32:53 UTC  CROP  P37 P37_c01.jpg scan_box=474,1675,589,1750 size=700x457
2026-12-02 08:32:53 UTC  CROP  P38 P38_c01.jpg scan_box=796,1665,861,1749 size=542x700
2026-12-02 08:32:53 UTC  CROP  P39 P39_c01.jpg scan_box=1206,1673,1639,1749 size=700x123
2026-12-02 08:32:53 UTC  CROP  P40 P40_c01.jpg scan_box=1241,1726,1649,1784 size=700x100
2026-12-02 08:32:53 UTC  CROP  P41 P41_c01.jpg scan_box=817,1766,969,1829 size=700x290
2026-12-02 08:32:53 UTC  CROP  P43 P43_c01.jpg scan_box=714,1813,1110,1894 size=700x143
2026-12-02 08:32:53 UTC  CROP  P45 P45_c01.jpg scan_box=711,1861,1083,1931 size=700x132
2026-12-02 08:32:54 UTC  CROP  P47 P47_c01.jpg scan_box=1128,1931,1301,2001 size=700x283
2026-12-02 08:32:54 UTC  CROP  P49 P49_c01.jpg scan_box=1470,1922,1650,1989 size=700x261
2026-12-02 08:32:54 UTC  CROP  P53 P53_c01.jpg scan_box=1538,1976,1661,2046 size=700x398
2026-12-02 08:32:54 UTC  CROP  P54 P54_c01.jpg scan_box=3,659,295,907 size=700x595 on=page.jpg
2026-12-02 08:32:54 UTC  CROP  P55 P55_c01.jpg scan_box=0,1181,428,1570 size=700x636 on=page.jpg
2026-12-02 08:32:54 UTC  CROP  P56 P56_c01.jpg scan_box=0,1608,377,2154 size=483x700 on=page.jpg
2026-12-02 08:32:55 UTC  CROP  X01 X01_c01.jpg scan_box=1292,1926,1458,1981 size=700x232 on=G06
2026-12-02 08:34:09 UTC  CROP  P35 P35_c02.jpg scan_box=1186,1622,1293,1677 size=700x360 on=G06
2026-12-02 08:34:09 UTC  CROP  P55 P55_c02.jpg scan_box=259,1404,574,1558 size=700x342 on=page.jpg
2026-12-02 08:34:10 UTC  CROP  P56 P56_c02.jpg scan_box=0,1601,503,2147 size=645x700 on=page.jpg
2026-12-02 08:34:10 UTC  CROP  X01 X01_c02.jpg scan_box=1302,1900,1445,1978 size=700x382 on=G06
2026-12-02 08:35:35 UTC  READINGS  places=40 letters=78 seen_sha256=63350d5b370d9e6980193d3b8cb2f7d622be12e50902e34c7a006493f96515f3
2026-12-02 08:38:29 UTC  APPLY  places=40 changed=17 page_sha256=68027bdf0cb777018255eef13984d4621fb09ec1a3fc706ce1d305bd94a05d3d answers_sha256=4039682e844f98cd457410e155a7c9b8388aa95a565978a702289226d1e6666b unknown_commands=3
2026-12-02 08:38:30 UTC  DONE  all conditions hold
2026-12-02 08:38:54 UTC  APPLY  places=40 changed=17 page_sha256=4952f2a678e11601356dc06cf6d976392b88f562e298d73f61c01b0f31a5cc05 answers_sha256=c405a0d4ebebe02b39efb2739a1f11b2ee75e25b1334dd4922c8649da9d49ac4 unknown_commands=0
2026-12-02 08:38:54 UTC  DONE  all conditions hold
2026-12-02 09:03:37 UTC  DONE  all conditions hold
```
