# How the run worked: Q91_02_91_012

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_02_91_012

Page: cote 91, scan 12. Written by tools/done.py from out/progress.log, 2026-12-02 13:08:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 7 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 7 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:49:33 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=34
2026-12-02 11:51:20 UTC  CROP  P04 P04_c01.jpg scan_box=263,566,717,648 size=700x126
2026-12-02 11:51:20 UTC  CROP  P05 P05_c01.jpg scan_box=1009,679,1170,740 size=700x265
2026-12-02 11:51:20 UTC  CROP  P09 P09_c01.jpg scan_box=547,958,683,1041 size=700x427
2026-12-02 11:51:21 UTC  CROP  P13 P13_c01.jpg scan_box=900,1054,1087,1157 size=700x386
2026-12-02 11:51:21 UTC  CROP  P15 P15_c01.jpg scan_box=1134,1218,1366,1290 size=700x217
2026-12-02 11:51:21 UTC  CROP  P18 P18_c01.jpg scan_box=987,1331,1199,1418 size=700x287
2026-12-02 11:51:21 UTC  CROP  P21 P21_c01.jpg scan_box=1487,1431,1611,1513 size=700x463
2026-12-02 11:51:21 UTC  CROP  P23 P23_c01.jpg scan_box=420,1761,1115,1897 size=700x137
2026-12-02 11:51:22 UTC  CROP  P25 P25_c01.jpg scan_box=1115,1797,1639,1871 size=700x99
2026-12-02 11:51:22 UTC  CROP  P28 P28_c01.jpg scan_box=567,1978,1133,2031 size=700x66
2026-12-02 11:51:22 UTC  CROP  P31 P31_c01.jpg scan_box=1409,1949,1599,2013 size=700x236
2026-12-02 11:51:22 UTC  CROP  P32 P32_c01.jpg scan_box=372,2042,665,2123 size=700x194
2026-12-02 11:51:22 UTC  CROP  P35 P35_c01.jpg scan_box=19,888,387,1268 size=678x700 on=page.jpg
2026-12-02 11:51:22 UTC  CROP  P35 P35_c02.jpg scan_box=19,1206,376,1655 size=557x700 on=page.jpg
2026-12-02 11:53:28 UTC  READINGS  places=14 letters=25 seen_sha256=6e59a9f59c376f95da414cfa46aaea0ac18ce8632e08b68307a62ed16a7aa7be
2026-12-02 11:57:02 UTC  CROP  P04 P04_c02.jpg scan_box=1306,485,1527,557 size=700x228
2026-12-02 11:57:02 UTC  CROP  P31 P31_c02.jpg scan_box=1436,1872,1634,1941 size=700x244
2026-12-02 11:57:03 UTC  CROP  X01 X01_c01.jpg scan_box=996,572,1119,653 size=700x461 on=G02
2026-12-02 11:59:59 UTC  APPLY  places=14 changed=6 page_sha256=fc6de65ab048fc1d0604436dff8b99a354216421db4196389ca52d64d97cb65e answers_sha256=f191fd751c836620f49e9ca82bd222cd6eb1a3f003e40aa59816f9ffbc83c01a unknown_commands=0
2026-12-02 11:59:59 UTC  DONE  all conditions hold
2026-12-02 13:08:45 UTC  DONE  all conditions hold
```
