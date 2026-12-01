# How the run worked: P79_29_79_263

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_29_79_263

Page: cote 79, scan 263. Written by tools/done.py from out/progress.log, 2026-12-01 18:41:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 3 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| low | 6 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 18:35:37 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=40
2026-12-01 18:36:44 UTC  CROP  P02 P02_c01.jpg scan_box=1476,54,1657,136 size=700x317
2026-12-01 18:36:45 UTC  CROP  P04 P04_c01.jpg scan_box=696,287,1257,458 size=700x213
2026-12-01 18:36:47 UTC  CROP  P04 P04_c02.jpg scan_box=689,486,1133,670 size=700x290
2026-12-01 18:36:48 UTC  CROP  P06 P06_c01.jpg scan_box=543,776,896,882 size=700x210
2026-12-01 18:36:50 UTC  CROP  P11 P11_c01.jpg scan_box=1398,1107,1551,1226 size=700x544
2026-12-01 18:36:52 UTC  CROP  P12 P12_c01.jpg scan_box=496,1290,682,1382 size=700x346
2026-12-01 18:36:53 UTC  CROP  P14 P14_c01.jpg scan_box=1114,1272,1326,1361 size=700x294
2026-12-01 18:36:54 UTC  CROP  P15 P15_c01.jpg scan_box=287,1416,410,1492 size=700x433
2026-12-01 18:36:55 UTC  CROP  P18 P18_c01.jpg scan_box=853,1433,927,1488 size=700x520
2026-12-01 18:36:57 UTC  CROP  P19 P19_c01.jpg scan_box=986,1423,1155,1499 size=700x315
2026-12-01 18:36:59 UTC  CROP  P20 P20_c01.jpg scan_box=833,1449,1093,1594 size=700x390
2026-12-01 18:37:00 UTC  CROP  P22 P22_c01.jpg scan_box=533,1618,604,1687 size=700x680
2026-12-01 18:37:02 UTC  CROP  P25 P25_c01.jpg scan_box=318,1781,563,1866 size=700x243
2026-12-01 18:37:03 UTC  CROP  P26 P26_c01.jpg scan_box=348,1753,639,1843 size=700x216
2026-12-01 18:37:04 UTC  CROP  P27 P27_c01.jpg scan_box=706,1753,775,1825 size=671x700
2026-12-01 18:37:06 UTC  CROP  P32 P32_c01.jpg scan_box=546,2053,641,2128 size=700x553
2026-12-01 18:37:08 UTC  CROP  P35 P35_c01.jpg scan_box=949,2103,1062,2195 size=700x570
2026-12-01 18:37:12 UTC  CROP  P40 P40_c01.jpg scan_box=1138,2138,1659,2266 size=700x172
2026-12-01 18:38:27 UTC  READINGS  places=17 letters=33 seen_sha256=5784f05335ba1b31999c266ca195ae119c5106ad0bbeaab9f19cfcd83ae04ca8
2026-12-01 18:38:54 UTC  CROP  P06 P06_c02.jpg scan_box=1464,764,1577,849 size=700x527
2026-12-01 18:41:35 UTC  APPLY-STOPPED  row P40: confidence is ''; write high, medium or low.
2026-12-01 18:41:46 UTC  APPLY  places=17 changed=8 page_sha256=9649808562310dcf98cb0067639bac766f6fc8a40d7c1a3db0084f315dce0309 answers_sha256=247b5e9d9bb4b2caf47cd910d667ee538b1012c6c9daae7291c2be02eb745b43 unknown_commands=0
2026-12-01 18:41:46 UTC  DONE  all conditions hold
```
