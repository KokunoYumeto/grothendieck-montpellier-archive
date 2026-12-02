# How the run worked: P79_20_79_221

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_20_79_221

Page: cote 79, scan 221. Written by tools/done.py from out/progress.log, 2026-12-02 08:34:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 6 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:19:19 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=27
2026-12-02 08:21:52 UTC  CROP  P01 P01_c01.jpg scan_box=328,58,409,159 size=561x700
2026-12-02 08:21:52 UTC  CROP  P02 P02_c01.jpg scan_box=464,272,542,365 size=587x700
2026-12-02 08:21:52 UTC  CROP  P03 P03_c01.jpg scan_box=808,441,1076,553 size=700x293
2026-12-02 08:21:52 UTC  CROP  P03 P03_c02.jpg scan_box=618,541,760,631 size=700x444
2026-12-02 08:21:53 UTC  CROP  P04 P04_c01.jpg scan_box=1203,592,1517,689 size=700x216
2026-12-02 08:21:53 UTC  CROP  P05 P05_c01.jpg scan_box=597,708,953,858 size=700x295
2026-12-02 08:21:53 UTC  CROP  P06 P06_c01.jpg scan_box=601,816,1168,960 size=700x178
2026-12-02 08:21:53 UTC  CROP  P07 P07_c01.jpg scan_box=787,910,1017,1046 size=700x414
2026-12-02 08:21:53 UTC  CROP  P10 P10_c01.jpg scan_box=1332,992,1415,1082 size=646x700
2026-12-02 08:21:54 UTC  CROP  P17 P17_c01.jpg scan_box=466,1427,923,1551 size=700x190
2026-12-02 08:21:54 UTC  CROP  P18 P18_c01.jpg scan_box=1272,1484,1601,1575 size=700x194
2026-12-02 08:21:54 UTC  CROP  P19 P19_c01.jpg scan_box=1107,1536,1295,1664 size=700x477
2026-12-02 08:21:54 UTC  CROP  P20 P20_c01.jpg scan_box=563,1659,685,1729 size=700x402
2026-12-02 08:21:54 UTC  CROP  P21 P21_c01.jpg scan_box=938,1614,1208,1718 size=700x270
2026-12-02 08:21:54 UTC  CROP  P21 P21_c02.jpg scan_box=1287,1608,1487,1700 size=700x322
2026-12-02 08:21:55 UTC  CROP  P22 P22_c01.jpg scan_box=380,1724,865,1821 size=700x140
2026-12-02 08:21:55 UTC  CROP  P23 P23_c01.jpg scan_box=376,1814,646,1901 size=700x226
2026-12-02 08:21:55 UTC  CROP  P24 P24_c01.jpg scan_box=636,1873,772,1938 size=700x335
2026-12-02 08:21:55 UTC  CROP  P26 P26_c01.jpg scan_box=376,1974,677,2059 size=700x198
2026-12-02 08:21:55 UTC  CROP  P27 P27_c01.jpg scan_box=888,2048,1125,2263 size=700x635
2026-12-02 08:21:56 UTC  CROP  P27 P27_c02.jpg scan_box=980,2167,1290,2299 size=700x298
2026-12-02 08:21:56 UTC  CROP  P28 P28_c01.jpg scan_box=16,132,545,540 size=700x540
2026-12-02 08:21:56 UTC  CROP  P08 P08_c01.jpg scan_box=622,1054,1029,1275 size=700x380
2026-12-02 08:21:56 UTC  CROP  P25 P25_c01.jpg scan_box=1171,1815,1542,1924 size=700x206
2026-12-02 08:30:15 UTC  READINGS  places=19 letters=38 seen_sha256=8bd00da9f2371a14e4593fe41c4025e1ebae2d4ecbb383a97fe97674d83ae091
2026-12-02 08:33:54 UTC  CROP  X03 X03_c01.jpg scan_box=1277,1526,1453,1668 size=700x565 on=G04
2026-12-02 08:34:58 UTC  APPLY  places=19 changed=15 page_sha256=5e3c58cefd2d502cc218d1e82af98be0eefe2c03204356de42181011e8ed00ae answers_sha256=094fbb2b7738b174177f13902d9e762d8ddf458799ab7e9b748b18244a88ed6f unknown_commands=0
2026-12-02 08:34:58 UTC  DONE  all conditions hold
```
