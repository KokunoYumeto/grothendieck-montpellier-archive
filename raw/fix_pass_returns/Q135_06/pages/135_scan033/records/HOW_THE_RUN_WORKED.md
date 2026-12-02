# How the run worked: Q135_06_135_033

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q135_06_135_033

Page: cote 135, scan 33. Written by tools/done.py from out/progress.log, 2026-12-02 09:19:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 6 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 16 |
| low | 4 |
| medium | 4 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 14 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:32:07 UTC  PLACES  places=24 pictures=6 his=0 placed_by_map=25
2026-12-02 08:33:59 UTC  CROP  P01 P01_c01.jpg scan_box=208,207,387,279 size=700x282
2026-12-02 08:34:00 UTC  CROP  P02 P02_c01.jpg scan_box=399,203,509,270 size=700x426
2026-12-02 08:34:00 UTC  CROP  P03 P03_c01.jpg scan_box=919,494,1165,564 size=700x199
2026-12-02 08:34:00 UTC  CROP  P03 P03_c02.jpg scan_box=747,621,934,699 size=700x292
2026-12-02 08:34:00 UTC  CROP  P03 P03_c03.jpg scan_box=729,332,1330,467 size=700x157
2026-12-02 08:34:00 UTC  CROP  P03 P03_c04.jpg scan_box=1178,435,1576,528 size=700x164
2026-12-02 08:34:00 UTC  CROP  P04 P04_c01.jpg scan_box=1422,722,1526,775 size=700x357
2026-12-02 08:34:01 UTC  CROP  P05 P05_c01.jpg scan_box=920,776,1659,843 size=700x63
2026-12-02 08:34:01 UTC  CROP  P06 P06_c01.jpg scan_box=1125,838,1257,908 size=700x371
2026-12-02 08:34:01 UTC  CROP  P08 P08_c01.jpg scan_box=865,963,1239,1080 size=700x219
2026-12-02 08:34:01 UTC  CROP  P08 P08_c02.jpg scan_box=1001,1212,1603,1390 size=700x207
2026-12-02 08:34:01 UTC  CROP  P09 P09_c01.jpg scan_box=729,1315,916,1374 size=700x221
2026-12-02 08:34:02 UTC  CROP  P10 P10_c01.jpg scan_box=582,1365,684,1411 size=700x316
2026-12-02 08:34:02 UTC  CROP  P11 P11_c01.jpg scan_box=807,1353,875,1420 size=700x690
2026-12-02 08:34:02 UTC  CROP  P12 P12_c01.jpg scan_box=195,1398,666,1481 size=700x123
2026-12-02 08:34:02 UTC  CROP  P13 P13_c01.jpg scan_box=256,1474,747,1575 size=700x144
2026-12-02 08:34:02 UTC  CROP  P14 P14_c01.jpg scan_box=243,1571,653,1642 size=700x121
2026-12-02 08:34:02 UTC  CROP  P15 P15_c01.jpg scan_box=297,1636,599,1731 size=700x220
2026-12-02 08:34:03 UTC  CROP  P16 P16_c01.jpg scan_box=302,1763,482,1876 size=700x439
2026-12-02 08:34:03 UTC  CROP  P16 P16_c02.jpg scan_box=327,1959,514,2035 size=700x284
2026-12-02 08:34:03 UTC  CROP  P17 P17_c01.jpg scan_box=1021,1744,1432,1848 size=700x177
2026-12-02 08:34:03 UTC  CROP  P18 P18_c01.jpg scan_box=1048,1877,1598,1963 size=700x109
2026-12-02 08:34:03 UTC  CROP  P19 P19_c01.jpg scan_box=990,1987,1280,2046 size=700x142
2026-12-02 08:34:03 UTC  CROP  P20 P20_c01.jpg scan_box=882,2032,1339,2141 size=700x167
2026-12-02 08:34:04 UTC  CROP  P21 P21_c01.jpg scan_box=1333,2050,1404,2122 size=690x700
2026-12-02 08:34:04 UTC  CROP  P22 P22_c01.jpg scan_box=1399,2030,1674,2129 size=700x252
2026-12-02 08:34:04 UTC  CROP  P23 P23_c01.jpg scan_box=930,2153,1325,2245 size=700x163
2026-12-02 08:34:04 UTC  CROP  P24 P24_c01.jpg scan_box=1379,2154,1671,2240 size=700x206
2026-12-02 08:34:04 UTC  CROP  P25 P25_c01.jpg scan_box=1030,2228,1611,2323 size=700x114
2026-12-02 08:34:46 UTC  CROP  P03 P03_c05.jpg scan_box=1235,388,1636,453 size=700x113
2026-12-02 08:34:47 UTC  CROP  P05 P05_c02.jpg scan_box=922,775,1261,838 size=700x130
2026-12-02 08:34:47 UTC  CROP  P05 P05_c03.jpg scan_box=1248,775,1658,847 size=700x123
2026-12-02 08:35:42 UTC  READINGS  places=24 letters=47 seen_sha256=c0fafe8e72a7413252fc17c65a3c33a0ad860605442f5a9cd8f5e94f2293bb22
2026-12-02 08:36:52 UTC  CROP  P04 P04_c02.jpg scan_box=1200,707,1528,787 size=700x171
2026-12-02 08:36:52 UTC  CROP  P09 P09_c02.jpg scan_box=574,1307,922,1377 size=700x141
2026-12-02 08:40:23 UTC  APPLY  places=24 changed=10 page_sha256=012f3dc2513f2dee5674d442a7d07be22d3515638dc608ee2290d1cdea461186 answers_sha256=01abe14576fec1b4a7480cbdc99e4a091eb2b15587a6d1ac1e1802fcf8167336 unknown_commands=0
2026-12-02 08:40:23 UTC  DONE  all conditions hold
2026-12-02 09:19:15 UTC  APPLY  places=24 changed=11 page_sha256=0dd53cb11a7e32492374168b35991e677c528e09e86b1598e2ca221ba53b91dd answers_sha256=51dbcab85a485ecd29ec9cf9143ff47f1abf97bde604641c4fbee1c2bbf78325 unknown_commands=0
2026-12-02 09:19:16 UTC  DONE  all conditions hold
2026-12-02 09:19:41 UTC  DONE  all conditions hold
```
