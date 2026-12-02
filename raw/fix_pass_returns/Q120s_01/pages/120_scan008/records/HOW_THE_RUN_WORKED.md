# How the run worked: Q120s_01_120_008

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q120s_01_120_008

Page: cote 120, scan 8. Written by tools/done.py from out/progress.log, 2026-12-02 16:38:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| PAGE | 2 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 1 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:59:25 UTC  PLACES  places=7 pictures=6 his=0 placed_by_map=11
2026-12-02 16:02:20 UTC  CROP  P02 P02_c01.jpg scan_box=1281,299,1624,421 size=700x249
2026-12-02 16:02:20 UTC  CROP  P06 P06_c01.jpg scan_box=927,605,1678,704 size=700x92
2026-12-02 16:02:21 UTC  CROP  P09 P09_c01.jpg scan_box=718,1034,870,1119 size=700x391
2026-12-02 16:02:21 UTC  CROP  P10 P10_c01.jpg scan_box=1236,1642,1365,1720 size=700x423
2026-12-02 16:02:21 UTC  CROP  P12 P12_c01.jpg scan_box=12,1732,673,2348 size=700x652
2026-12-02 16:02:21 UTC  CROP  P13 P13_c01.jpg scan_box=1239,1745,1660,2142 size=700x660 on=M01
2026-12-02 16:02:21 UTC  CROP  P14 P14_c01.jpg scan_box=1094,2045,1638,2353 size=700x396 on=M01
2026-12-02 16:02:22 UTC  CROP  X01 X01_c01.jpg scan_box=692,1387,1212,1507 size=700x162 on=page.jpg
2026-12-02 16:02:22 UTC  CROP  X02 X02_c01.jpg scan_box=552,1507,1020,1607 size=700x150 on=page.jpg
2026-12-02 16:02:22 UTC  CROP  X03 X03_c01.jpg scan_box=1100,1503,1484,1603 size=700x182 on=page.jpg
2026-12-02 16:04:37 UTC  READINGS  places=7 letters=8 seen_sha256=2d1689ad0248322af5ac809ccc6d9847716f0c22da781c4194c9899c90353e7a
2026-12-02 16:25:45 UTC  CROP  X04 X04_c01.jpg scan_box=712,1155,1100,1267 size=700x202 on=page.jpg
2026-12-02 16:25:45 UTC  CROP  X05 X05_c01.jpg scan_box=354,433,436,511 size=700x666 on=G01
2026-12-02 16:25:45 UTC  CROP  X06 X06_c01.jpg scan_box=230,1672,458,1751 size=700x243 on=M01
2026-12-02 16:26:47 UTC  CROP  X07 X07_c01.jpg scan_box=769,1731,1397,1852 size=700x135 on=M01
2026-12-02 16:28:32 UTC  APPLY  places=7 changed=8 page_sha256=b1f8d622b51ad12131d56b8c32aa2a46fabc15e54b8ed33247da43da6f8ee0ce answers_sha256=67b1a96ddd998983fdbb109c7d7d30e03eb5a9f6cc08a10c609eace8ff2d9860 unknown_commands=0
2026-12-02 16:28:32 UTC  DONE  all conditions hold
2026-12-02 16:38:55 UTC  DONE  all conditions hold
```
