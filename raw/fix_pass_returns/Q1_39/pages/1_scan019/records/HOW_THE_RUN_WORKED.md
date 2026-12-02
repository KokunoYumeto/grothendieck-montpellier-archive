# How the run worked: Q1_39_1_019

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q1_39_1_019

Page: cote 1, scan 19. Written by tools/done.py from out/progress.log, 2026-12-02 09:38:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 4 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 3 |
| open | 7 |

| decided by | places |
|---|---|
| HIS | 3 |
| INK | 4 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 8 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 16 |
| low | 1 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 18 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:53:14 UTC  PLACES  places=25 pictures=5 his=4 placed_by_map=35
2026-12-02 08:54:33 UTC  CROP  P01 P01_c01.jpg scan_box=1140,269,1321,341 size=700x278
2026-12-02 08:54:33 UTC  CROP  P02 P02_c01.jpg scan_box=983,336,1305,434 size=700x213
2026-12-02 08:54:33 UTC  CROP  P03 P03_c01.jpg scan_box=1335,331,1714,449 size=700x218
2026-12-02 08:54:33 UTC  CROP  P04 P04_c01.jpg scan_box=756,461,1041,533 size=700x177
2026-12-02 08:54:33 UTC  CROP  P06 P06_c01.jpg scan_box=254,635,1070,714 size=700x68
2026-12-02 08:54:33 UTC  CROP  P08 P08_c01.jpg scan_box=584,814,740,897 size=700x372
2026-12-02 08:54:34 UTC  CROP  P09 P09_c01.jpg scan_box=952,814,1055,896 size=700x557
2026-12-02 08:54:34 UTC  CROP  P10 P10_c01.jpg scan_box=1358,830,1544,913 size=700x312
2026-12-02 08:54:34 UTC  CROP  P11 P11_c01.jpg scan_box=745,893,1128,983 size=700x164
2026-12-02 08:54:34 UTC  CROP  P14 P14_c01.jpg scan_box=1298,1046,1512,1152 size=700x347
2026-12-02 08:54:34 UTC  CROP  P16 P16_c01.jpg scan_box=157,1079,655,1190 size=700x156
2026-12-02 08:54:34 UTC  CROP  P19 P19_c01.jpg scan_box=638,1403,954,1486 size=700x184
2026-12-02 08:54:34 UTC  CROP  P20 P20_c01.jpg scan_box=1556,1419,1692,1496 size=700x396
2026-12-02 08:54:35 UTC  CROP  P21 P21_c01.jpg scan_box=288,1494,711,1576 size=700x136
2026-12-02 08:54:35 UTC  CROP  P22 P22_c01.jpg scan_box=407,1678,497,1751 size=700x568
2026-12-02 08:54:35 UTC  CROP  P23 P23_c01.jpg scan_box=312,1770,615,1855 size=700x196
2026-12-02 08:54:35 UTC  CROP  P23 P23_c02.jpg scan_box=670,1778,928,1861 size=700x225
2026-12-02 08:54:35 UTC  CROP  P24 P24_c01.jpg scan_box=1157,1849,1296,1940 size=700x458
2026-12-02 08:54:35 UTC  CROP  P26 P26_c01.jpg scan_box=721,1977,875,2062 size=700x386
2026-12-02 08:54:36 UTC  CROP  P27 P27_c01.jpg scan_box=343,2057,583,2137 size=700x233
2026-12-02 08:54:36 UTC  CROP  P28 P28_c01.jpg scan_box=934,2134,1694,2222 size=700x81
2026-12-02 08:54:36 UTC  CROP  P29 P29_c01.jpg scan_box=646,2173,961,2245 size=700x160
2026-12-02 08:54:36 UTC  CROP  P30 P30_c01.jpg scan_box=1119,2259,1749,2391 size=700x147
2026-12-02 08:54:36 UTC  CROP  P31 P31_c01.jpg scan_box=316,2318,590,2405 size=700x222
2026-12-02 08:54:36 UTC  CROP  P33 P33_c01.jpg scan_box=379,2475,543,2523 size=700x205
2026-12-02 08:54:36 UTC  CROP  P35 P35_c01.jpg scan_box=1100,2509,1453,2576 size=700x133
2026-12-02 08:57:30 UTC  READINGS  places=25 letters=49 seen_sha256=311f4a244408b8881a5aa27c0cb84494ae21c5f31bc393f3f5d6698ae3453eb4
2026-12-02 09:00:32 UTC  CROP  P31 P31_c02.jpg scan_box=1179,2391,1276,2460 size=700x498
2026-12-02 09:00:32 UTC  CROP  X01 X01_c01.jpg scan_box=890,1969,1091,2054 size=700x296 on=G04
2026-12-02 09:00:32 UTC  CROP  X02 X02_c01.jpg scan_box=1107,1083,1218,1167 size=700x530 on=G02
2026-12-02 09:00:33 UTC  CROP  X03 X03_c01.jpg scan_box=1065,1014,1325,1090 size=700x205 on=G02
2026-12-02 09:00:33 UTC  CROP  X04 X04_c01.jpg scan_box=1282,1323,1650,1404 size=700x154 on=G03
2026-12-02 09:04:33 UTC  APPLY  places=25 changed=11 page_sha256=34374c74c778e2082601dcf733bcdf4a968656b9edbde3a862fd849f10a909ba answers_sha256=a1c91f233630a5eb9e63e7536db84d60bf71dd3441c9af6a138b0c22ffc16480 unknown_commands=0
2026-12-02 09:04:33 UTC  DONE  all conditions hold
2026-12-02 09:11:28 UTC  APPLY  places=25 changed=11 page_sha256=fdfbce5dea9713cb191cf2d81b7ad36a0e19b7e9338e8036a9811278244063d0 answers_sha256=d68a2fa13dd2335db2915a62133025be62b17093db6a66cc06c7c55469554a8c unknown_commands=0
2026-12-02 09:11:28 UTC  DONE  all conditions hold
2026-12-02 09:38:42 UTC  DONE  all conditions hold
```
