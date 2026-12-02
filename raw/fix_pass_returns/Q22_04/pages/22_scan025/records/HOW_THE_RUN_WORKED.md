# How the run worked: Q22_04_22_025

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q22_04_22_025

Page: cote 22, scan 25. Written by tools/done.py from out/progress.log, 2026-12-02 09:53:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 5 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 5 |
| low | 4 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:25:04 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=23
2026-12-02 09:26:25 UTC  CROP  P01 P01_c01.jpg scan_box=496,64,739,155 size=700x262
2026-12-02 09:26:25 UTC  CROP  P02 P02_c01.jpg scan_box=802,69,966,159 size=700x384
2026-12-02 09:26:25 UTC  CROP  P04 P04_c01.jpg scan_box=1143,211,1379,281 size=700x208
2026-12-02 09:26:25 UTC  CROP  P06 P06_c01.jpg scan_box=529,311,860,425 size=700x241
2026-12-02 09:26:25 UTC  CROP  P06 P06_c02.jpg scan_box=941,305,1277,406 size=700x210
2026-12-02 09:26:25 UTC  CROP  P09 P09_c01.jpg scan_box=359,643,588,768 size=700x382
2026-12-02 09:26:25 UTC  CROP  P10 P10_c01.jpg scan_box=581,725,958,869 size=700x267
2026-12-02 09:26:26 UTC  CROP  P10 P10_c02.jpg scan_box=988,706,1419,860 size=700x250
2026-12-02 09:26:26 UTC  CROP  P12 P12_c01.jpg scan_box=369,1078,731,1208 size=700x251
2026-12-02 09:26:26 UTC  CROP  P12 P12_c02.jpg scan_box=837,1060,1122,1183 size=700x302
2026-12-02 09:26:26 UTC  CROP  P13 P13_c01.jpg scan_box=973,1172,1633,1279 size=700x113
2026-12-02 09:26:26 UTC  CROP  P14 P14_c01.jpg scan_box=1362,1305,1631,1371 size=700x172
2026-12-02 09:26:26 UTC  CROP  P15 P15_c01.jpg scan_box=380,1421,628,1501 size=700x226
2026-12-02 09:26:26 UTC  CROP  P17 P17_c01.jpg scan_box=1472,1385,1580,1455 size=700x454
2026-12-02 09:26:27 UTC  CROP  P18 P18_c01.jpg scan_box=701,1489,1076,1571 size=700x153
2026-12-02 09:26:27 UTC  CROP  P20 P20_c01.jpg scan_box=1450,1530,1673,1635 size=700x330
2026-12-02 09:26:27 UTC  CROP  P21 P21_c01.jpg scan_box=397,1606,998,1678 size=700x84
2026-12-02 09:26:27 UTC  CROP  P22 P22_c01.jpg scan_box=431,1662,775,1755 size=700x189
2026-12-02 09:26:27 UTC  CROP  P23 P23_c01.jpg scan_box=753,1775,1091,1881 size=700x220
2026-12-02 09:28:30 UTC  READINGS  places=16 letters=30 seen_sha256=6c628551cbb7e6e2568e75cc69d9437f62c37e11f5f04bc06dc102a21b69fcb9
2026-12-02 09:33:01 UTC  APPLY  places=16 changed=11 page_sha256=1f73ec291e9a5b8df2e138c677213090a18ebf4b4292e72848d85f90a809d461 answers_sha256=0842276a7859cd4c2638ad3b87ef24cc060965c43671bc49c28067b8f5731b3d unknown_commands=0
2026-12-02 09:33:01 UTC  DONE  all conditions hold
2026-12-02 09:52:46 UTC  APPLY  places=16 changed=11 page_sha256=1f73ec291e9a5b8df2e138c677213090a18ebf4b4292e72848d85f90a809d461 answers_sha256=0842276a7859cd4c2638ad3b87ef24cc060965c43671bc49c28067b8f5731b3d unknown_commands=0
2026-12-02 09:52:46 UTC  DONE  all conditions hold
2026-12-02 09:53:41 UTC  DONE  all conditions hold
```
