# How the run worked: Q57_20_57_101

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_20_57_101

Page: cote 57, scan 101. Written by tools/done.py from out/progress.log, 2026-12-03 14:24:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 7 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 5 |
| SENSE | 2 |
| SKELETON | 7 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 17 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 20 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:16:01 UTC  PLACES  places=26 pictures=5 his=0 placed_by_map=33
2026-12-03 14:17:03 UTC  CROP  P02 P02_c01.jpg scan_box=822,65,1232,119 size=700x92
2026-12-03 14:17:03 UTC  CROP  P03 P03_c01.jpg scan_box=943,144,1025,192 size=700x410 on=G01
2026-12-03 14:17:03 UTC  CROP  P04 P04_c01.jpg scan_box=576,213,882,294 size=700x185 on=page.jpg
2026-12-03 14:17:03 UTC  CROP  P05 P05_c01.jpg scan_box=585,516,751,611 size=700x401
2026-12-03 14:17:03 UTC  CROP  P06 P06_c01.jpg scan_box=1108,555,1206,624 size=700x493
2026-12-03 14:17:03 UTC  CROP  P08 P08_c01.jpg scan_box=675,815,870,904 size=700x319 on=page.jpg
2026-12-03 14:17:04 UTC  CROP  P10 P10_c01.jpg scan_box=320,895,706,976 size=700x147 on=page.jpg
2026-12-03 14:17:04 UTC  CROP  P11 P11_c01.jpg scan_box=675,899,1599,980 size=700x61 on=page.jpg
2026-12-03 14:17:04 UTC  CROP  P12 P12_c01.jpg scan_box=923,1141,1355,1209 size=700x110
2026-12-03 14:17:04 UTC  CROP  P13 P13_c01.jpg scan_box=498,1228,764,1291 size=700x166
2026-12-03 14:17:04 UTC  CROP  P16 P16_c01.jpg scan_box=500,1427,1200,1512 size=700x85
2026-12-03 14:17:04 UTC  CROP  P17 P17_c01.jpg scan_box=1237,1506,1372,1555 size=700x254
2026-12-03 14:17:04 UTC  CROP  P18 P18_c01.jpg scan_box=1397,1501,1487,1557 size=700x436
2026-12-03 14:17:05 UTC  CROP  P19 P19_c01.jpg scan_box=350,1586,587,1644 size=700x171
2026-12-03 14:17:05 UTC  CROP  P21 P21_c01.jpg scan_box=1092,1572,1618,1637 size=700x87
2026-12-03 14:17:05 UTC  CROP  P21 P21_c02.jpg scan_box=362,1630,873,1706 size=700x104
2026-12-03 14:17:05 UTC  CROP  P22 P22_c01.jpg scan_box=919,1638,1166,1708 size=700x198
2026-12-03 14:17:05 UTC  CROP  P25 P25_c01.jpg scan_box=554,1888,760,1942 size=700x183
2026-12-03 14:17:05 UTC  CROP  P26 P26_c01.jpg scan_box=780,1862,915,1942 size=700x415
2026-12-03 14:17:06 UTC  CROP  P27 P27_c01.jpg scan_box=1100,1857,1171,1927 size=700x690
2026-12-03 14:17:06 UTC  CROP  P28 P28_c01.jpg scan_box=780,1948,924,2022 size=700x360
2026-12-03 14:17:06 UTC  CROP  P29 P29_c01.jpg scan_box=928,1962,1052,2023 size=700x344
2026-12-03 14:17:06 UTC  CROP  P30 P30_c01.jpg scan_box=1304,1950,1533,2004 size=700x165
2026-12-03 14:17:06 UTC  CROP  P31 P31_c01.jpg scan_box=645,2036,833,2103 size=700x249
2026-12-03 14:17:06 UTC  CROP  P32 P32_c01.jpg scan_box=1232,2024,1294,2061 size=700x418
2026-12-03 14:17:06 UTC  CROP  P34 P34_c01.jpg scan_box=1120,1046,1666,1149 size=700x132 on=G03
2026-12-03 14:17:07 UTC  CROP  P35 P35_c01.jpg scan_box=44,1116,303,1288 size=700x465 on=G03
2026-12-03 14:17:48 UTC  CROP  P05 P05_c02.jpg scan_box=1035,451,1311,520 size=700x175
2026-12-03 14:17:48 UTC  CROP  P08 P08_c02.jpg scan_box=801,815,1179,907 size=700x170 on=page.jpg
2026-12-03 14:17:49 UTC  CROP  P11 P11_c02.jpg scan_box=708,967,1337,1047 size=700x89 on=G03
2026-12-03 14:19:13 UTC  READINGS  places=26 letters=50 seen_sha256=d7592dd7cbc5c0af8f0597dd4953f212622c6ae3d0d9a5650c50f3b32eca9f8f
2026-12-03 14:24:12 UTC  APPLY  places=26 changed=20 page_sha256=0286a3d26437ef821cbfcc5d7e2806b888d17e7350d5d6a8db63fffa0bb06302 answers_sha256=0ede472dd320b22b58b26a5f94b803423149feb29252593a41f7a83b4567fdb9 unknown_commands=0
2026-12-03 14:24:12 UTC  DONE  all conditions hold
```
