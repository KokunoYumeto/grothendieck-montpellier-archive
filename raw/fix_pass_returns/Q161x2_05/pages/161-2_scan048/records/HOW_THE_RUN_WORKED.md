# How the run worked: Q161x2_05_161-2_048

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x2_05_161-2_048

Page: cote 161-2, scan 48. Written by tools/done.py from out/progress.log, 2026-12-02 08:49:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 50 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 50 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 1 |

## Places

50 places listed.

| by choice | places |
|---|---|
| a letter | 29 |
| mine | 7 |
| open | 14 |

| decided by | places |
|---|---|
| INK | 13 |
| PAGE | 9 |
| PLAIN | 1 |
| SENSE | 3 |
| SKELETON | 9 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 35 |
| low | 9 |
| medium | 6 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 32 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:06:57 UTC  PLACES  places=50 pictures=7 his=0 placed_by_map=64
2026-12-02 08:08:56 UTC  CROP  P01 P01_c01.jpg scan_box=141,17,225,54 size=700x308
2026-12-02 08:08:57 UTC  CROP  P02 P02_c01.jpg scan_box=376,124,448,184 size=700x583
2026-12-02 08:08:57 UTC  CROP  P03 P03_c01.jpg scan_box=380,258,657,421 size=700x412 on=G02
2026-12-02 08:08:57 UTC  CROP  P03 P03_c02.jpg scan_box=160,213,528,320 size=700x204 on=G02
2026-12-02 08:08:57 UTC  CROP  P04 P04_c01.jpg scan_box=326,569,541,634 size=700x212 on=G02
2026-12-02 08:08:57 UTC  CROP  P05 P05_c01.jpg scan_box=388,637,544,700 size=700x283
2026-12-02 08:08:57 UTC  CROP  P06 P06_c01.jpg scan_box=388,699,452,747 size=700x525
2026-12-02 08:08:58 UTC  CROP  P07 P07_c01.jpg scan_box=706,678,907,749 size=700x247
2026-12-02 08:08:58 UTC  CROP  P08 P08_c01.jpg scan_box=315,719,402,791 size=700x579
2026-12-02 08:08:58 UTC  CROP  P11 P11_c01.jpg scan_box=164,891,319,923 size=700x145 on=G03
2026-12-02 08:08:58 UTC  CROP  P13 P13_c01.jpg scan_box=888,160,956,220 size=700x618 on=G01
2026-12-02 08:08:58 UTC  CROP  P14 P14_c01.jpg scan_box=985,255,1233,313 size=700x164 on=G01
2026-12-02 08:08:58 UTC  CROP  P16 P16_c01.jpg scan_box=1196,381,1362,466 size=700x358 on=page.jpg
2026-12-02 08:08:58 UTC  CROP  P18 P18_c01.jpg scan_box=923,545,1339,612 size=700x113 on=G02
2026-12-02 08:08:59 UTC  CROP  P20 P20_c01.jpg scan_box=1133,637,1355,694 size=700x180 on=G02
2026-12-02 08:08:59 UTC  CROP  P21 P21_c01.jpg scan_box=1213,667,1354,729 size=700x308
2026-12-02 08:08:59 UTC  CROP  P23 P23_c01.jpg scan_box=1180,742,1245,797 size=700x592
2026-12-02 08:08:59 UTC  CROP  P24 P24_c01.jpg scan_box=1105,789,1157,840 size=700x687
2026-12-02 08:08:59 UTC  CROP  P25 P25_c01.jpg scan_box=411,921,581,973 size=700x214
2026-12-02 08:08:59 UTC  CROP  P27 P27_c01.jpg scan_box=550,957,626,1016 size=700x543
2026-12-02 08:08:59 UTC  CROP  P30 P30_c01.jpg scan_box=1018,952,1335,1033 size=700x179
2026-12-02 08:09:00 UTC  CROP  P31 P31_c01.jpg scan_box=86,1011,157,1069 size=700x572
2026-12-02 08:09:00 UTC  CROP  P34 P34_c01.jpg scan_box=905,1011,1177,1070 size=700x152
2026-12-02 08:09:00 UTC  CROP  P36 P36_c01.jpg scan_box=609,1051,888,1116 size=700x163
2026-12-02 08:09:00 UTC  CROP  P37 P37_c01.jpg scan_box=998,1057,1066,1107 size=700x515
2026-12-02 08:09:30 UTC  CROP  P16 P16_c02.jpg scan_box=1164,307,1352,384 size=700x287 on=G02
2026-12-02 08:09:30 UTC  CROP  P31 P31_c02.jpg scan_box=154,1012,213,1070 size=700x688
2026-12-02 08:09:30 UTC  CROP  P38 P38_c01.jpg scan_box=510,1095,733,1152 size=700x179
2026-12-02 08:09:30 UTC  CROP  P39 P39_c01.jpg scan_box=745,1092,913,1156 size=700x267
2026-12-02 08:09:30 UTC  CROP  P40 P40_c01.jpg scan_box=1087,1089,1269,1152 size=700x242
2026-12-02 08:09:31 UTC  CROP  P43 P43_c01.jpg scan_box=756,1147,1113,1218 size=700x139
2026-12-02 08:09:31 UTC  CROP  P44 P44_c01.jpg scan_box=1134,1158,1310,1208 size=700x199
2026-12-02 08:09:31 UTC  CROP  P45 P45_c01.jpg scan_box=350,1196,537,1250 size=700x202
2026-12-02 08:09:31 UTC  CROP  P47 P47_c01.jpg scan_box=994,1198,1062,1251 size=700x546
2026-12-02 08:09:31 UTC  CROP  P48 P48_c01.jpg scan_box=1049,1195,1192,1255 size=700x294
2026-12-02 08:09:31 UTC  CROP  P49 P49_c01.jpg scan_box=677,1238,852,1284 size=700x184
2026-12-02 08:09:32 UTC  CROP  P50 P50_c01.jpg scan_box=856,1240,996,1286 size=700x230
2026-12-02 08:09:32 UTC  CROP  P56 P56_c01.jpg scan_box=986,1305,1080,1360 size=700x410
2026-12-02 08:09:32 UTC  CROP  P57 P57_c01.jpg scan_box=410,1353,768,1404 size=700x100
2026-12-02 08:09:32 UTC  CROP  P62 P62_c01.jpg scan_box=815,1421,1107,1503 size=700x197
2026-12-02 08:09:32 UTC  CROP  P63 P63_c01.jpg scan_box=173,1478,484,1546 size=700x153
2026-12-02 08:09:32 UTC  CROP  P64 P64_c01.jpg scan_box=533,1542,714,1598 size=700x217
2026-12-02 08:09:33 UTC  CROP  P65 P65_c01.jpg scan_box=406,1595,996,1637 size=700x50
2026-12-02 08:09:33 UTC  CROP  P66 P66_c01.jpg scan_box=465,1628,646,1676 size=700x186
2026-12-02 08:09:33 UTC  CROP  P67 P67_c01.jpg scan_box=1071,1611,1336,1681 size=700x185
2026-12-02 08:09:33 UTC  CROP  P67 P67_c02.jpg scan_box=635,1670,1036,1724 size=700x94
2026-12-02 08:09:33 UTC  CROP  P68 P68_c01.jpg scan_box=635,1712,1046,1752 size=700x68
2026-12-02 08:09:34 UTC  CROP  P70 P70_c01.jpg scan_box=49,1006,206,1301 size=373x700 on=page.jpg
2026-12-02 08:09:34 UTC  CROP  P71 P71_c01.jpg scan_box=890,62,1122,200 size=700x416 on=page.jpg
2026-12-02 08:09:34 UTC  CROP  P72 P72_c01.jpg scan_box=968,681,1362,935 size=700x451 on=page.jpg
2026-12-02 08:10:49 UTC  READINGS  places=50 letters=99 seen_sha256=dea79317535749895a822304d32ddecaadc7b0aa551a2f35c2b302c04e6941cd
2026-12-02 08:12:10 UTC  CROP  P71 P71_c02.jpg scan_box=962,681,1362,907 size=700x396 on=page.jpg
2026-12-02 08:12:11 UTC  CROP  P72 P72_c02.jpg scan_box=24,997,212,1351 size=372x700 on=page.jpg
2026-12-02 08:12:11 UTC  CROP  P64 P64_c02.jpg scan_box=641,1540,792,1590 size=700x232 on=G06
2026-12-02 08:12:11 UTC  CROP  P53 P53_c01.jpg scan_box=448,1276,534,1325 size=700x399 on=G05
2026-12-02 08:12:11 UTC  CROP  P32 P32_c01.jpg scan_box=415,1008,571,1057 size=700x220 on=G04
2026-12-02 08:12:11 UTC  CROP-REFUSED  P66 used=55 cap=53
2026-12-02 08:13:48 UTC  CROP  X01 X01_c01.jpg scan_box=901,630,1349,688 size=700x91 on=G02
2026-12-02 08:13:48 UTC  CROP  P33 P33_c01.jpg scan_box=629,1008,842,1063 size=700x181 on=G04
2026-12-02 08:16:02 UTC  APPLY  places=50 changed=17 page_sha256=66fd30972ad13d76c774db99542f6b5471fc3dab809c1f7df49c982b8fe957da answers_sha256=4edb6e5ba4b605e8d19717705f55166ef825ff6a04af6a28b3d30e4ca3605149 unknown_commands=0
2026-12-02 08:16:02 UTC  DONE  all conditions hold
2026-12-02 08:49:36 UTC  DONE  all conditions hold
```
