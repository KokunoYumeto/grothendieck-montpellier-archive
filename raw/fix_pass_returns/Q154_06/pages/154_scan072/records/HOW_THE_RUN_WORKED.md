# How the run worked: Q154_06_154_072

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q154_06_154_072

Page: cote 154, scan 72. Written by tools/done.py from out/progress.log, 2026-12-02 12:11:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 7 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| SENSE | 4 |
| SKELETON | 10 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 15 |
| low | 3 |
| medium | 8 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:31:40 UTC  PLACES  places=26 pictures=5 his=0 placed_by_map=32
2026-12-02 11:33:16 UTC  CROP  P02 P02_c01.jpg scan_box=991,472,1311,553 size=700x177
2026-12-02 11:33:17 UTC  CROP  P06 P06_c01.jpg scan_box=542,1017,751,1106 size=700x298 on=G03
2026-12-02 11:33:17 UTC  CROP  P07 P07_c01.jpg scan_box=321,1062,417,1136 size=700x540 on=G03
2026-12-02 11:33:18 UTC  CROP  P08 P08_c01.jpg scan_box=1415,1124,1573,1218 size=700x416
2026-12-02 11:33:18 UTC  CROP  P08 P08_c02.jpg scan_box=797,1236,962,1345 size=700x462
2026-12-02 11:33:19 UTC  CROP  P09 P09_c01.jpg scan_box=771,1234,1554,1384 size=700x134
2026-12-02 11:33:19 UTC  CROP  P09 P09_c02.jpg scan_box=185,1301,1076,1407 size=700x83
2026-12-02 11:33:19 UTC  CROP  P10 P10_c01.jpg scan_box=835,1398,1131,1488 size=700x213
2026-12-02 11:33:20 UTC  CROP  P11 P11_c01.jpg scan_box=1316,1372,1612,1478 size=700x251
2026-12-02 11:33:20 UTC  CROP  P13 P13_c01.jpg scan_box=1304,1528,1602,1637 size=700x256
2026-12-02 11:33:21 UTC  CROP  P14 P14_c01.jpg scan_box=957,1647,1222,1746 size=700x262
2026-12-02 11:33:21 UTC  CROP  P15 P15_c01.jpg scan_box=1237,1645,1587,1754 size=700x218
2026-12-02 11:33:21 UTC  CROP  P16 P16_c01.jpg scan_box=462,1763,719,1869 size=700x289
2026-12-02 11:33:22 UTC  CROP  P17 P17_c01.jpg scan_box=1279,1726,1602,1855 size=700x280 on=G05
2026-12-02 11:33:22 UTC  CROP  P18 P18_c01.jpg scan_box=412,1895,724,2007 size=700x251 on=G05
2026-12-02 11:33:23 UTC  CROP  P19 P19_c01.jpg scan_box=1002,1998,1391,2099 size=700x182 on=G05
2026-12-02 11:34:14 UTC  CROP  P20 P20_c01.jpg scan_box=2572,825,2787,912 size=700x283 on=G02
2026-12-02 11:34:15 UTC  CROP  P21 P21_c01.jpg scan_box=2260,984,2732,1100 size=700x172 on=G03
2026-12-02 11:34:15 UTC  CROP  P27 P27_c01.jpg scan_box=1706,1637,2050,1730 size=700x189
2026-12-02 11:34:15 UTC  CROP  P29 P29_c01.jpg scan_box=1944,1962,2216,2055 size=700x239
2026-12-02 11:34:16 UTC  CROP  P30 P30_c01.jpg scan_box=1678,2042,2108,2144 size=700x166
2026-12-02 11:34:16 UTC  CROP  P31 P31_c01.jpg scan_box=1692,2099,2170,2183 size=700x123
2026-12-02 11:34:17 UTC  CROP  P32 P32_c01.jpg scan_box=1688,2131,2565,2212 size=700x65
2026-12-02 11:34:17 UTC  CROP  P33 P33_c01.jpg scan_box=2601,2126,2762,2212 size=700x374
2026-12-02 11:34:17 UTC  CROP  P34 P34_c01.jpg scan_box=1753,129,2039,363 size=700x573 on=page.jpg
2026-12-02 11:34:18 UTC  CROP  P34 P34_c02.jpg scan_box=1613,498,2033,664 size=700x277 on=page.jpg
2026-12-02 11:34:18 UTC  CROP  P35 P35_c01.jpg scan_box=1903,687,2015,765 size=700x488 on=G02
2026-12-02 11:34:19 UTC  CROP  P37 P37_c01.jpg scan_box=1905,822,2001,888 size=700x481 on=G02
2026-12-02 11:34:19 UTC  CROP  P39 P39_c01.jpg scan_box=1869,1072,2020,1181 size=700x505 on=G03
2026-12-02 11:35:15 UTC  CROP  P32 P32_c02.jpg scan_box=2176,2121,2610,2211 size=700x145
2026-12-02 11:36:26 UTC  READINGS  places=26 letters=49 seen_sha256=32ae5240b3b564e9439d9998c2a1043b9d7bd35f8d9b3849851565af95654b04
2026-12-02 11:39:15 UTC  CROP  X01 X01_c01.jpg scan_box=960,1220,1547,1322 size=700x122 on=G03
2026-12-02 11:41:37 UTC  APPLY  places=26 changed=15 page_sha256=b78d5602f81c41d7583b29067354d4ff549a374cddeedd4078f91006e0347413 answers_sha256=3c4ed68e8cab6f7864c9b4da988dec362194927d6b336482e5a9b64167e2d3ad unknown_commands=0
2026-12-02 11:41:38 UTC  DONE  all conditions hold
2026-12-02 12:11:14 UTC  DONE  all conditions hold
```
