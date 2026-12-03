# How the run worked: Q157x4_14_157-4_067

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_14_157-4_067

Page: cote 157-4, scan 67. Written by tools/done.py from out/progress.log, 2026-12-03 17:16:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 4 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| low | 4 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:10:01 UTC  PLACES  places=16 pictures=3 his=0 placed_by_map=22
2026-12-03 17:11:00 UTC  CROP  P01 P01_c01.jpg scan_box=1285,208,1586,291 size=700x193
2026-12-03 17:11:01 UTC  CROP  P02 P02_c01.jpg scan_box=201,334,333,408 size=700x392
2026-12-03 17:11:01 UTC  CROP  P03 P03_c01.jpg scan_box=489,299,684,396 size=700x348
2026-12-03 17:11:02 UTC  CROP  P05 P05_c01.jpg scan_box=199,406,557,494 size=700x172
2026-12-03 17:11:02 UTC  CROP  P09 P09_c01.jpg scan_box=401,1120,590,1223 size=700x381
2026-12-03 17:11:03 UTC  CROP  P10 P10_c01.jpg scan_box=1544,1121,1656,1252 size=598x700
2026-12-03 17:11:03 UTC  CROP  P11 P11_c01.jpg scan_box=232,1337,798,1458 size=700x150
2026-12-03 17:11:04 UTC  CROP  P13 P13_c01.jpg scan_box=1168,1294,1640,1420 size=700x187
2026-12-03 17:11:04 UTC  CROP  P14 P14_c01.jpg scan_box=1198,1390,1530,1475 size=700x179
2026-12-03 17:11:05 UTC  CROP  P15 P15_c01.jpg scan_box=261,1610,588,1693 size=700x178
2026-12-03 17:11:06 UTC  CROP  P16 P16_c01.jpg scan_box=804,1577,1134,1674 size=700x206
2026-12-03 17:11:06 UTC  CROP  P17 P17_c01.jpg scan_box=735,1670,1021,1786 size=700x284
2026-12-03 17:11:06 UTC  CROP  P18 P18_c01.jpg scan_box=244,1784,820,1892 size=700x131
2026-12-03 17:11:07 UTC  CROP  P19 P19_c01.jpg scan_box=366,1902,521,2009 size=700x483
2026-12-03 17:11:07 UTC  CROP  P20 P20_c01.jpg scan_box=563,1854,983,1992 size=700x230
2026-12-03 17:11:08 UTC  CROP  P20 P20_c02.jpg scan_box=1106,1803,1542,1941 size=700x222
2026-12-03 17:11:08 UTC  CROP  P22 P22_c01.jpg scan_box=723,2232,892,2336 size=700x431
2026-12-03 17:12:14 UTC  CROP  P05 P05_c02.jpg scan_box=1506,313,1649,379 size=700x323
2026-12-03 17:12:16 UTC  CROP  P16 P16_c02.jpg scan_box=261,1646,731,1743 size=700x144
2026-12-03 17:13:19 UTC  READINGS  places=16 letters=16 seen_sha256=2465790a06dbe70abcdf9de2d81e513c27f8ee7809f0ac3c9815143e9f337fe7
2026-12-03 17:15:38 UTC  CROP  X01 X01_c01.jpg scan_box=1312,299,1649,379 size=700x166 on=G01
2026-12-03 17:16:53 UTC  APPLY  places=16 changed=13 page_sha256=d6defa67f7add67a6cf20021977daca0377119ec196486964888eff167147ab5 answers_sha256=974eb1ca092ca659b354ca7ab947dcc9bb0bc7700c56cfb6dfe94f5abcc704fa unknown_commands=0
2026-12-03 17:16:53 UTC  DONE  all conditions hold
```
