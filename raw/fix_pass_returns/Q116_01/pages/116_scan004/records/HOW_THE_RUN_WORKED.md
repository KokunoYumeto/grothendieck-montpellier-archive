# How the run worked: Q116_01_116_004

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q116_01_116_004

Page: cote 116, scan 4. Written by tools/done.py from out/progress.log, 2026-12-02 13:01:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 5 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| changed, without a close-up | 1 |
| kept, on a close-up | 6 |
| kept, without a close-up | 1 |

Changed without a close-up: P03 (none (G01 x0.80)).

## The log

```
2026-12-02 12:23:39 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=20
2026-12-02 12:25:01 UTC  CROP  P01 P01_c01.jpg scan_box=209,241,328,347 size=700x624
2026-12-02 12:25:01 UTC  CROP  P02 P02_c01.jpg scan_box=447,260,797,396 size=700x272
2026-12-02 12:25:01 UTC  CROP  P06 P06_c01.jpg scan_box=1462,619,1665,751 size=700x455
2026-12-02 12:25:01 UTC  CROP  P07 P07_c01.jpg scan_box=1027,919,1272,1022 size=700x294
2026-12-02 12:25:01 UTC  CROP  P07 P07_c02.jpg scan_box=1085,1022,1430,1118 size=700x195
2026-12-02 12:25:02 UTC  CROP  P09 P09_c01.jpg scan_box=1390,1142,1536,1201 size=700x283
2026-12-02 12:25:02 UTC  CROP  P12 P12_c01.jpg scan_box=1323,1448,1637,1611 size=700x363
2026-12-02 12:25:02 UTC  CROP  P14 P14_c01.jpg scan_box=1437,1672,1648,1763 size=700x302
2026-12-02 12:25:02 UTC  CROP  P15 P15_c01.jpg scan_box=951,1768,1183,1858 size=700x272
2026-12-02 12:25:02 UTC  CROP  P15 P15_c02.jpg scan_box=1278,1774,1630,1877 size=700x205
2026-12-02 12:25:03 UTC  CROP  P16 P16_c01.jpg scan_box=208,1899,392,1973 size=700x282
2026-12-02 12:25:03 UTC  CROP  P17 P17_c01.jpg scan_box=1099,1838,1402,1943 size=700x243
2026-12-02 12:25:03 UTC  CROP  P19 P19_c01.jpg scan_box=546,1998,1172,2118 size=700x134
2026-12-02 12:25:03 UTC  CROP  P21 P21_c01.jpg scan_box=0,247,272,747 size=381x700 on=page.jpg
2026-12-02 12:25:03 UTC  CROP  P21 P21_c02.jpg scan_box=155,19,507,367 size=700x692 on=page.jpg
2026-12-02 12:25:04 UTC  CROP  P22 P22_c01.jpg scan_box=0,954,491,1545 size=582x700 on=page.jpg
2026-12-02 12:25:04 UTC  CROP  P22 P22_c02.jpg scan_box=79,1253,559,1881 size=535x700 on=page.jpg
2026-12-02 12:25:04 UTC  CROP  P23 P23_c01.jpg scan_box=0,1501,535,2236 size=510x700 on=page.jpg
2026-12-02 12:25:04 UTC  CROP  P23 P23_c02.jpg scan_box=399,1585,823,1825 size=700x396 on=page.jpg
2026-12-02 12:27:32 UTC  READINGS  places=16 letters=31 seen_sha256=3cdbd4625edafdb3daf1d3fc59eb63f168afcb413f86c6d2afb763e2bedad140
2026-12-02 12:28:49 UTC  CROP  X01 X01_c01.jpg scan_box=107,75,252,192 size=700x565 on=page.jpg
2026-12-02 12:28:49 UTC  CROP  X02 X02_c01.jpg scan_box=1114,1837,1440,1962 size=700x268 on=G04
2026-12-02 12:31:46 UTC  APPLY  places=16 changed=10 page_sha256=09e3701ced07759f6cc1fc2100088081c510b901d4978897fec388df4c0263ff answers_sha256=389829c022c55c061ef61e8001ab0040feb80bc038a33b2bfc39ba3b6ad36eb1 unknown_commands=0
2026-12-02 12:31:46 UTC  DONE  all conditions hold
2026-12-02 12:55:18 UTC  APPLY  places=16 changed=10 page_sha256=09e3701ced07759f6cc1fc2100088081c510b901d4978897fec388df4c0263ff answers_sha256=c8ce6ab18a1f118cd64023fb82f01ba117edfb89ff5fed8de89fbf9a4df99ea6 unknown_commands=0
2026-12-02 12:55:18 UTC  DONE  all conditions hold
2026-12-02 13:01:44 UTC  DONE  all conditions hold
```
