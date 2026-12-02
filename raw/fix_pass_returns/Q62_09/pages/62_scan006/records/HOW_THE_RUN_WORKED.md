# How the run worked: Q62_09_62_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q62_09_62_006

Page: cote 62, scan 6. Written by tools/done.py from out/progress.log, 2026-12-02 13:05:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 3 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 3 |
| SKELETON | 5 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 11 |
| low | 4 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| changed, without a close-up | 1 |
| kept, on a close-up | 15 |

Changed without a close-up: X01 (none (G01 x0.97)).

## The log

```
2026-12-02 12:53:50 UTC  PLACES  places=21 pictures=6 his=0 placed_by_map=31
2026-12-02 12:55:37 UTC  CROP  P01 P01_c01.jpg scan_box=953,65,1091,137 size=700x365
2026-12-02 12:55:38 UTC  CROP  P05 P05_c01.jpg scan_box=565,488,774,572 size=700x281
2026-12-02 12:55:38 UTC  CROP  P07 P07_c01.jpg scan_box=685,569,817,633 size=700x339
2026-12-02 12:55:38 UTC  CROP  P08 P08_c01.jpg scan_box=311,652,644,753 size=700x212
2026-12-02 12:55:38 UTC  CROP  P09 P09_c01.jpg scan_box=625,657,984,752 size=700x185
2026-12-02 12:55:39 UTC  CROP  P10 P10_c01.jpg scan_box=683,596,1053,667 size=700x134
2026-12-02 12:55:39 UTC  CROP  P10 P10_c02.jpg scan_box=1013,592,1375,666 size=700x143
2026-12-02 12:55:39 UTC  CROP  P10 P10_c03.jpg scan_box=425,752,949,839 size=700x116
2026-12-02 12:55:40 UTC  CROP  P11 P11_c01.jpg scan_box=685,786,1114,852 size=700x108
2026-12-02 12:55:40 UTC  CROP  P11 P11_c02.jpg scan_box=1195,743,1446,844 size=700x282
2026-12-02 12:55:40 UTC  CROP  P12 P12_c01.jpg scan_box=317,822,595,916 size=700x237
2026-12-02 12:55:40 UTC  CROP  P14 P14_c01.jpg scan_box=842,833,1016,889 size=700x225
2026-12-02 12:55:41 UTC  CROP  P17 P17_c01.jpg scan_box=1155,1277,1599,1387 size=700x173
2026-12-02 12:55:41 UTC  CROP  P18 P18_c01.jpg scan_box=527,1402,1032,1491 size=700x123
2026-12-02 12:55:41 UTC  CROP  P19 P19_c01.jpg scan_box=1088,1402,1188,1472 size=700x490
2026-12-02 12:55:41 UTC  CROP  P20 P20_c01.jpg scan_box=359,1514,574,1599 size=700x277
2026-12-02 12:55:41 UTC  CROP  P21 P21_c01.jpg scan_box=863,1614,1081,1685 size=700x228 on=G06
2026-12-02 12:55:42 UTC  CROP  P22 P22_c01.jpg scan_box=1258,1658,1439,1730 size=700x278
2026-12-02 12:55:42 UTC  CROP  P24 P24_c01.jpg scan_box=750,1744,852,1813 size=700x474
2026-12-02 12:55:42 UTC  CROP  P26 P26_c01.jpg scan_box=377,1857,620,1936 size=700x228
2026-12-02 12:55:42 UTC  CROP  P27 P27_c01.jpg scan_box=887,1851,1005,1922 size=700x421
2026-12-02 12:55:43 UTC  CROP  P29 P29_c01.jpg scan_box=693,1928,1234,2000 size=700x93
2026-12-02 12:55:43 UTC  CROP  P29 P29_c02.jpg scan_box=1299,1891,1488,1980 size=700x330
2026-12-02 12:55:43 UTC  CROP  P30 P30_c01.jpg scan_box=1292,1980,1463,2052 size=700x295
2026-12-02 12:55:43 UTC  CROP  P31 P31_c01.jpg scan_box=823,2044,1411,2116 size=700x86
2026-12-02 12:57:12 UTC  CROP  P17 P17_c02.jpg scan_box=1161,1283,1276,1373 size=700x548
2026-12-02 12:58:22 UTC  READINGS  places=21 letters=40 seen_sha256=55774dfd33d71d5e90fd18325c66931d61d4034f9efb68799c2cf2af1d1e1c35
2026-12-02 13:03:09 UTC  APPLY  places=21 changed=7 page_sha256=5263a64dae7370b3cc6d155b697ef267238e1aa11fc6de1504720db0e12f0ccb answers_sha256=df9faa17d6f1aab828eb3e15cbe757bd96d325ca508b0c94930070adcc7a2747 unknown_commands=0
2026-12-02 13:03:09 UTC  DONE  all conditions hold
2026-12-02 13:05:52 UTC  DONE  all conditions hold
```
