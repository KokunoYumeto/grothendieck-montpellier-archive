# How the run worked: P70_10_70_110

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P70_10_70_110

Page: cote 70, scan 110. Written by tools/done.py from out/progress.log, 2026-12-02 08:17:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 7 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 4 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 9 |
| low | 3 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| changed, without a close-up | 1 |
| kept, on a close-up | 5 |

Changed without a close-up: X01 (none (G02 x0.85)).

## The log

```
2026-12-02 08:04:02 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=30
2026-12-02 08:05:19 UTC  CROP  P01 P01_c01.jpg scan_box=1186,67,1498,172 size=700x236
2026-12-02 08:05:19 UTC  CROP  P03 P03_c01.jpg scan_box=982,244,1099,321 size=700x461
2026-12-02 08:05:19 UTC  CROP  P04 P04_c01.jpg scan_box=635,342,775,448 size=700x530
2026-12-02 08:05:19 UTC  CROP  P06 P06_c01.jpg scan_box=1210,429,1539,539 size=700x234
2026-12-02 08:05:19 UTC  CROP  P07 P07_c01.jpg scan_box=655,526,1236,668 size=700x171
2026-12-02 08:05:19 UTC  CROP  P08 P08_c01.jpg scan_box=1261,566,1410,670 size=700x489
2026-12-02 08:05:20 UTC  CROP  P09 P09_c01.jpg scan_box=807,689,947,764 size=700x375
2026-12-02 08:05:20 UTC  CROP  P10 P10_c01.jpg scan_box=1202,652,1579,777 size=700x232
2026-12-02 08:05:20 UTC  CROP  P11 P11_c01.jpg scan_box=1097,866,1216,964 size=700x576
2026-12-02 08:05:20 UTC  CROP  P12 P12_c01.jpg scan_box=340,968,674,1089 size=700x254
2026-12-02 08:05:20 UTC  CROP  P13 P13_c01.jpg scan_box=687,975,779,1060 size=700x647
2026-12-02 08:05:20 UTC  CROP  P15 P15_c01.jpg scan_box=497,1222,740,1298 size=700x219
2026-12-02 08:06:25 UTC  CROP  P17 P17_c01.jpg scan_box=1139,1293,1274,1381 size=700x456
2026-12-02 08:06:26 UTC  CROP  P21 P21_c01.jpg scan_box=1200,1596,1354,1719 size=700x559
2026-12-02 08:06:26 UTC  CROP  P24 P24_c01.jpg scan_box=1258,1796,1625,1887 size=700x174
2026-12-02 08:06:26 UTC  CROP  P27 P27_c01.jpg scan_box=1096,1994,1279,2073 size=700x302
2026-12-02 08:06:26 UTC  CROP  P29 P29_c01.jpg scan_box=987,2201,1162,2298 size=700x388
2026-12-02 08:06:26 UTC  CROP  P30 P30_c01.jpg scan_box=1376,2221,1631,2293 size=700x198
2026-12-02 08:06:26 UTC  CROP  P31 P31_c01.jpg scan_box=12,527,568,928 size=700x505 on=page.jpg
2026-12-02 08:06:27 UTC  CROP  P31 P31_c02.jpg scan_box=4,815,548,1243 size=700x551 on=page.jpg
2026-12-02 08:07:51 UTC  CROP  P31 P31_c03.jpg scan_box=16,786,288,974 size=700x484 on=G02
2026-12-02 08:09:45 UTC  READINGS  places=19 letters=36 seen_sha256=5a503ab60ff0b744d0fe17ab6da90e6a083473495049e1fe4b540011b96ec417
2026-12-02 08:15:18 UTC  APPLY  places=19 changed=15 page_sha256=a8002f31dab0239bd282acd4b1aa7b074e6380a893d14c0960ea04632935c7df answers_sha256=867b6e15c6cee9f595e0aede925140be2e5c4eaf3e86dd78fa19ab2dd8aa4c11 unknown_commands=0
2026-12-02 08:15:19 UTC  DONE  all conditions hold
2026-12-02 08:17:31 UTC  DONE  all conditions hold
```
