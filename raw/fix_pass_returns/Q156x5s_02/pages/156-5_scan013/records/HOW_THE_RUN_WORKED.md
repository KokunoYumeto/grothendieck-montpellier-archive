# How the run worked: Q156x5s_02_156-5_013

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x5s_02_156-5_013

Page: cote 156-5, scan 13. Written by tools/done.py from out/progress.log, 2026-12-02 16:02:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 6 |
| SENSE | 3 |
| SKELETON | 3 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:55:47 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=29
2026-12-02 15:57:21 UTC  CROP  P01 P01_c01.jpg scan_box=272,90,492,176 size=700x274
2026-12-02 15:57:21 UTC  CROP  P04 P04_c01.jpg scan_box=1432,424,1619,519 size=700x356
2026-12-02 15:57:21 UTC  CROP  P07 P07_c01.jpg scan_box=642,617,857,738 size=700x394
2026-12-02 15:57:21 UTC  CROP  P08 P08_c01.jpg scan_box=1153,641,1642,758 size=700x167
2026-12-02 15:57:21 UTC  CROP  P09 P09_c01.jpg scan_box=409,729,571,839 size=700x475
2026-12-02 15:57:22 UTC  CROP  P10 P10_c01.jpg scan_box=726,696,1342,793 size=700x110
2026-12-02 15:57:22 UTC  CROP  P15 P15_c01.jpg scan_box=897,1005,1072,1111 size=700x424
2026-12-02 15:57:22 UTC  CROP  P16 P16_c01.jpg scan_box=310,1129,724,1221 size=700x156
2026-12-02 15:57:22 UTC  CROP  P20 P20_c01.jpg scan_box=1108,1228,1316,1339 size=700x374
2026-12-02 15:57:22 UTC  CROP  P21 P21_c01.jpg scan_box=607,1649,884,1773 size=700x313
2026-12-02 15:57:23 UTC  CROP  P21 P21_c02.jpg scan_box=894,1631,1109,1750 size=700x387
2026-12-02 15:57:23 UTC  CROP  P23 P23_c01.jpg scan_box=1206,1705,1538,1780 size=700x158
2026-12-02 15:57:23 UTC  CROP  P25 P25_c01.jpg scan_box=1172,1771,1421,1854 size=700x233
2026-12-02 15:57:23 UTC  CROP  P27 P27_c01.jpg scan_box=1242,2192,1429,2276 size=700x314
2026-12-02 15:57:23 UTC  CROP  P29 P29_c01.jpg scan_box=1128,2224,1314,2341 size=700x440
2026-12-02 15:58:43 UTC  READINGS  places=13 letters=13 seen_sha256=bb6ee1bb457d598ad33d1e59a836d41ed8832a5eceb5d30d31a6e6468890a8d0
2026-12-02 16:00:44 UTC  CROP  X01 X01_c01.jpg scan_box=1350,1144,1442,1213 size=700x525 on=G03
2026-12-02 16:00:44 UTC  CROP  X02 X02_c01.jpg scan_box=606,1491,693,1577 size=700x692 on=G04
2026-12-02 16:00:44 UTC  CROP  X03 X03_c01.jpg scan_box=866,1738,962,1804 size=700x481 on=G04
2026-12-02 16:00:44 UTC  CROP  X04 X04_c01.jpg scan_box=437,1927,539,2006 size=700x542 on=G04
2026-12-02 16:00:45 UTC  CROP  X05 X05_c01.jpg scan_box=1133,2051,1241,2116 size=700x421 on=G05
2026-12-02 16:00:45 UTC  CROP  X06 X06_c01.jpg scan_box=968,1871,1201,1963 size=700x276 on=G04
2026-12-02 16:02:03 UTC  APPLY  places=13 changed=17 page_sha256=4fb846711ca2a1afd404b20e1449b7a331344880825cd579ed5d95a3bd92d216 answers_sha256=4eead5a0de0b6e7979d07ee06c96cfed15ae4f21513d135c6c5483694145448e unknown_commands=0
2026-12-02 16:02:03 UTC  DONE  all conditions hold
```
