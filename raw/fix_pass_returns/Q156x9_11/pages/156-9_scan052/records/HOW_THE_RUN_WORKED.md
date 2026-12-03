# How the run worked: Q156x9_11_156-9_052

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_11_156-9_052

Page: cote 156-9, scan 52. Written by tools/done.py from out/progress.log, 2026-12-03 12:47:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 10 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 5 |
| SKELETON | 4 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 18 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 6 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:41:15 UTC  PLACES  places=21 pictures=6 his=0 placed_by_map=22
2026-12-03 12:42:22 UTC  CROP  P01 P01_c01.jpg scan_box=224,141,320,206 size=700x474
2026-12-03 12:42:23 UTC  CROP  P02 P02_c01.jpg scan_box=1024,113,1195,211 size=700x401
2026-12-03 12:42:23 UTC  CROP  P03 P03_c01.jpg scan_box=1352,127,1453,221 size=700x651
2026-12-03 12:42:23 UTC  CROP  P03 P03_c02.jpg scan_box=710,348,1120,418 size=700x120
2026-12-03 12:42:23 UTC  CROP  P04 P04_c01.jpg scan_box=580,402,691,476 size=700x467
2026-12-03 12:42:23 UTC  CROP  P05 P05_c01.jpg scan_box=195,440,766,518 size=700x96
2026-12-03 12:42:23 UTC  CROP  P06 P06_c01.jpg scan_box=273,512,358,572 size=700x494
2026-12-03 12:42:23 UTC  CROP  P07 P07_c01.jpg scan_box=1036,477,1135,553 size=700x537
2026-12-03 12:42:23 UTC  CROP  P09 P09_c01.jpg scan_box=874,630,1113,723 size=700x272
2026-12-03 12:42:24 UTC  CROP  P10 P10_c01.jpg scan_box=263,775,491,845 size=700x215
2026-12-03 12:42:24 UTC  CROP  P12 P12_c01.jpg scan_box=771,1048,921,1156 size=700x504
2026-12-03 12:42:24 UTC  CROP  P13 P13_c01.jpg scan_box=1459,1062,1595,1179 size=700x602
2026-12-03 12:42:24 UTC  CROP  P15 P15_c01.jpg scan_box=175,1243,348,1527 size=426x700 on=page.jpg
2026-12-03 12:42:24 UTC  CROP  P16 P16_c01.jpg scan_box=1053,1337,1183,1393 size=700x302
2026-12-03 12:42:24 UTC  CROP  P17 P17_c01.jpg scan_box=1214,1634,1676,1804 size=700x258
2026-12-03 12:42:24 UTC  CROP  P17 P17_c02.jpg scan_box=796,1734,1019,1841 size=700x336
2026-12-03 12:42:25 UTC  CROP  P18 P18_c01.jpg scan_box=241,1639,575,1721 size=700x172
2026-12-03 12:42:25 UTC  CROP  P19 P19_c01.jpg scan_box=483,1821,855,1949 size=700x241
2026-12-03 12:42:25 UTC  CROP  P20 P20_c01.jpg scan_box=1045,1890,1129,1934 size=700x367
2026-12-03 12:42:25 UTC  CROP  P21 P21_c01.jpg scan_box=603,1985,732,2087 size=700x553
2026-12-03 12:42:25 UTC  CROP  P21 P21_c02.jpg scan_box=1208,1924,1663,2151 size=700x349
2026-12-03 12:42:25 UTC  CROP  P22 P22_c01.jpg scan_box=1344,2211,1558,2303 size=700x301
2026-12-03 12:42:25 UTC  CROP  P23 P23_c01.jpg scan_box=23,1217,369,1526 size=700x625
2026-12-03 12:42:26 UTC  CROP  P23 P23_c02.jpg scan_box=19,1521,378,1969 size=561x700
2026-12-03 12:42:59 UTC  CROP  P20 P20_c02.jpg scan_box=1036,1921,1134,1968 size=700x336
2026-12-03 12:44:06 UTC  READINGS  places=21 letters=39 seen_sha256=dd6b16b2216122f914e2177b16b83619836debc334ea6a012969e2c82e70f37f
2026-12-03 12:47:36 UTC  APPLY  places=21 changed=14 page_sha256=b7ee91c0701472decdb6383ba26344e88ae021b92d4465f212a38c081e213a05 answers_sha256=391e44a65abd8e0107dafa254b8317d569a7ebb415c21aa3bb535b652f3ddca0 unknown_commands=0
2026-12-03 12:47:36 UTC  DONE  all conditions hold
```
