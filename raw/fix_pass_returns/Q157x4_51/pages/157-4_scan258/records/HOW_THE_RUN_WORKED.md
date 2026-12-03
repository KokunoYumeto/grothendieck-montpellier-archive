# How the run worked: Q157x4_51_157-4_258

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_51_157-4_258

Page: cote 157-4, scan 258. Written by tools/done.py from out/progress.log, 2026-12-03 16:04:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| mine | 11 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 2 |
| SENSE | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 11 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 19 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:51:56 UTC  PLACES  places=18 pictures=6 his=0 placed_by_map=39
2026-12-03 15:53:40 UTC  CROP  P04 P04_c01.jpg scan_box=232,206,563,349 size=700x302
2026-12-03 15:53:40 UTC  CROP  P12 P12_c01.jpg scan_box=978,703,1388,798 size=700x162
2026-12-03 15:53:40 UTC  CROP  P12 P12_c02.jpg scan_box=1378,677,1661,798 size=700x299
2026-12-03 15:53:40 UTC  CROP  P14 P14_c01.jpg scan_box=648,1027,737,1101 size=700x582 on=G03
2026-12-03 15:53:41 UTC  CROP  P15 P15_c01.jpg scan_box=1153,942,1572,1038 size=700x160 on=G03
2026-12-03 15:53:41 UTC  CROP  P17 P17_c01.jpg scan_box=1349,1038,1489,1129 size=700x455 on=G03
2026-12-03 15:53:41 UTC  CROP  P19 P19_c01.jpg scan_box=289,1310,514,1400 size=700x280
2026-12-03 15:53:41 UTC  CROP  P20 P20_c01.jpg scan_box=874,1294,1055,1371 size=700x298
2026-12-03 15:53:41 UTC  CROP  P21 P21_c01.jpg scan_box=1323,1216,1627,1335 size=700x274
2026-12-03 15:53:41 UTC  CROP  P23 P23_c01.jpg scan_box=1300,1309,1643,1415 size=700x216
2026-12-03 15:53:42 UTC  CROP  P26 P26_c01.jpg scan_box=1503,1403,1641,1524 size=700x614
2026-12-03 15:53:42 UTC  CROP  P27 P27_c01.jpg scan_box=581,1691,743,1800 size=700x471 on=G05
2026-12-03 15:53:42 UTC  CROP  P28 P28_c01.jpg scan_box=690,1745,877,1907 size=700x606 on=G05
2026-12-03 15:53:42 UTC  CROP  P29 P29_c01.jpg scan_box=1368,1735,1511,1816 size=700x397 on=G05
2026-12-03 15:53:43 UTC  CROP  P30 P30_c01.jpg scan_box=1063,1806,1376,1924 size=700x264 on=G05
2026-12-03 15:53:43 UTC  CROP  P31 P31_c01.jpg scan_box=317,1958,697,2111 size=700x282 on=G05
2026-12-03 15:53:43 UTC  CROP  P35 P35_c01.jpg scan_box=777,2030,1125,2140 size=700x221 on=G05
2026-12-03 15:53:43 UTC  CROP  P36 P36_c01.jpg scan_box=1374,1972,1544,2084 size=700x461 on=G05
2026-12-03 15:53:44 UTC  CROP  P40 P40_c01.jpg scan_box=19,1813,554,2231 size=700x547 on=page.jpg
2026-12-03 15:53:44 UTC  CROP  P40 P40_c02.jpg scan_box=44,2115,428,2333 size=700x397 on=M01
2026-12-03 15:56:05 UTC  READINGS  places=18 letters=18 seen_sha256=36f9c554ba0abf31d28a48b64c001283299f0ffbd54146a13958fb918f4369b8
2026-12-03 16:00:59 UTC  CROP  X01 X01_c01.jpg scan_box=301,2065,703,2214 size=700x259 on=G05
2026-12-03 16:03:46 UTC  APPLY  places=18 changed=19 page_sha256=80dda87c6bf62c1e490c3eb96fe4e2ba7f171025e1c655089f4b602c49bf70b0 answers_sha256=4811678e6f49d0cd64e6a7276f7391fd6464c73666fb89bfd706b16ccfbbb6f2 unknown_commands=0
2026-12-03 16:03:46 UTC  DONE  all conditions hold
2026-12-03 16:04:14 UTC  DONE  all conditions hold
```
