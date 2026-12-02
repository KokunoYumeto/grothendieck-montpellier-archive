# How the run worked: Q58_09_58_066

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q58_09_58_066

Page: cote 58, scan 66. Written by tools/done.py from out/progress.log, 2026-12-02 09:20:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 4 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 17 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 13 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:49:28 UTC  PLACES  places=23 pictures=4 his=0 placed_by_map=14
2026-12-02 08:51:15 UTC  CROP  P01 P01_c01.jpg scan_box=67,134,356,210 size=700x184
2026-12-02 08:51:15 UTC  CROP  P01 P01_c02.jpg scan_box=651,127,844,222 size=700x345
2026-12-02 08:51:15 UTC  CROP  P01 P01_c03.jpg scan_box=1333,152,1492,273 size=700x533
2026-12-02 08:51:15 UTC  CROP  P02 P02_c01.jpg scan_box=300,205,562,277 size=700x192
2026-12-02 08:51:15 UTC  CROP  P03 P03_c01.jpg scan_box=452,319,607,394 size=700x339
2026-12-02 08:51:15 UTC  CROP  P04 P04_c01.jpg scan_box=1136,541,1355,681 size=700x447
2026-12-02 08:51:16 UTC  CROP  P05 P05_c01.jpg scan_box=1456,602,1675,688 size=700x275
2026-12-02 08:51:16 UTC  CROP  P06 P06_c01.jpg scan_box=935,763,1161,892 size=700x400
2026-12-02 08:51:16 UTC  CROP  P07 P07_c01.jpg scan_box=275,718,435,797 size=700x346 on=G02
2026-12-02 08:51:16 UTC  CROP  P08 P08_c01.jpg scan_box=282,811,376,899 size=700x655 on=G02
2026-12-02 08:51:16 UTC  CROP  P10 P10_c01.jpg scan_box=886,1200,1063,1263 size=700x249
2026-12-02 08:51:16 UTC  CROP  P14 P14_c01.jpg scan_box=976,1454,1226,1528 size=700x207
2026-12-02 08:51:17 UTC  CROP  P15 P15_c01.jpg scan_box=657,1531,1142,1609 size=700x113
2026-12-02 08:51:17 UTC  CROP  P17 P17_c01.jpg scan_box=821,1608,986,1682 size=700x314
2026-12-02 08:51:17 UTC  CROP  P18 P18_c01.jpg scan_box=1244,1618,1455,1702 size=700x279 on=G03
2026-12-02 08:51:17 UTC  CROP  P19 P19_c01.jpg scan_box=426,1932,598,1993 size=700x248
2026-12-02 08:51:17 UTC  CROP  P20 P20_c01.jpg scan_box=1360,1825,1495,1898 size=700x379
2026-12-02 08:51:17 UTC  CROP  P21 P21_c01.jpg scan_box=1455,1870,1590,1935 size=700x337
2026-12-02 08:51:17 UTC  CROP  P22 P22_c01.jpg scan_box=1396,1954,1503,2040 size=700x563
2026-12-02 08:52:39 UTC  CROP  P11 P11_c01.jpg scan_box=244,1164,331,1269 size=580x700 on=G03
2026-12-02 08:52:39 UTC  CROP  P12 P12_c01.jpg scan_box=427,1123,566,1334 size=461x700 on=G02
2026-12-02 08:52:39 UTC  CROP  P13 P13_c01.jpg scan_box=679,1073,756,1168 size=567x700 on=G02
2026-12-02 08:52:39 UTC  CROP  P23 P23_c01.jpg scan_box=79,1302,442,1493 size=700x368 on=G03
2026-12-02 08:52:40 UTC  CROP  P25 P25_c01.jpg scan_box=228,1822,399,1985 size=700x667 on=G04
2026-12-02 08:54:15 UTC  READINGS  places=23 letters=43 seen_sha256=2b9da28632e74b4ba340f936c3eb040c8d3b9c1a50f5299f7a7b759501ebd8e7
2026-12-02 08:55:01 UTC  CROP  P01 P01_c04.jpg scan_box=889,129,1046,254 size=700x557 on=G01
2026-12-02 08:55:01 UTC  CROP  P23 P23_c02.jpg scan_box=307,293,362,339 size=700x585 on=G01
2026-12-02 08:55:01 UTC  CROP  P25 P25_c02.jpg scan_box=831,1256,1268,1346 size=700x144 on=G03
2026-12-02 08:58:15 UTC  CROP  X01 X01_c01.jpg scan_box=109,658,271,808 size=700x648 on=page.jpg
2026-12-02 08:58:15 UTC  CROP  X02 X02_c01.jpg scan_box=185,1299,317,1392 size=700x493 on=G03
2026-12-02 09:01:46 UTC  APPLY  places=23 changed=11 page_sha256=377451fd3f7ae2d66871c765207aa96abeda61c59f2738543029c1aa04963a56 answers_sha256=0250e8cbd34292eb6ed293053315d9b9de49f2579106fe7ad865b4f1e637e1a6 unknown_commands=0
2026-12-02 09:01:46 UTC  DONE  all conditions hold
2026-12-02 09:20:59 UTC  DONE  all conditions hold
```
