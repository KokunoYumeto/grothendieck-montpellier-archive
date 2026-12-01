# How the run worked: FIXA63_83_056

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA63_83_056

Page: cote 83, scan 56. Written by tools/done.py from out/progress.log, 2026-12-01 15:42:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 13 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:12:49 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=19
2026-12-01 15:13:08 UTC  CROP  P02 P02_c01.jpg scan_box=314,159,509,241 size=700x294
2026-12-01 15:13:08 UTC  CROP  P03 P03_c01.jpg scan_box=677,133,938,229 size=700x257
2026-12-01 15:13:08 UTC  CROP  P06 P06_c01.jpg scan_box=655,591,741,672 size=700x659
2026-12-01 15:13:08 UTC  CROP  P07 P07_c01.jpg scan_box=740,567,1037,674 size=700x252
2026-12-01 15:13:08 UTC  CROP  P11 P11_c01.jpg scan_box=809,1273,934,1355 size=700x459
2026-12-01 15:13:08 UTC  CROP  P12 P12_c01.jpg scan_box=1387,1246,1664,1337 size=700x230
2026-12-01 15:13:08 UTC  CROP  P13 P13_c01.jpg scan_box=243,1413,398,1488 size=700x339
2026-12-01 15:13:08 UTC  CROP  P14 P14_c01.jpg scan_box=879,1357,984,1440 size=700x553
2026-12-01 15:13:08 UTC  CROP  P16 P16_c01.jpg scan_box=1169,1353,1386,1442 size=700x287
2026-12-01 15:13:08 UTC  CROP  P17 P17_c01.jpg scan_box=524,1497,606,1554 size=700x487
2026-12-01 15:13:08 UTC  CROP  P19 P19_c01.jpg scan_box=246,1594,481,1659 size=700x194
2026-12-01 15:13:09 UTC  CROP  P22 P22_c01.jpg scan_box=988,1650,1140,1732 size=700x378
2026-12-01 15:13:09 UTC  CROP  P23 P23_c01.jpg scan_box=262,1881,430,1978 size=700x404
2026-12-01 15:13:09 UTC  CROP  P25 P25_c01.jpg scan_box=1258,2039,1428,2135 size=700x395
2026-12-01 15:13:09 UTC  CROP  P27 P27_c01.jpg scan_box=302,2177,643,2237 size=700x123
2026-12-01 15:13:09 UTC  CROP  P27 P27_c02.jpg scan_box=439,2225,721,2346 size=700x300
2026-12-01 15:13:09 UTC  CROP  P27 P27_c03.jpg scan_box=750,2153,1019,2219 size=700x172
2026-12-01 15:13:09 UTC  CROP  P27 P27_c04.jpg scan_box=1024,2141,1386,2208 size=700x130
2026-12-01 15:13:35 UTC  READINGS  places=19 letters=28 seen_sha256=c7a43a45b0bd0a76725455e4851292658602b988ecb1a9f15a01ed8ae5332355
2026-12-01 15:13:48 UTC  CROP  P05 P05_c01.jpg scan_box=883,236,1233,306 size=700x140
2026-12-01 15:13:48 UTC  CROP  P15 P15_c01.jpg scan_box=996,1378,1102,1433 size=700x363
2026-12-01 15:13:48 UTC  CROP  P16 P16_c02.jpg scan_box=1271,1352,1394,1440 size=700x501
2026-12-01 15:13:48 UTC  CROP  P26 P26_c01.jpg scan_box=1488,2048,1599,2098 size=700x315 on=G05
2026-12-01 15:13:48 UTC  CROP  P27 P27_c05.jpg scan_box=1337,2147,1383,2215 size=474x700
2026-12-01 15:13:48 UTC  CROP  P12 P12_c02.jpg scan_box=1490,1247,1591,1323 size=700x527
2026-12-01 15:14:45 UTC  APPLY  places=19 changed=5 page_sha256=1649b9f1c71939fa400fa622c17acd72d194cfcf89d7e728db8ceb815a5e8d73 answers_sha256=eb4aa6383f4f191489f4f19f53cfc09a20f50184845df7de7cd4ef7e6ab746e3 unknown_commands=0
2026-12-01 15:14:45 UTC  DONE  all conditions hold
2026-12-01 15:42:51 UTC  DONE  all conditions hold
```
