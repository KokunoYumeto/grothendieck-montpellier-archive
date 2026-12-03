# How the run worked: Q29_25_29_169

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_25_29_169

Page: cote 29, scan 169. Written by tools/done.py from out/progress.log, 2026-12-03 12:48:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 1 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| SKELETON | 7 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 12 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:35:46 UTC  PLACES  places=18 pictures=5 his=1 placed_by_map=21
2026-12-03 12:36:28 UTC  CROP  P01 P01_c01.jpg scan_box=752,104,942,166 size=700x228
2026-12-03 12:36:28 UTC  CROP  P02 P02_c01.jpg scan_box=998,34,1234,105 size=700x211
2026-12-03 12:36:28 UTC  CROP  P03 P03_c01.jpg scan_box=828,162,1136,257 size=700x216
2026-12-03 12:36:29 UTC  CROP  P04 P04_c01.jpg scan_box=1096,198,1474,259 size=700x113
2026-12-03 12:36:29 UTC  CROP  P04 P04_c02.jpg scan_box=896,296,1173,386 size=700x227
2026-12-03 12:36:29 UTC  CROP  P05 P05_c01.jpg scan_box=844,424,1066,561 size=700x432
2026-12-03 12:36:29 UTC  CROP  P06 P06_c01.jpg scan_box=317,589,843,702 size=700x150 on=G02
2026-12-03 12:36:29 UTC  CROP  P07 P07_c01.jpg scan_box=1348,552,1642,630 size=700x186
2026-12-03 12:36:29 UTC  CROP  P08 P08_c01.jpg scan_box=1385,657,1638,727 size=700x194
2026-12-03 12:36:29 UTC  CROP  P09 P09_c01.jpg scan_box=478,815,584,876 size=700x403
2026-12-03 12:36:30 UTC  CROP  P10 P10_c01.jpg scan_box=1453,764,1631,831 size=700x263
2026-12-03 12:36:30 UTC  CROP  P13 P13_c01.jpg scan_box=812,1072,1113,1175 size=700x240 on=page.jpg
2026-12-03 12:36:30 UTC  CROP  P14 P14_c01.jpg scan_box=739,1188,1318,1291 size=700x125
2026-12-03 12:36:30 UTC  CROP  P15 P15_c01.jpg scan_box=415,1352,669,1462 size=700x303
2026-12-03 12:36:30 UTC  CROP  P16 P16_c01.jpg scan_box=342,1480,575,1561 size=700x243
2026-12-03 12:36:30 UTC  CROP  P17 P17_c01.jpg scan_box=1057,1437,1520,1553 size=700x175
2026-12-03 12:36:30 UTC  CROP  P18 P18_c01.jpg scan_box=368,1701,550,1774 size=700x281
2026-12-03 12:36:30 UTC  CROP  P20 P20_c01.jpg scan_box=374,1794,783,1878 size=700x144
2026-12-03 12:36:31 UTC  CROP  P21 P21_c01.jpg scan_box=887,1905,1095,1970 size=700x219
2026-12-03 12:37:30 UTC  READINGS  places=18 letters=35 seen_sha256=eb15bbf83b8f1c66f65546f9adcbafe1babe5b12ac94f3a421b3104e4c895b64
2026-12-03 12:38:33 UTC  CROP  P14 P14_c02.jpg scan_box=336,1211,582,1298 size=700x248 on=G04
2026-12-03 12:38:33 UTC  CROP  X01 X01_c01.jpg scan_box=489,824,573,873 size=700x408 on=G03
2026-12-03 12:38:33 UTC  CROP  X02 X02_c01.jpg scan_box=1563,370,1632,447 size=627x700 on=G01
2026-12-03 12:40:26 UTC  APPLY  places=18 changed=12 page_sha256=659d2f8168a52ebf2b1ee8e2e3a219d86dfc76cf415d28af0968dc31d5fcefd9 answers_sha256=7f60f0e0ec1a01275e5f114e9121707fd81ff8f38a01c0e649021de12b2d708a unknown_commands=0
2026-12-03 12:40:26 UTC  DONE  all conditions hold
2026-12-03 12:48:54 UTC  DONE  all conditions hold
```
