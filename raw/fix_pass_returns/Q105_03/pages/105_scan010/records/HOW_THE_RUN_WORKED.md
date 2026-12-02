# How the run worked: Q105_03_105_010

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q105_03_105_010

Page: cote 105, scan 10. Written by tools/done.py from out/progress.log, 2026-12-02 12:06:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 30 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

30 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 8 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 12 |
| SENSE | 1 |
| SKELETON | 7 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 17 |
| low | 3 |
| medium | 10 |

Flags (out/flags.tsv): 5.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 22 |
| changed, without a close-up | 1 |
| kept, on a close-up | 6 |
| kept, without a close-up | 1 |

Changed without a close-up: P14 (none (G02 x0.68)).

## The log

```
2026-12-02 11:50:37 UTC  PLACES  places=30 pictures=7 his=0 placed_by_map=41
2026-12-02 11:53:12 UTC  CROP  P01 P01_c01.jpg scan_box=1152,104,1304,183 size=700x364
2026-12-02 11:53:12 UTC  CROP  P03 P03_c01.jpg scan_box=1001,187,1331,268 size=700x172
2026-12-02 11:53:12 UTC  CROP  P04 P04_c01.jpg scan_box=352,280,476,368 size=700x497
2026-12-02 11:53:13 UTC  CROP  P08 P08_c01.jpg scan_box=603,442,790,533 size=700x341
2026-12-02 11:53:13 UTC  CROP  P09 P09_c01.jpg scan_box=188,519,482,604 size=700x202
2026-12-02 11:53:13 UTC  CROP  P10 P10_c01.jpg scan_box=1466,485,1728,586 size=700x270
2026-12-02 11:53:13 UTC  CROP  P11 P11_c01.jpg scan_box=437,629,795,722 size=700x182
2026-12-02 11:53:14 UTC  CROP  P13 P13_c01.jpg scan_box=219,951,689,1040 size=700x133
2026-12-02 11:53:14 UTC  CROP  P15 P15_c01.jpg scan_box=342,1019,680,1109 size=700x186
2026-12-02 11:53:14 UTC  CROP  P16 P16_c01.jpg scan_box=1494,956,1775,1072 size=700x289
2026-12-02 11:53:14 UTC  CROP  P17 P17_c01.jpg scan_box=1521,1332,1647,1430 size=700x544
2026-12-02 11:53:14 UTC  CROP  P18 P18_c01.jpg scan_box=1781,1309,2162,1430 size=700x222
2026-12-02 11:53:15 UTC  CROP  P19 P19_c01.jpg scan_box=903,1436,1052,1535 size=700x465
2026-12-02 11:53:15 UTC  CROP  P21 P21_c01.jpg scan_box=1057,1555,1251,1673 size=700x426
2026-12-02 11:53:15 UTC  CROP  P22 P22_c01.jpg scan_box=1363,1555,1496,1664 size=700x574
2026-12-02 11:53:15 UTC  CROP  P24 P24_c01.jpg scan_box=169,1689,531,1846 size=700x304
2026-12-02 11:53:15 UTC  CROP  P24 P24_c02.jpg scan_box=1302,1601,1803,1777 size=700x246
2026-12-02 11:53:16 UTC  CROP  P25 P25_c01.jpg scan_box=350,1920,675,2066 size=700x314
2026-12-02 11:53:16 UTC  CROP  P27 P27_c01.jpg scan_box=772,1912,1313,2093 size=700x234 on=G05
2026-12-02 11:53:16 UTC  CROP  P27 P27_c02.jpg scan_box=1395,1917,1990,2065 size=700x174 on=G05
2026-12-02 11:53:16 UTC  CROP  P28 P28_c01.jpg scan_box=449,2104,787,2215 size=700x230
2026-12-02 11:53:16 UTC  CROP  P29 P29_c01.jpg scan_box=925,2026,1804,2135 size=700x87
2026-12-02 11:53:16 UTC  CROP  P31 P31_c01.jpg scan_box=1277,2159,1728,2338 size=700x278
2026-12-02 11:53:17 UTC  CROP  P32 P32_c01.jpg scan_box=821,2334,1527,2451 size=700x116
2026-12-02 11:53:17 UTC  CROP  P33 P33_c01.jpg scan_box=1095,2382,1662,2548 size=700x205
2026-12-02 11:53:17 UTC  CROP  P39 P39_c01.jpg scan_box=942,2833,1084,2921 size=700x434
2026-12-02 11:53:17 UTC  CROP  P40 P40_c01.jpg scan_box=1455,2816,1692,2886 size=700x207
2026-12-02 11:53:17 UTC  CROP  P41 P41_c01.jpg scan_box=1597,2864,1783,2933 size=700x260
2026-12-02 11:53:18 UTC  CROP  P42 P42_c01.jpg scan_box=19,2164,357,2593 size=552x700 on=G05
2026-12-02 11:53:18 UTC  CROP  P43 P43_c01.jpg scan_box=65,2537,353,2707 size=700x413 on=G05
2026-12-02 11:55:05 UTC  CROP  P19 P19_c02.jpg scan_box=911,1446,1061,1555 size=700x509
2026-12-02 11:55:05 UTC  CROP  P33 P33_c02.jpg scan_box=705,2411,1060,2574 size=700x321
2026-12-02 11:56:16 UTC  READINGS  places=30 letters=56 seen_sha256=f012d46fa520ce1a91b4b28b641fd1f87e6428bb34d0d90e73515da8ad515fb9
2026-12-02 12:00:12 UTC  CROP  P27 P27_c03.jpg scan_box=1541,1943,1628,2040 size=628x700 on=G05
2026-12-02 12:03:47 UTC  APPLY  places=30 changed=23 page_sha256=5b95c6d73285a42f83a8445eee7e69a4638ac2c0b7db54e72e087f2622553b6b answers_sha256=582afbec3969114c26e49151f5d2812f1d2cc2381436ec8443eec1890a84a524 unknown_commands=0
2026-12-02 12:03:47 UTC  DONE  all conditions hold
2026-12-02 12:06:13 UTC  APPLY  places=30 changed=23 page_sha256=5b95c6d73285a42f83a8445eee7e69a4638ac2c0b7db54e72e087f2622553b6b answers_sha256=582afbec3969114c26e49151f5d2812f1d2cc2381436ec8443eec1890a84a524 unknown_commands=0
2026-12-02 12:06:13 UTC  DONE  all conditions hold
2026-12-02 12:06:14 UTC  DONE  all conditions hold
```
