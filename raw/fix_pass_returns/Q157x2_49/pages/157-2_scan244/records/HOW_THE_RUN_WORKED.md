# How the run worked: Q157x2_49_157-2_244

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_49_157-2_244

Page: cote 157-2, scan 244. Written by tools/done.py from out/progress.log, 2026-12-03 15:26:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| mine | 12 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 10 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:20:00 UTC  PLACES  places=14 pictures=3 his=0 placed_by_map=44
2026-12-03 15:21:11 UTC  CROP  P01 P01_c01.jpg scan_box=341,85,433,161 size=700x578
2026-12-03 15:21:11 UTC  CROP  P02 P02_c01.jpg scan_box=772,162,1251,242 size=700x117
2026-12-03 15:21:11 UTC  CROP  P07 P07_c01.jpg scan_box=225,619,523,722 size=700x242
2026-12-03 15:21:12 UTC  CROP  P12 P12_c01.jpg scan_box=240,800,381,862 size=700x308
2026-12-03 15:21:12 UTC  CROP  P17 P17_c01.jpg scan_box=358,1033,432,1113 size=648x700
2026-12-03 15:21:12 UTC  CROP  P18 P18_c01.jpg scan_box=423,1057,557,1121 size=700x334
2026-12-03 15:21:13 UTC  CROP  P20 P20_c01.jpg scan_box=970,1014,1209,1121 size=700x313
2026-12-03 15:21:13 UTC  CROP  P23 P23_c01.jpg scan_box=932,1093,1182,1197 size=700x291
2026-12-03 15:21:13 UTC  CROP  P29 P29_c01.jpg scan_box=246,1496,664,1607 size=700x186
2026-12-03 15:21:13 UTC  CROP  P30 P30_c01.jpg scan_box=983,1424,1562,1518 size=700x114
2026-12-03 15:21:14 UTC  CROP  P31 P31_c01.jpg scan_box=277,1530,886,1630 size=700x115
2026-12-03 15:21:14 UTC  CROP  P32 P32_c01.jpg scan_box=916,1476,1350,1583 size=700x173
2026-12-03 15:21:14 UTC  CROP  P37 P37_c01.jpg scan_box=838,1789,1099,1881 size=700x247
2026-12-03 15:21:15 UTC  CROP  P42 P42_c01.jpg scan_box=1279,1978,1648,2087 size=700x207
2026-12-03 15:22:26 UTC  CROP  P31 P31_c02.jpg scan_box=237,1588,743,1668 size=700x111
2026-12-03 15:22:26 UTC  CROP  P42 P42_c02.jpg scan_box=1388,1944,1598,2037 size=700x310
2026-12-03 15:23:00 UTC  READINGS  places=14 letters=14 seen_sha256=41ca797e375137ecff485c8d55afedbb437f98c840c3ec651c175a79584773d0
2026-12-03 15:24:56 UTC  CROP  X01 X01_c01.jpg scan_box=1130,827,1387,897 size=700x191 on=G01
2026-12-03 15:24:56 UTC  CROP  P16 P16_c01.jpg scan_box=370,925,998,1041 size=700x129
2026-12-03 15:24:57 UTC  CROP  X02 X02_c01.jpg scan_box=1287,1937,1522,2015 size=700x232 on=G02
2026-12-03 15:26:47 UTC  APPLY  places=14 changed=15 page_sha256=c74d6f43bf68bf8a9ab41d5ca65e95b7d575cc164272c4ee07d78078f3d4b322 answers_sha256=c37958f6f84f195e8b92a20723fe7e5ad10d76a132aa0766b7319f18477d2b9b unknown_commands=0
2026-12-03 15:26:47 UTC  DONE  all conditions hold
```
