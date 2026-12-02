# How the run worked: Q58_07_58_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q58_07_58_005

Page: cote 58, scan 5. Written by tools/done.py from out/progress.log, 2026-12-02 09:34:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 18 |
| mine | 1 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SENSE | 3 |
| SKELETON | 8 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 17 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 14 |
| kept, without a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:57:44 UTC  PLACES  places=25 pictures=5 his=0 placed_by_map=28
2026-12-02 08:59:01 UTC  CROP  P02 P02_c01.jpg scan_box=429,187,685,242 size=700x150
2026-12-02 08:59:02 UTC  CROP  P03 P03_c01.jpg scan_box=1351,172,1526,242 size=700x280
2026-12-02 08:59:02 UTC  CROP  P04 P04_c01.jpg scan_box=306,273,731,342 size=700x114
2026-12-02 08:59:02 UTC  CROP  P06 P06_c01.jpg scan_box=854,335,1100,460 size=700x356
2026-12-02 08:59:02 UTC  CROP  P07 P07_c01.jpg scan_box=1247,364,1381,448 size=700x439
2026-12-02 08:59:02 UTC  CROP  P08 P08_c01.jpg scan_box=1394,373,1538,447 size=700x360
2026-12-02 08:59:02 UTC  CROP  P10 P10_c01.jpg scan_box=728,519,840,576 size=700x356
2026-12-02 08:59:02 UTC  CROP  P11 P11_c01.jpg scan_box=346,616,746,729 size=700x198
2026-12-02 08:59:03 UTC  CROP  P11 P11_c02.jpg scan_box=754,623,1071,729 size=700x234
2026-12-02 08:59:03 UTC  CROP  P12 P12_c01.jpg scan_box=1180,881,1450,999 size=700x306
2026-12-02 08:59:03 UTC  CROP  P13 P13_c01.jpg scan_box=415,981,1128,1110 size=700x127
2026-12-02 08:59:03 UTC  CROP  P15 P15_c01.jpg scan_box=540,1137,904,1219 size=700x158
2026-12-02 08:59:03 UTC  CROP  P16 P16_c01.jpg scan_box=1124,1047,1406,1192 size=700x360
2026-12-02 08:59:03 UTC  CROP  P19 P19_c01.jpg scan_box=450,1314,561,1382 size=700x429
2026-12-02 08:59:04 UTC  CROP  P20 P20_c01.jpg scan_box=610,1381,1106,1459 size=700x110
2026-12-02 08:59:04 UTC  CROP  P21 P21_c01.jpg scan_box=1165,1372,1451,1447 size=700x184
2026-12-02 08:59:04 UTC  CROP  P22 P22_c01.jpg scan_box=550,1447,960,1509 size=700x106
2026-12-02 08:59:04 UTC  CROP  P28 P28_c01.jpg scan_box=461,2015,688,2107 size=700x284
2026-12-02 08:59:04 UTC  CROP  P29 P29_c01.jpg scan_box=856,332,1107,463 size=700x365 on=G01
2026-12-02 08:59:04 UTC  CROP  P30 P30_c01.jpg scan_box=1124,1047,1406,1192 size=700x360 on=G03
2026-12-02 09:00:13 UTC  CROP  P20 P20_c02.jpg scan_box=26,1284,392,1689 size=633x700 on=page.jpg
2026-12-02 09:00:13 UTC  CROP  P30 P30_c02.jpg scan_box=26,1284,392,1689 size=633x700 on=page.jpg
2026-12-02 09:00:56 UTC  READINGS  places=25 letters=50 seen_sha256=fbc4ffd043a7e6d54965c6b623d4bc6b4f11f8ee3ce783092bd0fdf001d51ddd
2026-12-02 09:02:15 UTC  CROP  P11 P11_c03.jpg scan_box=1188,628,1389,726 size=700x341
2026-12-02 09:02:15 UTC  CROP  P28 P28_c02.jpg scan_box=720,2019,1197,2093 size=700x109
2026-12-02 09:02:15 UTC  CROP  P29 P29_c02.jpg scan_box=1128,1048,1413,1194 size=700x359 on=G03
2026-12-02 09:03:55 UTC  APPLY  places=25 changed=5 page_sha256=1c84ef069093c5868c22319240a1f270207e32849bf0e9db97318a74e897c4c8 answers_sha256=c22fce6cee1d1197a3178c6dc7ca8083b75d0e8c3e4b7c0f5b3d9251ea06062b unknown_commands=0
2026-12-02 09:03:55 UTC  DONE  all conditions hold
2026-12-02 09:34:03 UTC  DONE  all conditions hold
```
