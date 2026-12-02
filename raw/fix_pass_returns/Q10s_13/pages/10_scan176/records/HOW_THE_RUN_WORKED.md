# How the run worked: Q10s_13_10_176

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q10s_13_10_176

Page: cote 10, scan 176. Written by tools/done.py from out/progress.log, 2026-12-02 16:03:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 30 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

30 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 20 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 7 |
| SENSE | 4 |
| SKELETON | 5 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 18 |
| low | 1 |
| medium | 11 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 24 |
| changed, without a close-up | 2 |
| kept, on a close-up | 3 |
| kept, without a close-up | 1 |

Changed without a close-up: P11 (none (G01 x1.00)), P30 (none (G04 x1.00)).

## The log

```
2026-12-02 15:35:14 UTC  PLACES  places=30 pictures=6 his=0 placed_by_map=43
2026-12-02 15:37:05 UTC  CROP  P01 P01_c01.jpg scan_box=361,43,644,131 size=700x218
2026-12-02 15:37:05 UTC  CROP  P02 P02_c01.jpg scan_box=1065,57,1484,159 size=700x170
2026-12-02 15:37:05 UTC  CROP  P03 P03_c01.jpg scan_box=374,163,732,219 size=700x109
2026-12-02 15:37:05 UTC  CROP  P09 P09_c01.jpg scan_box=1140,369,1502,442 size=700x141
2026-12-02 15:37:05 UTC  CROP  P10 P10_c01.jpg scan_box=1503,360,1605,467 size=667x700
2026-12-02 15:37:05 UTC  CROP  P13 P13_c01.jpg scan_box=1257,482,1498,557 size=700x218
2026-12-02 15:37:06 UTC  CROP  P14 P14_c01.jpg scan_box=446,545,516,662 size=419x700
2026-12-02 15:37:06 UTC  CROP  P16 P16_c01.jpg scan_box=1142,547,1298,621 size=700x332
2026-12-02 15:37:06 UTC  CROP  P17 P17_c01.jpg scan_box=1390,635,1618,726 size=700x279
2026-12-02 15:37:06 UTC  CROP  P19 P19_c01.jpg scan_box=1113,719,1210,811 size=700x664
2026-12-02 15:37:06 UTC  CROP  P20 P20_c01.jpg scan_box=1247,725,1571,803 size=700x169
2026-12-02 15:37:06 UTC  CROP  P21 P21_c01.jpg scan_box=935,801,1283,849 size=700x97
2026-12-02 15:37:07 UTC  CROP  P22 P22_c01.jpg scan_box=1307,792,1521,853 size=700x200
2026-12-02 15:37:07 UTC  CROP  P23 P23_c01.jpg scan_box=502,986,877,1043 size=700x106
2026-12-02 15:37:07 UTC  CROP  P25 P25_c01.jpg scan_box=1505,970,1597,1032 size=700x472
2026-12-02 15:37:07 UTC  CROP  P26 P26_c01.jpg scan_box=917,1056,1252,1127 size=700x148
2026-12-02 15:37:07 UTC  CROP  P27 P27_c01.jpg scan_box=1404,1058,1643,1136 size=700x228
2026-12-02 15:37:08 UTC  CROP  P31 P31_c01.jpg scan_box=1418,1227,1670,1312 size=700x236
2026-12-02 15:37:08 UTC  CROP  P32 P32_c01.jpg scan_box=928,1306,1274,1400 size=700x190
2026-12-02 15:37:08 UTC  CROP  P34 P34_c01.jpg scan_box=1365,1486,1518,1590 size=700x476
2026-12-02 15:37:08 UTC  CROP  P39 P39_c01.jpg scan_box=1163,1819,1432,1905 size=700x224
2026-12-02 15:37:08 UTC  CROP  P41 P41_c01.jpg scan_box=893,2064,1013,2129 size=700x379
2026-12-02 15:37:08 UTC  CROP  P42 P42_c01.jpg scan_box=1111,2065,1313,2126 size=700x211
2026-12-02 15:37:09 UTC  CROP  P43 P43_c01.jpg scan_box=1353,2058,1649,2130 size=700x170
2026-12-02 15:38:20 UTC  CROP  P13 P13_c02.jpg scan_box=1364,481,1590,552 size=700x220
2026-12-02 15:38:20 UTC  CROP  P06 P06_c01.jpg scan_box=1560,232,1674,304 size=700x442
2026-12-02 15:38:20 UTC  CROP  P04 P04_c01.jpg scan_box=748,159,904,217 size=700x260
2026-12-02 15:38:20 UTC  CROP  P05 P05_c01.jpg scan_box=1319,230,1438,286 size=700x329
2026-12-02 15:39:06 UTC  READINGS  places=30 letters=34 seen_sha256=519e282a485f9ee8d8696794602969f7bdf247aab470dcc0a7a3aca978265066
2026-12-02 15:40:27 UTC  CROP  P32 P32_c02.jpg scan_box=1151,1317,1235,1392 size=700x625
2026-12-02 15:42:38 UTC  APPLY  places=30 changed=26 page_sha256=816d75726c85575278febcaba2a2a98f23754824a481baa297ae828320f158b8 answers_sha256=28ef8019ff2720ae8b329edd1a44eacc24534c2cf8295b17021c5534e4aa61ab unknown_commands=0
2026-12-02 15:42:38 UTC  DONE  all conditions hold
2026-12-02 16:03:41 UTC  DONE  all conditions hold
```
