# How the run worked: P84_10_84_056

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P84_10_84_056

Page: cote 84, scan 56. Written by tools/done.py from out/progress.log, 2026-12-02 08:35:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 7 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 12 |
| medium | 4 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:23:21 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=24
2026-12-02 08:24:57 UTC  CROP  P01 P01_c01.jpg scan_box=478,105,672,192 size=700x314
2026-12-02 08:24:58 UTC  CROP  P03 P03_c01.jpg scan_box=1068,237,1402,338 size=700x212
2026-12-02 08:24:58 UTC  CROP  P04 P04_c01.jpg scan_box=1435,265,1636,357 size=700x320
2026-12-02 08:24:58 UTC  CROP  P05 P05_c01.jpg scan_box=466,425,885,520 size=700x159
2026-12-02 08:24:58 UTC  CROP  P05 P05_c02.jpg scan_box=977,395,1534,535 size=700x176
2026-12-02 08:24:58 UTC  CROP  P10 P10_c01.jpg scan_box=233,1141,378,1214 size=700x352
2026-12-02 08:24:58 UTC  CROP  P11 P11_c01.jpg scan_box=749,1117,970,1270 size=700x485
2026-12-02 08:24:59 UTC  CROP  P11 P11_c02.jpg scan_box=1101,1114,1666,1270 size=700x193
2026-12-02 08:24:59 UTC  CROP  P13 P13_c01.jpg scan_box=1057,1361,1192,1421 size=700x311
2026-12-02 08:24:59 UTC  CROP  P14 P14_c01.jpg scan_box=1220,1362,1467,1419 size=700x162
2026-12-02 08:24:59 UTC  CROP  P15 P15_c01.jpg scan_box=1223,1416,1497,1480 size=700x164
2026-12-02 08:24:59 UTC  CROP  P17 P17_c01.jpg scan_box=260,1899,539,1971 size=700x181
2026-12-02 08:24:59 UTC  CROP  P18 P18_c01.jpg scan_box=1362,1849,1621,1913 size=700x173
2026-12-02 08:25:00 UTC  CROP  P19 P19_c01.jpg scan_box=564,1962,847,2037 size=700x186
2026-12-02 08:25:00 UTC  CROP  P20 P20_c01.jpg scan_box=1078,1922,1511,2012 size=700x145
2026-12-02 08:25:00 UTC  CROP  P21 P21_c01.jpg scan_box=498,2031,838,2109 size=700x161
2026-12-02 08:25:00 UTC  CROP  P21 P21_c02.jpg scan_box=909,2015,1251,2106 size=700x186
2026-12-02 08:25:00 UTC  CROP  P22 P22_c01.jpg scan_box=1306,2020,1647,2086 size=700x135
2026-12-02 08:25:00 UTC  CROP  P23 P23_c01.jpg scan_box=1024,2103,1322,2176 size=700x171
2026-12-02 08:26:57 UTC  READINGS  places=16 letters=31 seen_sha256=900e94a96253544a5372f4fbb532fe32f6a1296626f11ccb6eaf08909e10413a
2026-12-02 08:28:59 UTC  CROP  P15 P15_c02.jpg scan_box=1492,1364,1667,1479 size=700x460
2026-12-02 08:31:12 UTC  APPLY  places=16 changed=7 page_sha256=d49c122494f0aacee124f844c91c81f447a69027607945990c4413c7c4f2e9e5 answers_sha256=83dd86d298ce770aed96d0a2622e91e5387094e2ef6c1c84289c81c6269c94cd unknown_commands=0
2026-12-02 08:31:12 UTC  DONE  all conditions hold
2026-12-02 08:35:11 UTC  DONE  all conditions hold
```
