# How the run worked: Q57_18_57_221

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_18_57_221

Page: cote 57, scan 221. Written by tools/done.py from out/progress.log, 2026-12-03 14:22:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 2 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 7 |
| low | 7 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 9 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:16:41 UTC  PLACES  places=19 pictures=7 his=0 placed_by_map=24
2026-12-03 14:17:42 UTC  CROP  P01 P01_c01.jpg scan_box=400,98,564,156 size=700x248
2026-12-03 14:17:42 UTC  CROP  P04 P04_c01.jpg scan_box=739,383,1150,542 size=700x271
2026-12-03 14:17:43 UTC  CROP  P04 P04_c02.jpg scan_box=1548,465,1676,573 size=700x591
2026-12-03 14:17:43 UTC  CROP  P05 P05_c01.jpg scan_box=276,579,971,653 size=700x75
2026-12-03 14:17:43 UTC  CROP  P06 P06_c01.jpg scan_box=1183,648,1432,724 size=700x214
2026-12-03 14:17:43 UTC  CROP  P07 P07_c01.jpg scan_box=304,780,545,872 size=700x267
2026-12-03 14:17:43 UTC  CROP  P08 P08_c01.jpg scan_box=1100,736,1629,873 size=700x181
2026-12-03 14:17:44 UTC  CROP  P09 P09_c01.jpg scan_box=317,879,1205,973 size=700x74
2026-12-03 14:17:44 UTC  CROP  P15 P15_c01.jpg scan_box=391,1330,540,1404 size=700x348
2026-12-03 14:17:44 UTC  CROP  P17 P17_c01.jpg scan_box=848,1322,1075,1408 size=700x265
2026-12-03 14:17:44 UTC  CROP  P18 P18_c01.jpg scan_box=1290,1385,1495,1453 size=700x232
2026-12-03 14:17:44 UTC  CROP  P20 P20_c01.jpg scan_box=778,1685,946,1779 size=700x392
2026-12-03 14:17:45 UTC  CROP  P21 P21_c01.jpg scan_box=761,1806,1000,1929 size=700x360
2026-12-03 14:17:45 UTC  CROP  P22 P22_c01.jpg scan_box=697,1900,856,1999 size=700x436
2026-12-03 14:17:45 UTC  CROP  P24 P24_c01.jpg scan_box=794,1999,1211,2080 size=700x136
2026-12-03 14:17:45 UTC  CROP  P25 P25_c01.jpg scan_box=26,481,412,1077 size=453x700 on=page.jpg
2026-12-03 14:17:45 UTC  CROP  P26 P26_c01.jpg scan_box=11,1695,408,2120 size=654x700 on=page.jpg
2026-12-03 14:19:07 UTC  READINGS  places=19 letters=38 seen_sha256=c1661769dfe63f014259cd451a8cbd83ad1a80508b4041f3edb639df5e5dcd62
2026-12-03 14:20:56 UTC  CROP  P26 P26_c02.jpg scan_box=116,1997,197,2077 size=700x691
2026-12-03 14:20:57 UTC  CROP  X01 X01_c01.jpg scan_box=1371,1798,1454,1847 size=700x413 on=G05
2026-12-03 14:22:24 UTC  APPLY  places=19 changed=8 page_sha256=8fb32fa029df2b35110ad583decd230cbdae2329e190f443aa868dbc44e21ac2 answers_sha256=097841bbf8c659765b3f1915f169f105bdf4ebb005f72faca76c5d11b5cc5971 unknown_commands=0
2026-12-03 14:22:24 UTC  DONE  all conditions hold
```
