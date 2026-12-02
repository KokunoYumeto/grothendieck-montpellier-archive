# How the run worked: Q93_27_93_096

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_27_93_096

Page: cote 93, scan 96. Written by tools/done.py from out/progress.log, 2026-12-02 09:06:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 33 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 33 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

33 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 12 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 2 |
| SENSE | 3 |
| SKELETON | 6 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 22 |
| low | 2 |
| medium | 9 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 23 |
| changed, without a close-up | 1 |
| kept, on a close-up | 12 |
| kept, without a close-up | 1 |

Changed without a close-up: X04 (none (G04 x0.92)).

## The log

```
2026-12-02 08:46:04 UTC  PLACES  places=33 pictures=5 his=0 placed_by_map=41
2026-12-02 08:47:17 UTC  CROP  P01 P01_c01.jpg scan_box=169,46,281,115 size=700x431
2026-12-02 08:47:18 UTC  CROP  P03 P03_c01.jpg scan_box=774,131,1042,205 size=700x193
2026-12-02 08:47:18 UTC  CROP  P05 P05_c01.jpg scan_box=220,262,378,348 size=700x381
2026-12-02 08:47:18 UTC  CROP  P06 P06_c01.jpg scan_box=341,546,428,655 size=559x700
2026-12-02 08:47:18 UTC  CROP  P08 P08_c01.jpg scan_box=1186,533,1271,628 size=626x700
2026-12-02 08:47:18 UTC  CROP  P09 P09_c01.jpg scan_box=612,625,729,696 size=700x425
2026-12-02 08:47:18 UTC  CROP  P09 P09_c02.jpg scan_box=707,615,959,696 size=700x225
2026-12-02 08:47:18 UTC  CROP  P10 P10_c01.jpg scan_box=230,713,739,795 size=700x113
2026-12-02 08:47:19 UTC  CROP  P11 P11_c01.jpg scan_box=1269,700,1431,770 size=700x302
2026-12-02 08:47:19 UTC  CROP  P13 P13_c01.jpg scan_box=1199,763,1444,829 size=700x189
2026-12-02 08:47:19 UTC  CROP  P14 P14_c01.jpg scan_box=243,858,683,929 size=700x113
2026-12-02 08:47:19 UTC  CROP  P15 P15_c01.jpg scan_box=675,800,1171,874 size=700x104
2026-12-02 08:47:19 UTC  CROP  P16 P16_c01.jpg scan_box=727,848,1032,906 size=700x133
2026-12-02 08:47:19 UTC  CROP  P18 P18_c01.jpg scan_box=867,916,1151,986 size=700x173
2026-12-02 08:47:19 UTC  CROP  P19 P19_c01.jpg scan_box=1060,979,1159,1053 size=700x523
2026-12-02 08:47:19 UTC  CROP  P20 P20_c01.jpg scan_box=1177,977,1245,1039 size=700x638
2026-12-02 08:47:20 UTC  CROP  P21 P21_c01.jpg scan_box=1269,976,1361,1041 size=700x495
2026-12-02 08:47:50 UTC  CROP  P24 P24_c01.jpg scan_box=221,1148,417,1211 size=700x225
2026-12-02 08:47:50 UTC  CROP  P25 P25_c01.jpg scan_box=226,1210,395,1283 size=700x302
2026-12-02 08:47:50 UTC  CROP  P26 P26_c01.jpg scan_box=1201,1198,1436,1254 size=700x167
2026-12-02 08:47:50 UTC  CROP  P27 P27_c01.jpg scan_box=660,1292,831,1346 size=700x221
2026-12-02 08:47:50 UTC  CROP  P28 P28_c01.jpg scan_box=245,1347,420,1426 size=700x316
2026-12-02 08:47:51 UTC  CROP  P29 P29_c01.jpg scan_box=679,1407,1037,1487 size=700x156
2026-12-02 08:47:51 UTC  CROP  P30 P30_c01.jpg scan_box=239,1498,561,1571 size=700x159
2026-12-02 08:47:51 UTC  CROP  P32 P32_c01.jpg scan_box=551,1603,800,1684 size=700x228
2026-12-02 08:47:51 UTC  CROP  P34 P34_c01.jpg scan_box=1020,1599,1425,1691 size=700x159
2026-12-02 08:47:51 UTC  CROP  P35 P35_c01.jpg scan_box=564,1772,1044,1860 size=700x128
2026-12-02 08:47:51 UTC  CROP  P36 P36_c01.jpg scan_box=1197,1757,1293,1860 size=652x700
2026-12-02 08:47:52 UTC  CROP  P37 P37_c01.jpg scan_box=1289,1753,1493,1845 size=700x316
2026-12-02 08:47:52 UTC  CROP  P38 P38_c01.jpg scan_box=900,1910,1446,1987 size=700x99
2026-12-02 08:47:52 UTC  CROP  P39 P39_c01.jpg scan_box=440,2033,1134,2129 size=700x97
2026-12-02 08:47:52 UTC  CROP  P40 P40_c01.jpg scan_box=1267,2057,1462,2138 size=700x291
2026-12-02 08:47:52 UTC  CROP  P41 P41_c01.jpg scan_box=730,2122,972,2184 size=700x179
2026-12-02 08:49:20 UTC  READINGS  places=33 letters=66 seen_sha256=87b9951906e01b17d8aad41ffdfd958cd4f57cf3fc6f090fc05d63243965bbbd
2026-12-02 08:51:11 UTC  CROP  P09 P09_c03.jpg scan_box=1128,608,1393,688 size=700x211
2026-12-02 08:51:11 UTC  CROP  P13 P13_c02.jpg scan_box=879,779,1166,851 size=700x176
2026-12-02 08:51:11 UTC  CROP  P16 P16_c02.jpg scan_box=1021,848,1387,912 size=700x122 on=G03
2026-12-02 08:51:11 UTC  CROP  P28 P28_c02.jpg scan_box=410,1332,808,1415 size=700x146
2026-12-02 08:51:11 UTC  CROP  X01 X01_c01.jpg scan_box=38,760,181,846 size=700x421 on=G02
2026-12-02 08:51:11 UTC  CROP  X02 X02_c01.jpg scan_box=237,1405,681,1506 size=700x159 on=G04
2026-12-02 08:51:12 UTC  CROP  X03 X03_c01.jpg scan_box=435,1187,996,1274 size=700x109 on=G04
2026-12-02 08:54:05 UTC  APPLY  places=33 changed=23 page_sha256=f6d56d9f457b13099c27d5ba780846b0c6e4be754918fb93caa55e00a4e387e7 answers_sha256=30f8d30c91996d2a0edf2ffc173836b01d1ab3171b49d974d06a577f613b43ad unknown_commands=0
2026-12-02 08:54:05 UTC  DONE  all conditions hold
2026-12-02 09:03:57 UTC  APPLY  places=33 changed=24 page_sha256=fb819c5fcea2e46cdc5eea57a256876e6248b8c68a7b7231db1724de6f3a3d9d answers_sha256=7ee164bcd396ad6c7fa3345e48efeb6e7abd5549fe34218471b91fc84e165364 unknown_commands=0
2026-12-02 09:03:57 UTC  DONE  all conditions hold
2026-12-02 09:06:48 UTC  DONE  all conditions hold
```
