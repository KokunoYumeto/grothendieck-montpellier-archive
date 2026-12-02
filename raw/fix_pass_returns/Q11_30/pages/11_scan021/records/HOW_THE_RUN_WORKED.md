# How the run worked: Q11_30_11_021

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q11_30_11_021

Page: cote 11, scan 21. Written by tools/done.py from out/progress.log, 2026-12-02 09:28:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 36 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 36 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

36 places listed.

| by choice | places |
|---|---|
| a letter | 19 |
| mine | 3 |
| open | 14 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 3 |
| PLAIN | 4 |
| SENSE | 1 |
| SKELETON | 7 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 18 |
| low | 4 |
| medium | 14 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 20 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:07:41 UTC  PLACES  places=36 pictures=7 his=0 placed_by_map=38
2026-12-02 09:09:58 UTC  CROP  P01 P01_c01.jpg scan_box=820,72,923,143 size=700x483
2026-12-02 09:09:58 UTC  CROP  P03 P03_c01.jpg scan_box=1285,26,1700,108 size=700x138
2026-12-02 09:09:59 UTC  CROP  P04 P04_c01.jpg scan_box=237,204,307,275 size=690x700
2026-12-02 09:09:59 UTC  CROP  P06 P06_c01.jpg scan_box=1474,205,1569,269 size=700x472
2026-12-02 09:09:59 UTC  CROP  P07 P07_c01.jpg scan_box=912,276,1083,352 size=700x311
2026-12-02 09:09:59 UTC  CROP  P08 P08_c01.jpg scan_box=237,378,301,453 size=597x700
2026-12-02 09:09:59 UTC  CROP  P09 P09_c01.jpg scan_box=310,383,390,452 size=700x604
2026-12-02 09:09:59 UTC  CROP  P12 P12_c01.jpg scan_box=1269,327,1567,407 size=700x188
2026-12-02 09:09:59 UTC  CROP  P16 P16_c01.jpg scan_box=1024,474,1223,564 size=700x317
2026-12-02 09:10:00 UTC  CROP  P19 P19_c01.jpg scan_box=1074,757,1661,902 size=700x173
2026-12-02 09:10:00 UTC  CROP  P20 P20_c01.jpg scan_box=419,823,672,910 size=700x241
2026-12-02 09:10:00 UTC  CROP  P21 P21_c01.jpg scan_box=303,939,386,1027 size=660x700
2026-12-02 09:10:00 UTC  CROP  P22 P22_c01.jpg scan_box=524,931,657,1011 size=700x421
2026-12-02 09:10:00 UTC  CROP  P23 P23_c01.jpg scan_box=1276,911,1604,987 size=700x162
2026-12-02 09:10:00 UTC  CROP  P24 P24_c01.jpg scan_box=424,991,819,1080 size=700x158
2026-12-02 09:10:00 UTC  CROP  P24 P24_c02.jpg scan_box=1179,973,1669,1055 size=700x117
2026-12-02 09:10:01 UTC  CROP  P25 P25_c01.jpg scan_box=284,1105,358,1187 size=632x700
2026-12-02 09:10:01 UTC  CROP  P26 P26_c01.jpg scan_box=476,1095,713,1177 size=700x242
2026-12-02 09:10:01 UTC  CROP  P27 P27_c01.jpg scan_box=1172,1074,1342,1147 size=700x301
2026-12-02 09:10:01 UTC  CROP  P29 P29_c01.jpg scan_box=598,1272,1083,1385 size=700x163
2026-12-02 09:10:01 UTC  CROP  P31 P31_c01.jpg scan_box=279,1594,579,1676 size=700x191
2026-12-02 09:10:01 UTC  CROP  P32 P32_c01.jpg scan_box=1051,1554,1202,1633 size=700x366
2026-12-02 09:10:01 UTC  CROP  P33 P33_c01.jpg scan_box=319,1673,684,1763 size=700x173 on=G05
2026-12-02 09:10:02 UTC  CROP  P34 P34_c01.jpg scan_box=744,1725,902,1803 size=700x346
2026-12-02 09:10:02 UTC  CROP  P35 P35_c01.jpg scan_box=1226,1698,1432,1779 size=700x275
2026-12-02 09:10:02 UTC  CROP  P37 P37_c01.jpg scan_box=734,1814,857,1887 size=700x415
2026-12-02 09:10:02 UTC  CROP  P38 P38_c01.jpg scan_box=893,1792,1192,1876 size=700x197
2026-12-02 09:10:02 UTC  CROP  P42 P42_c01.jpg scan_box=23,478,340,853 size=592x700 on=G02
2026-12-02 09:10:02 UTC  CROP  P43 P43_c01.jpg scan_box=35,1009,293,1141 size=700x358
2026-12-02 09:10:03 UTC  CROP  P44 P44_c01.jpg scan_box=33,1153,272,1362 size=700x612
2026-12-02 09:10:03 UTC  CROP  P45 P45_c01.jpg scan_box=36,1300,293,1510 size=700x572
2026-12-02 09:10:03 UTC  CROP  P47 P47_c01.jpg scan_box=19,1404,332,1673 size=700x602 on=G04
2026-12-02 09:10:03 UTC  CROP  P48 P48_c01.jpg scan_box=167,1405,292,1504 size=700x554 on=G04
2026-12-02 09:10:03 UTC  CROP  P49 P49_c01.jpg scan_box=19,1604,255,1742 size=700x409 on=G04
2026-12-02 09:12:43 UTC  CROP  P03 P03_c02.jpg scan_box=1504,26,1700,98 size=700x257
2026-12-02 09:12:43 UTC  CROP  X01 X01_c01.jpg scan_box=1200,1254,1480,1365 size=700x278 on=G03
2026-12-02 09:14:30 UTC  READINGS  places=36 letters=71 seen_sha256=119609edb4251b455ec88d37029368f81a730b5bc1b991af5bee623fc923d8c3
2026-12-02 09:17:38 UTC  CROP  P43 P43_c02.jpg scan_box=768,746,1434,908 size=700x170 on=G02
2026-12-02 09:17:38 UTC  CROP  P45 P45_c02.jpg scan_box=145,1201,263,1327 size=656x700 on=M02
2026-12-02 09:17:38 UTC  CROP  P47 P47_c02.jpg scan_box=143,1325,289,1453 size=700x614 on=M02
2026-12-02 09:25:08 UTC  APPLY  places=36 changed=17 page_sha256=afadd5860b47ee02d50921f955331de2747cdcc00553543da09992a609defa52 answers_sha256=7eaa2f6505ce5ac2a6c3844ee599421ebe38cccbb6c5bc2c9f94b22e3dbc384c unknown_commands=0
2026-12-02 09:25:08 UTC  DONE  all conditions hold
2026-12-02 09:28:00 UTC  DONE  all conditions hold
```
