# How the run worked: Q67_16_67_087

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q67_16_67_087

Page: cote 67, scan 87. Written by tools/done.py from out/progress.log, 2026-12-03 08:26:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 33 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 35 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

33 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 10 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 11 |
| PAGE | 2 |
| PLAIN | 1 |
| SENSE | 5 |
| SKELETON | 6 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 22 |
| low | 6 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 18 |
| kept, on a close-up | 15 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:17:17 UTC  PLACES  places=33 pictures=5 his=0 placed_by_map=43
2026-12-03 08:18:54 UTC  CROP  P01 P01_c01.jpg scan_box=1610,93,1964,253 size=700x316
2026-12-03 08:18:54 UTC  CROP  P02 P02_c01.jpg scan_box=1210,221,1403,310 size=700x323
2026-12-03 08:18:54 UTC  CROP  P03 P03_c01.jpg scan_box=1403,233,1584,305 size=700x278
2026-12-03 08:18:54 UTC  CROP  P04 P04_c01.jpg scan_box=1626,225,1938,312 size=700x195
2026-12-03 08:18:54 UTC  CROP  P05 P05_c01.jpg scan_box=520,337,857,418 size=700x168
2026-12-03 08:18:55 UTC  CROP  P06 P06_c01.jpg scan_box=305,419,1139,527 size=700x91
2026-12-03 08:18:55 UTC  CROP  P07 P07_c01.jpg scan_box=1060,605,1176,661 size=700x338
2026-12-03 08:18:55 UTC  CROP  P08 P08_c01.jpg scan_box=274,768,449,848 size=700x320
2026-12-03 08:18:55 UTC  CROP  P09 P09_c01.jpg scan_box=327,865,607,949 size=700x210
2026-12-03 08:18:55 UTC  CROP  P11 P11_c01.jpg scan_box=961,792,1087,881 size=700x494
2026-12-03 08:18:56 UTC  CROP  P14 P14_c01.jpg scan_box=1344,869,1729,951 size=700x149
2026-12-03 08:18:56 UTC  CROP  P16 P16_c01.jpg scan_box=1494,936,1784,1058 size=700x294
2026-12-03 08:18:56 UTC  CROP  P17 P17_c01.jpg scan_box=309,1167,634,1250 size=700x179
2026-12-03 08:18:56 UTC  CROP  P18 P18_c01.jpg scan_box=706,1109,932,1226 size=700x362
2026-12-03 08:18:56 UTC  CROP  P20 P20_c01.jpg scan_box=675,1248,903,1335 size=700x267
2026-12-03 08:18:56 UTC  CROP  P21 P21_c01.jpg scan_box=1242,1202,1452,1295 size=700x310
2026-12-03 08:18:57 UTC  CROP  P22 P22_c01.jpg scan_box=1736,1178,2030,1287 size=700x260
2026-12-03 08:18:57 UTC  CROP  P23 P23_c01.jpg scan_box=307,1490,431,1565 size=700x423
2026-12-03 08:18:57 UTC  CROP  P25 P25_c01.jpg scan_box=370,1669,792,1763 size=700x156
2026-12-03 08:18:57 UTC  CROP  P26 P26_c01.jpg scan_box=1646,1552,1859,1697 size=700x477
2026-12-03 08:18:57 UTC  CROP  P29 P29_c01.jpg scan_box=1135,1990,1435,2077 size=700x203
2026-12-03 08:18:57 UTC  CROP  P31 P31_c01.jpg scan_box=1267,1983,1435,2079 size=700x400 on=G03
2026-12-03 08:18:57 UTC  CROP  P32 P32_c01.jpg scan_box=1561,2072,1817,2170 size=700x268
2026-12-03 08:18:58 UTC  CROP  P33 P33_c01.jpg scan_box=310,2265,661,2375 size=700x219
2026-12-03 08:18:58 UTC  CROP  P34 P34_c01.jpg scan_box=1128,2197,1447,2287 size=700x197
2026-12-03 08:18:58 UTC  CROP  P36 P36_c01.jpg scan_box=750,2423,1032,2541 size=700x293
2026-12-03 08:18:58 UTC  CROP  P37 P37_c01.jpg scan_box=1922,2365,2152,2455 size=700x274
2026-12-03 08:18:58 UTC  CROP  P38 P38_c01.jpg scan_box=693,2489,1089,2603 size=700x202
2026-12-03 08:18:58 UTC  CROP  P39 P39_c01.jpg scan_box=1074,2568,1538,2694 size=700x190
2026-12-03 08:18:59 UTC  CROP  P40 P40_c01.jpg scan_box=776,2707,931,2799 size=700x415
2026-12-03 08:18:59 UTC  CROP  P41 P41_c01.jpg scan_box=1096,2896,1299,2967 size=700x245 on=G05
2026-12-03 08:18:59 UTC  CROP  P42 P42_c01.jpg scan_box=1260,2732,1683,2811 size=700x131
2026-12-03 08:18:59 UTC  CROP  P43 P43_c01.jpg scan_box=568,2851,682,2920 size=700x424
2026-12-03 08:19:45 UTC  CROP  P31 P31_c02.jpg scan_box=277,2134,575,2267 size=700x312
2026-12-03 08:19:45 UTC  CROP  P41 P41_c02.jpg scan_box=1717,2646,1971,2724 size=700x215 on=G05
2026-12-03 08:20:56 UTC  READINGS  places=33 letters=64 seen_sha256=672dac522a8cbec3f42533ad3144a622063f0a79e7527c7f159b33917d4ab4b8
2026-12-03 08:24:16 UTC  CROP  X01 X01_c01.jpg scan_box=1021,489,1186,571 size=700x348 on=G01
2026-12-03 08:26:07 UTC  APPLY  places=33 changed=18 page_sha256=0c9f8f8e502d96af668db8cfc39c7828fa00b00d03aedeb6a38e772a9eea395d answers_sha256=7854eb6f6f777ed305c5485c9b8315e690b261ad7925a7ee8b470b2221a2e16b unknown_commands=0
2026-12-03 08:26:07 UTC  DONE  all conditions hold
```
