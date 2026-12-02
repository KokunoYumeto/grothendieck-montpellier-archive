# How the run worked: Q64_07_64_042

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_07_64_042

Page: cote 64, scan 42. Written by tools/done.py from out/progress.log, 2026-12-02 13:10:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:33:25 UTC  PLACES  places=17 pictures=6 his=0 placed_by_map=26
2026-12-02 12:35:13 UTC  CROP  P02 P02_c01.jpg scan_box=794,89,882,182 size=662x700
2026-12-02 12:35:13 UTC  CROP  P06 P06_c01.jpg scan_box=409,233,750,375 size=700x291
2026-12-02 12:35:13 UTC  CROP  P06 P06_c02.jpg scan_box=1072,236,1459,346 size=700x199
2026-12-02 12:35:13 UTC  CROP  P07 P07_c01.jpg scan_box=218,338,496,424 size=700x217
2026-12-02 12:35:14 UTC  CROP  P08 P08_c01.jpg scan_box=1093,323,1289,413 size=700x321
2026-12-02 12:35:14 UTC  CROP  P09 P09_c01.jpg scan_box=568,501,931,597 size=700x185
2026-12-02 12:35:14 UTC  CROP  P10 P10_c01.jpg scan_box=990,484,1341,667 size=700x365
2026-12-02 12:35:14 UTC  CROP  P11 P11_c01.jpg scan_box=1086,656,1430,773 size=700x238
2026-12-02 12:35:14 UTC  CROP  P12 P12_c01.jpg scan_box=1452,664,1659,727 size=700x213
2026-12-02 12:35:14 UTC  CROP  P13 P13_c01.jpg scan_box=995,729,1321,815 size=700x185
2026-12-02 12:35:15 UTC  CROP  P14 P14_c01.jpg scan_box=451,839,828,938 size=700x184
2026-12-02 12:35:15 UTC  CROP  P16 P16_c01.jpg scan_box=941,956,1263,1124 size=700x365
2026-12-02 12:35:15 UTC  CROP  P17 P17_c01.jpg scan_box=1269,1119,1626,1221 size=700x200
2026-12-02 12:35:15 UTC  CROP  P19 P19_c01.jpg scan_box=1492,1241,1587,1318 size=700x567
2026-12-02 12:35:15 UTC  CROP  P24 P24_c01.jpg scan_box=471,1994,672,2080 size=700x300
2026-12-02 12:35:15 UTC  CROP  P26 P26_c01.jpg scan_box=515,2243,888,2348 size=700x197
2026-12-02 12:35:15 UTC  CROP  P26 P26_c02.jpg scan_box=890,2241,1211,2347 size=700x231
2026-12-02 12:35:16 UTC  CROP  P29 P29_c01.jpg scan_box=15,35,120,124 size=700x593 on=page.jpg
2026-12-02 12:35:16 UTC  CROP  P30 P30_c01.jpg scan_box=39,2242,427,2349 size=700x193 on=G06
2026-12-02 12:35:16 UTC  CROP  X01 X01_c01.jpg scan_box=610,1699,970,1798 size=700x192 on=G04
2026-12-02 12:36:22 UTC  READINGS  places=17 letters=33 seen_sha256=5938dd6a7b3d063034c4dd9630a178c7ef2b1781567b33d5caeafc1c1568886b
2026-12-02 12:37:55 UTC  CROP  P29 P29_c02.jpg scan_box=142,1959,260,2094 size=612x700 on=G05
2026-12-02 12:37:56 UTC  CROP  P06 P06_c03.jpg scan_box=1082,241,1289,315 size=700x250
2026-12-02 12:37:56 UTC  CROP  X02 X02_c01.jpg scan_box=1454,2260,1599,2333 size=700x352 on=G06
2026-12-02 12:39:34 UTC  CROP  X01 X01_c02.jpg scan_box=377,1911,620,1967 size=700x161 on=G05
2026-12-02 12:41:57 UTC  APPLY  places=17 changed=8 page_sha256=20a28ef5aa394ce5cf4fd531b2d3bc4a56b79441ce5eed91a28b246ed5425e60 answers_sha256=e8e93ff431b6a9308196dbd175091613df1a6f9ba5da548814c52a3da1e27889 unknown_commands=0
2026-12-02 12:41:57 UTC  DONE  all conditions hold
2026-12-02 13:10:12 UTC  DONE  all conditions hold
```
