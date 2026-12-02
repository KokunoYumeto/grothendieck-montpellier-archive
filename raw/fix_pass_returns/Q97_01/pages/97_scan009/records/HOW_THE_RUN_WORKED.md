# How the run worked: Q97_01_97_009

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q97_01_97_009

Page: cote 97, scan 9. Written by tools/done.py from out/progress.log, 2026-12-02 09:23:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 41 place pictures, 6 `_his` pictures |
| step 2, cut with crop.py | 43 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

41 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 20 |
| open | 5 |

| decided by | places |
|---|---|
| HIS | 1 |
| INK | 7 |
| PAGE | 11 |
| SENSE | 5 |
| SKELETON | 9 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 34 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 21 |
| changed, without a close-up | 4 |
| kept, on a close-up | 17 |
| kept, without a close-up | 1 |

Changed without a close-up: P13 (none (G02 x0.78)), P20 (none (G02 x0.78)), P35 (none (G03 x0.70)), P42 (none (G04 x0.66)).

## The log

```
2026-12-02 08:45:55 UTC  PLACES  places=41 pictures=4 his=6 placed_by_map=46
2026-12-02 08:48:38 UTC  CROP  P01 P01_c01.jpg scan_box=1398,60,1661,190 size=700x346 on=page.jpg
2026-12-02 08:48:38 UTC  CROP  P02 P02_c01.jpg scan_box=316,152,379,212 size=700x667
2026-12-02 08:48:38 UTC  CROP  P03 P03_c01.jpg scan_box=736,158,842,206 size=700x317
2026-12-02 08:48:39 UTC  CROP  P04 P04_c01.jpg scan_box=593,226,674,306 size=700x691
2026-12-02 08:48:39 UTC  CROP  P05 P05_c01.jpg scan_box=1161,232,1591,316 size=700x137
2026-12-02 08:48:39 UTC  CROP  P07 P07_c01.jpg scan_box=738,280,875,392 size=700x572
2026-12-02 08:48:39 UTC  CROP  P08 P08_c01.jpg scan_box=831,309,936,393 size=700x560
2026-12-02 08:48:39 UTC  CROP  P09 P09_c01.jpg scan_box=221,409,436,502 size=700x303
2026-12-02 08:48:39 UTC  CROP  P10 P10_c01.jpg scan_box=1087,397,1399,468 size=700x159 on=G01
2026-12-02 08:48:40 UTC  CROP  P15 P15_c01.jpg scan_box=716,554,957,638 size=700x244
2026-12-02 08:48:40 UTC  CROP  P18 P18_c01.jpg scan_box=386,728,1058,827 size=700x103
2026-12-02 08:48:40 UTC  CROP  P19 P19_c01.jpg scan_box=1230,670,1558,771 size=700x216
2026-12-02 08:48:40 UTC  CROP  P21 P21_c01.jpg scan_box=591,829,1039,916 size=700x136
2026-12-02 08:48:40 UTC  CROP  P22 P22_c01.jpg scan_box=1012,816,1365,903 size=700x173
2026-12-02 08:48:40 UTC  CROP  P23 P23_c01.jpg scan_box=528,921,946,1036 size=700x193
2026-12-02 08:48:41 UTC  CROP  P25 P25_c01.jpg scan_box=899,1036,1031,1146 size=700x583 on=G03
2026-12-02 08:48:41 UTC  CROP  P26 P26_c01.jpg scan_box=958,1078,1051,1154 size=700x572
2026-12-02 08:48:41 UTC  CROP  P27 P27_c01.jpg scan_box=1042,1039,1256,1146 size=700x350
2026-12-02 08:48:41 UTC  CROP  P28 P28_c01.jpg scan_box=242,1219,719,1310 size=700x134
2026-12-02 08:48:41 UTC  CROP  P29 P29_c01.jpg scan_box=1215,1151,1358,1239 size=700x431
2026-12-02 08:48:42 UTC  CROP  P30 P30_c01.jpg scan_box=542,1295,739,1379 size=700x298
2026-12-02 08:48:42 UTC  CROP  P31 P31_c01.jpg scan_box=255,1421,653,1496 size=700x132
2026-12-02 08:48:42 UTC  CROP  P33 P33_c01.jpg scan_box=1424,1311,1644,1415 size=700x331
2026-12-02 08:48:42 UTC  CROP  P33 P33_c02.jpg scan_box=265,1454,807,1596 size=700x183
2026-12-02 08:48:42 UTC  CROP  P34 P34_c01.jpg scan_box=650,1447,743,1514 size=700x504
2026-12-02 08:48:42 UTC  CROP  P36 P36_c01.jpg scan_box=562,1654,1170,1766 size=700x129
2026-12-02 08:48:43 UTC  CROP  P37 P37_c01.jpg scan_box=1085,1686,1312,1756 size=700x216
2026-12-02 08:48:43 UTC  CROP  P38 P38_c01.jpg scan_box=901,1796,1081,1866 size=700x272
2026-12-02 08:48:43 UTC  CROP  P39 P39_c01.jpg scan_box=1357,1820,1439,1902 size=700x700
2026-12-02 08:48:43 UTC  CROP  P40 P40_c01.jpg scan_box=1462,1822,1596,1900 size=700x407
2026-12-02 08:48:43 UTC  CROP  P41 P41_c01.jpg scan_box=625,1923,692,1996 size=642x700
2026-12-02 08:48:43 UTC  CROP  P45 P45_c01.jpg scan_box=392,2090,477,2140 size=700x412
2026-12-02 08:48:44 UTC  CROP  P46 P46_c01.jpg scan_box=466,2066,1220,2139 size=700x68
2026-12-02 08:48:44 UTC  CROP  P47 P47_c01.jpg scan_box=38,1191,270,1743 size=294x700 on=page.jpg
2026-12-02 08:48:44 UTC  CROP  P47 P47_c02.jpg scan_box=38,635,274,1191 size=297x700 on=page.jpg
2026-12-02 08:48:44 UTC  CROP  P47 P47_c03.jpg scan_box=41,338,270,636 size=538x700 on=page.jpg
2026-12-02 08:48:44 UTC  CROP  P48 P48_c01.jpg scan_box=3,1910,324,2131 size=700x482 on=page.jpg
2026-12-02 08:56:21 UTC  CROP  P47 P47_c04.jpg scan_box=186,140,282,400 size=258x700 on=page.jpg
2026-12-02 08:56:21 UTC  CROP  P48 P48_c02.jpg scan_box=3,1984,335,2142 size=700x333 on=G04
2026-12-02 08:56:21 UTC  CROP  P14 P14_c01.jpg scan_box=615,550,824,634 size=700x281
2026-12-02 08:56:21 UTC  CROP  P36 P36_c02.jpg scan_box=272,1648,704,1792 size=700x233
2026-12-02 08:56:21 UTC  CROP  P43 P43_c01.jpg scan_box=770,1988,1514,2071 size=700x78
2026-12-02 08:56:21 UTC  CROP  P44 P44_c01.jpg scan_box=1449,2037,1653,2100 size=700x216
2026-12-02 08:58:28 UTC  READINGS  places=41 letters=80 seen_sha256=62dea4800a991c94019d4df21b90bcf23c07d26528ccace0663293894fb71444
2026-12-02 09:00:20 UTC  CROP  P11 P11_c01.jpg scan_box=1400,383,1495,460 size=700x567 on=G01
2026-12-02 09:02:45 UTC  CROP  X01 X01_c01.jpg scan_box=1400,383,1495,460 size=700x567 on=G01
2026-12-02 09:02:45 UTC  CROP  X02 X02_c01.jpg scan_box=1137,1926,1644,1996 size=700x97 on=G04
2026-12-02 09:07:27 UTC  APPLY  places=41 changed=25 page_sha256=392c1d120f0dfbfb01d9bd38b0a44dcec12055dac2e832a561f4160fdb0cc346 answers_sha256=6ef3a56b7361a5358e651e8ec843d9f4cc011f65ac627eb517d2eaa610452284 unknown_commands=0
2026-12-02 09:07:28 UTC  DONE  all conditions hold
2026-12-02 09:23:43 UTC  DONE  all conditions hold
```
