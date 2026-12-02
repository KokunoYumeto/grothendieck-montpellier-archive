# How the run worked: Q19_10_19_059

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_10_19_059

Page: cote 19, scan 59. Written by tools/done.py from out/progress.log, 2026-12-02 13:44:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:28:45 UTC  PLACES  places=14 pictures=6 his=0 placed_by_map=27
2026-12-02 13:31:26 UTC  CROP  P01 P01_c01.jpg scan_box=781,61,879,314 size=271x700
2026-12-02 13:31:26 UTC  CROP  P01 P01_c02.jpg scan_box=988,75,1078,293 size=289x700
2026-12-02 13:31:27 UTC  CROP  P04 P04_c01.jpg scan_box=384,359,714,443 size=700x178
2026-12-02 13:31:27 UTC  CROP  P04 P04_c02.jpg scan_box=319,581,512,669 size=700x319
2026-12-02 13:31:27 UTC  CROP  P05 P05_c01.jpg scan_box=977,437,1338,596 size=700x308
2026-12-02 13:31:27 UTC  CROP  P07 P07_c01.jpg scan_box=413,838,541,1008 size=527x700
2026-12-02 13:31:27 UTC  CROP  P07 P07_c02.jpg scan_box=773,829,908,996 size=566x700
2026-12-02 13:31:27 UTC  CROP  P08 P08_c01.jpg scan_box=1213,822,1403,949 size=700x468
2026-12-02 13:31:28 UTC  CROP  P08 P08_c02.jpg scan_box=1219,987,1411,1116 size=700x470
2026-12-02 13:31:28 UTC  CROP  P15 P15_c01.jpg scan_box=663,1416,993,1501 size=700x180
2026-12-02 13:31:28 UTC  CROP  P17 P17_c01.jpg scan_box=700,1520,986,1596 size=700x186
2026-12-02 13:31:28 UTC  CROP  P19 P19_c01.jpg scan_box=1139,1478,1649,1575 size=700x133
2026-12-02 13:31:28 UTC  CROP  P20 P20_c01.jpg scan_box=19,1621,210,1768 size=700x539 on=G05
2026-12-02 13:31:28 UTC  CROP  P21 P21_c01.jpg scan_box=546,1719,695,1799 size=700x376
2026-12-02 13:31:29 UTC  CROP  P21 P21_c02.jpg scan_box=933,1715,1225,1794 size=700x189
2026-12-02 13:31:29 UTC  CROP  P22 P22_c01.jpg scan_box=731,1759,989,1839 size=700x217
2026-12-02 13:31:29 UTC  CROP  P23 P23_c01.jpg scan_box=1392,1620,1657,1736 size=700x306 on=G05
2026-12-02 13:31:29 UTC  CROP  P23 P23_c02.jpg scan_box=1425,1742,1635,1812 size=700x233 on=G05
2026-12-02 13:31:29 UTC  CROP  P27 P27_c01.jpg scan_box=1397,1870,1638,1961 size=700x264
2026-12-02 13:31:29 UTC  CROP  P27 P27_c02.jpg scan_box=1400,1963,1627,2017 size=700x167
2026-12-02 13:31:29 UTC  CROP  P28 P28_c01.jpg scan_box=22,1998,319,2120 size=700x288 on=G05
2026-12-02 13:33:19 UTC  CROP  P20 P20_c02.jpg scan_box=94,1692,217,1743 size=700x290 on=G05
2026-12-02 13:33:19 UTC  CROP  P28 P28_c02.jpg scan_box=224,2050,308,2096 size=700x383 on=G05
2026-12-02 13:34:16 UTC  READINGS  places=14 letters=28 seen_sha256=23887808fb6667735256d846273b909875c9a50175a6c68e04f499826be008d8
2026-12-02 13:36:54 UTC  CROP  P27 P27_c03.jpg scan_box=1479,1869,1557,1915 size=700x413
2026-12-02 13:40:17 UTC  APPLY  places=14 changed=3 page_sha256=639ec94ced79922b5e1cccb561126e9ce7752ecb1a3cea94494e4c81a112f8d9 answers_sha256=3db2ae680f958198ce6842206aa6fda9156e7c2fd3dc7f8e0012f681404cdc7a unknown_commands=0
2026-12-02 13:40:17 UTC  DONE  all conditions hold
2026-12-02 13:44:02 UTC  DONE  all conditions hold
```
