# How the run worked: Q57_35_57_262

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_35_57_262

Page: cote 57, scan 262. Written by tools/done.py from out/progress.log, 2026-12-03 14:45:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 2 |
| SKELETON | 8 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 13 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 11 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:36:00 UTC  PLACES  places=19 pictures=4 his=0 placed_by_map=18
2026-12-03 14:37:25 UTC  CROP  P01 P01_c01.jpg scan_box=1331,144,1474,213 size=700x338
2026-12-03 14:37:25 UTC  CROP  P02 P02_c01.jpg scan_box=799,198,1062,271 size=700x194
2026-12-03 14:37:26 UTC  CROP  P03 P03_c01.jpg scan_box=884,370,1108,429 size=700x184
2026-12-03 14:37:26 UTC  CROP  P04 P04_c01.jpg scan_box=1118,373,1229,429 size=700x353
2026-12-03 14:37:26 UTC  CROP  P05 P05_c01.jpg scan_box=436,432,733,509 size=700x181
2026-12-03 14:37:26 UTC  CROP  P07 P07_c01.jpg scan_box=831,547,1191,645 size=700x191
2026-12-03 14:37:26 UTC  CROP  P08 P08_c01.jpg scan_box=356,783,582,874 size=700x282
2026-12-03 14:37:26 UTC  CROP  P09 P09_c01.jpg scan_box=1072,856,1377,955 size=700x227
2026-12-03 14:37:27 UTC  CROP  P10 P10_c01.jpg scan_box=381,970,450,1033 size=700x639
2026-12-03 14:37:27 UTC  CROP  P11 P11_c01.jpg scan_box=1106,965,1422,1058 size=700x206
2026-12-03 14:37:27 UTC  CROP  P12 P12_c01.jpg scan_box=1230,1267,1434,1349 size=700x281
2026-12-03 14:37:27 UTC  CROP  P13 P13_c01.jpg scan_box=389,1376,817,1468 size=700x150
2026-12-03 14:37:27 UTC  CROP  P14 P14_c01.jpg scan_box=1144,1370,1616,1473 size=700x153
2026-12-03 14:37:27 UTC  CROP  P15 P15_c01.jpg scan_box=1167,1557,1602,1662 size=700x169
2026-12-03 14:37:28 UTC  CROP  P15 P15_c02.jpg scan_box=419,1658,781,1758 size=700x193
2026-12-03 14:37:28 UTC  CROP  P16 P16_c01.jpg scan_box=855,1790,1571,1904 size=700x111
2026-12-03 14:37:28 UTC  CROP  P17 P17_c01.jpg scan_box=549,1888,956,1992 size=700x179
2026-12-03 14:37:28 UTC  CROP  P18 P18_c01.jpg scan_box=1108,1869,1214,1948 size=700x522
2026-12-03 14:37:28 UTC  CROP  P19 P19_c01.jpg scan_box=1257,1981,1352,2064 size=700x612
2026-12-03 14:39:36 UTC  CROP  P02 P02_c02.jpg scan_box=806,216,886,268 size=700x455
2026-12-03 14:39:36 UTC  CROP  P16 P16_c02.jpg scan_box=953,1809,1156,1878 size=700x238
2026-12-03 14:39:36 UTC  READINGS  places=19 letters=38 seen_sha256=856eb64cf4bcd391f03544ee2c33b5c8a60388c0631ea26455effc53c842a941
2026-12-03 14:42:40 UTC  CROP  X01 X01_c01.jpg scan_box=1466,1365,1622,1477 size=700x503 on=G03
2026-12-03 14:42:40 UTC  CROP  X02 X02_c01.jpg scan_box=1169,2003,1253,2077 size=700x617 on=G04
2026-12-03 14:45:08 UTC  APPLY  places=19 changed=9 page_sha256=90f2b1d11103ec166cfa22c809093f90f0eface97b40d23f543d5ca7b2cfebe0 answers_sha256=3ac59d91eb4ca25067ab3526795b8ae4f002baada4b402e7a80cded59b378b3a unknown_commands=0
2026-12-03 14:45:08 UTC  DONE  all conditions hold
2026-12-03 14:45:52 UTC  DONE  all conditions hold
```
