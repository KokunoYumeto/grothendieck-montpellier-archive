# How the run worked: Q93_28_93_101

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_28_93_101

Page: cote 93, scan 101. Written by tools/done.py from out/progress.log, 2026-12-02 12:19:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 29 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 36 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

29 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 8 |
| open | 13 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 16 |
| low | 3 |
| medium | 10 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 24 |
| kept, on a close-up | 4 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:45:46 UTC  PLACES  places=29 pictures=6 his=0 placed_by_map=29
2026-12-02 11:47:18 UTC  CROP  P01 P01_c01.jpg scan_box=114,22,518,131 size=700x189
2026-12-02 11:47:18 UTC  CROP  P01 P01_c02.jpg scan_box=258,148,502,282 size=700x384
2026-12-02 11:47:18 UTC  CROP  P02 P02_c01.jpg scan_box=911,171,1262,267 size=700x191
2026-12-02 11:47:18 UTC  CROP  P02 P02_c02.jpg scan_box=1279,268,1494,375 size=700x348
2026-12-02 11:47:18 UTC  CROP  P03 P03_c01.jpg scan_box=908,359,1091,420 size=700x233
2026-12-02 11:47:19 UTC  CROP  P05 P05_c01.jpg scan_box=1084,416,1225,476 size=700x298
2026-12-02 11:47:19 UTC  CROP  P06 P06_c01.jpg scan_box=786,503,905,569 size=700x388
2026-12-02 11:47:19 UTC  CROP  P07 P07_c01.jpg scan_box=940,499,1184,582 size=700x238
2026-12-02 11:47:19 UTC  CROP  P08 P08_c01.jpg scan_box=1177,503,1274,553 size=700x361
2026-12-02 11:47:20 UTC  CROP  P09 P09_c01.jpg scan_box=1271,499,1422,556 size=700x264
2026-12-02 11:47:20 UTC  CROP  P10 P10_c01.jpg scan_box=1258,552,1373,621 size=700x420
2026-12-02 11:47:20 UTC  CROP  P11 P11_c01.jpg scan_box=1082,642,1196,692 size=700x307
2026-12-02 11:47:20 UTC  CROP  P13 P13_c01.jpg scan_box=1030,705,1195,762 size=700x242
2026-12-02 11:47:20 UTC  CROP  P14 P14_c01.jpg scan_box=916,790,1137,886 size=700x304
2026-12-02 11:47:21 UTC  CROP  P15 P15_c01.jpg scan_box=1214,858,1386,936 size=700x317
2026-12-02 11:47:21 UTC  CROP  P16 P16_c01.jpg scan_box=763,935,1420,1013 size=700x83
2026-12-02 11:47:21 UTC  CROP  P17 P17_c01.jpg scan_box=571,937,783,1020 size=700x274
2026-12-02 11:47:21 UTC  CROP  P19 P19_c01.jpg scan_box=238,1020,809,1093 size=700x89
2026-12-02 11:47:21 UTC  CROP  P20 P20_c01.jpg scan_box=968,1134,1169,1230 size=700x334
2026-12-02 11:47:22 UTC  CROP  P21 P21_c01.jpg scan_box=1021,1204,1205,1270 size=700x251
2026-12-02 11:47:22 UTC  CROP  P22 P22_c01.jpg scan_box=694,1329,881,1399 size=700x262
2026-12-02 11:47:22 UTC  CROP  P23 P23_c01.jpg scan_box=1126,1419,1393,1496 size=700x202
2026-12-02 11:48:33 UTC  CROP  P24 P24_c01.jpg scan_box=69,1763,518,1905 size=700x221
2026-12-02 11:48:34 UTC  CROP  P25 P25_c01.jpg scan_box=676,1755,957,1878 size=700x306
2026-12-02 11:48:34 UTC  CROP  P25 P25_c02.jpg scan_box=954,1785,1265,1876 size=700x205
2026-12-02 11:48:34 UTC  CROP  P25 P25_c03.jpg scan_box=1299,1793,1491,1852 size=700x215
2026-12-02 11:48:34 UTC  CROP  P26 P26_c01.jpg scan_box=187,1893,591,1973 size=700x139
2026-12-02 11:48:34 UTC  CROP  P26 P26_c02.jpg scan_box=646,1880,1204,1970 size=700x113
2026-12-02 11:48:34 UTC  CROP  P27 P27_c01.jpg scan_box=200,1990,542,2066 size=700x156
2026-12-02 11:48:35 UTC  CROP  P27 P27_c02.jpg scan_box=651,1957,1274,2054 size=700x109
2026-12-02 11:48:35 UTC  CROP  P29 P29_c01.jpg scan_box=553,2057,1059,2167 size=700x152
2026-12-02 11:48:35 UTC  CROP  P29 P29_c02.jpg scan_box=1048,2030,1410,2143 size=700x219
2026-12-02 11:48:35 UTC  CROP  P29 P29_c03.jpg scan_box=1145,2135,1505,2209 size=700x144
2026-12-02 11:48:35 UTC  CROP  P30 P30_c01.jpg scan_box=29,555,361,688 size=700x280
2026-12-02 11:48:36 UTC  CROP  P31 P31_c01.jpg scan_box=1277,29,1429,155 size=700x580
2026-12-02 11:49:39 UTC  CROP  P29 P29_c04.jpg scan_box=622,2141,1033,2226 size=700x145
2026-12-02 11:51:15 UTC  READINGS  places=29 letters=54 seen_sha256=6cd162151722b7428008c1f70c0fd0c3dfb71f099c917d5b46c4c333eabf2836
2026-12-02 11:54:18 UTC  CROP  P30 P30_c02.jpg scan_box=22,346,361,685 size=700x700
2026-12-02 11:56:09 UTC  CROP  X01 X01_c01.jpg scan_box=900,1314,1213,1390 size=700x170 on=G04
2026-12-02 11:58:19 UTC  APPLY  places=29 changed=24 page_sha256=7693a3573ad41a6a234bba4abf7bbe5543bd40caa625ee16726321b18f6f5b99 answers_sha256=e7bba9d9daddcc855cf575e9b09afe60e4268ea2c498713448bb167436663d55 unknown_commands=0
2026-12-02 11:58:19 UTC  DONE  all conditions hold
2026-12-02 12:17:24 UTC  DONE  all conditions hold
2026-12-02 12:19:22 UTC  DONE  all conditions hold
```
