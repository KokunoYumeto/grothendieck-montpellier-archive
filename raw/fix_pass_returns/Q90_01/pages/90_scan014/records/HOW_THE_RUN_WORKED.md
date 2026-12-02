# How the run worked: Q90_01_90_014

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q90_01_90_014

Page: cote 90, scan 14. Written by tools/done.py from out/progress.log, 2026-12-02 13:22:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 12 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:56:57 UTC  PLACES  places=16 pictures=4 his=0 placed_by_map=17
2026-12-02 12:58:40 UTC  CROP  P01 P01_c01.jpg scan_box=349,366,618,458 size=700x239
2026-12-02 12:58:40 UTC  CROP  P02 P02_c01.jpg scan_box=367,756,742,866 size=700x205
2026-12-02 12:58:41 UTC  CROP  P02 P02_c02.jpg scan_box=1005,860,1209,932 size=700x247
2026-12-02 12:58:41 UTC  CROP  P03 P03_c01.jpg scan_box=1150,1032,1568,1154 size=700x204
2026-12-02 12:58:41 UTC  CROP  P04 P04_c01.jpg scan_box=742,1191,864,1288 size=700x557
2026-12-02 12:58:41 UTC  CROP  P05 P05_c01.jpg scan_box=1368,1158,1577,1218 size=700x201
2026-12-02 12:58:42 UTC  CROP  P06 P06_c01.jpg scan_box=1097,1351,1402,1431 size=700x184
2026-12-02 12:58:42 UTC  CROP  P07 P07_c01.jpg scan_box=431,1493,510,1577 size=658x700
2026-12-02 12:58:42 UTC  CROP  P08 P08_c01.jpg scan_box=746,1487,1001,1582 size=700x261
2026-12-02 12:58:42 UTC  CROP  P10 P10_c01.jpg scan_box=1061,1552,1499,1634 size=700x131
2026-12-02 12:58:43 UTC  CROP  P11 P11_c01.jpg scan_box=1265,1638,1424,1704 size=700x291
2026-12-02 12:58:43 UTC  CROP  P12 P12_c01.jpg scan_box=1196,1796,1413,1888 size=700x297
2026-12-02 12:58:43 UTC  CROP  P14 P14_c01.jpg scan_box=444,1959,1287,2039 size=700x66
2026-12-02 12:58:43 UTC  CROP  P15 P15_c01.jpg scan_box=898,1999,1151,2046 size=700x130
2026-12-02 12:58:44 UTC  CROP  P16 P16_c01.jpg scan_box=1147,1992,1270,2042 size=700x285
2026-12-02 12:58:44 UTC  CROP  P17 P17_c01.jpg scan_box=1445,1912,1648,2049 size=700x472
2026-12-02 13:00:23 UTC  READINGS  places=16 letters=31 seen_sha256=adc8b3aa994cd1896215c3e0fbb4411bc309886cc38fcc0ed0990a0c80d4ab64
2026-12-02 13:01:29 UTC  CROP  P07 P07_c02.jpg scan_box=530,1486,717,1569 size=700x311
2026-12-02 13:03:41 UTC  APPLY  places=16 changed=2 page_sha256=462d50c819f922dcc7b964f7c89111f3ff98b770cccb80d016c8705771c63486 answers_sha256=5a46fe8d87a7a5b5f59dfc5547ff352de0273bb65614e8760e4afac1961e0adb unknown_commands=0
2026-12-02 13:03:41 UTC  DONE  all conditions hold
2026-12-02 13:22:08 UTC  DONE  all conditions hold
```
