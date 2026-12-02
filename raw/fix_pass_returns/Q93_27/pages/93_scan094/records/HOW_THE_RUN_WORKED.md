# How the run worked: Q93_27_93_094

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_27_93_094

Page: cote 93, scan 94. Written by tools/done.py from out/progress.log, 2026-12-02 09:06:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 11 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 7 |
| SKELETON | 4 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 16 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 19 |
| kept, on a close-up | 7 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:30:41 UTC  PLACES  places=23 pictures=5 his=0 placed_by_map=25
2026-12-02 08:32:13 UTC  CROP  P01 P01_c01.jpg scan_box=1186,55,1415,129 size=700x226 on=page.jpg
2026-12-02 08:32:13 UTC  CROP  P01 P01_c02.jpg scan_box=207,109,508,160 size=700x119
2026-12-02 08:32:14 UTC  CROP  P02 P02_c01.jpg scan_box=538,203,713,280 size=700x308
2026-12-02 08:32:14 UTC  CROP  P02 P02_c02.jpg scan_box=663,136,952,236 size=700x242
2026-12-02 08:32:14 UTC  CROP  P03 P03_c01.jpg scan_box=211,260,351,313 size=700x265
2026-12-02 08:32:14 UTC  CROP  P04 P04_c01.jpg scan_box=436,430,545,536 size=700x681
2026-12-02 08:32:14 UTC  CROP  P04 P04_c02.jpg scan_box=830,430,1043,533 size=700x338
2026-12-02 08:32:15 UTC  CROP  P05 P05_c01.jpg scan_box=239,664,525,734 size=700x171 on=G02
2026-12-02 08:32:15 UTC  CROP  P06 P06_c01.jpg scan_box=533,655,628,732 size=700x567 on=G02
2026-12-02 08:32:15 UTC  CROP  P07 P07_c01.jpg scan_box=439,818,616,923 size=700x415
2026-12-02 08:32:15 UTC  CROP  P07 P07_c02.jpg scan_box=976,821,1101,918 size=700x543
2026-12-02 08:32:15 UTC  CROP  P08 P08_c01.jpg scan_box=235,1011,380,1097 size=700x415
2026-12-02 08:32:15 UTC  CROP  P09 P09_c01.jpg scan_box=1068,1011,1325,1090 size=700x215
2026-12-02 08:32:16 UTC  CROP  P10 P10_c01.jpg scan_box=1093,1069,1265,1120 size=700x208
2026-12-02 08:32:16 UTC  CROP  P11 P11_c01.jpg scan_box=226,1130,332,1242 size=662x700
2026-12-02 08:32:16 UTC  CROP  P12 P12_c01.jpg scan_box=290,1178,564,1271 size=700x238
2026-12-02 08:32:43 UTC  CROP  P16 P16_c01.jpg scan_box=657,1279,1283,1389 size=700x123
2026-12-02 08:32:43 UTC  CROP  P17 P17_c01.jpg scan_box=274,1491,519,1712 size=700x631
2026-12-02 08:32:43 UTC  CROP  P18 P18_c01.jpg scan_box=563,1551,801,1711 size=700x471
2026-12-02 08:32:43 UTC  CROP  P18 P18_c02.jpg scan_box=954,1537,1306,1639 size=700x203
2026-12-02 08:32:44 UTC  CROP  P19 P19_c01.jpg scan_box=436,1726,1118,1824 size=700x101
2026-12-02 08:32:44 UTC  CROP  P20 P20_c01.jpg scan_box=1164,1802,1273,1902 size=700x642
2026-12-02 08:32:44 UTC  CROP  P21 P21_c01.jpg scan_box=316,1975,424,2060 size=700x551
2026-12-02 08:32:44 UTC  CROP  P24 P24_c01.jpg scan_box=818,1962,1417,2035 size=700x85
2026-12-02 08:32:44 UTC  CROP  P27 P27_c01.jpg scan_box=167,848,291,943 size=700x536 on=G02
2026-12-02 08:32:45 UTC  CROP  P28 P28_c01.jpg scan_box=169,484,234,555 size=641x700 on=G01
2026-12-02 08:32:45 UTC  CROP  P29 P29_c01.jpg scan_box=14,2137,129,2233 size=700x584 on=page.jpg
2026-12-02 08:32:45 UTC  CROP  X01 X01_c01.jpg scan_box=1093,2037,1401,2117 size=700x182 on=G05
2026-12-02 08:34:01 UTC  READINGS  places=23 letters=45 seen_sha256=7223fffeefcf6c0f2b89c47c1befe99468bd14d2497491816cbba704767689b8
2026-12-02 08:35:55 UTC  CROP  P11 P11_c02.jpg scan_box=1182,1081,1378,1149 size=700x243 on=G03
2026-12-02 08:35:55 UTC  CROP  P19 P19_c02.jpg scan_box=807,1723,1114,1823 size=700x228
2026-12-02 08:35:56 UTC  CROP  P29 P29_c02.jpg scan_box=180,866,282,939 size=700x501 on=G02
2026-12-02 08:35:57 UTC  CROP  X02 X02_c01.jpg scan_box=577,1367,739,1452 size=700x367 on=G04
2026-12-02 08:35:57 UTC  CROP  X03 X03_c01.jpg scan_box=362,1891,680,1975 size=700x185 on=G05
2026-12-02 08:37:43 UTC  CROP  X04 X04_c01.jpg scan_box=666,1181,769,1249 size=700x462 on=G03
2026-12-02 08:39:11 UTC  APPLY  places=23 changed=19 page_sha256=42667df32807c46291cadd601bf5d5d06a3c6ea7b8f2aa6d4b837d6cd3004a1f answers_sha256=396ea3cd9f9382f63378e9676983645e07bee04ac1b984fca81dfea59ca7ada5 unknown_commands=0
2026-12-02 08:39:12 UTC  DONE  all conditions hold
2026-12-02 09:03:57 UTC  APPLY  places=23 changed=19 page_sha256=42667df32807c46291cadd601bf5d5d06a3c6ea7b8f2aa6d4b837d6cd3004a1f answers_sha256=58e6e6ce5b6d1a3326ff41b3d05cea4260de09b5b842cf136f03339dd20c02f3 unknown_commands=0
2026-12-02 09:03:57 UTC  DONE  all conditions hold
2026-12-02 09:06:48 UTC  DONE  all conditions hold
```
