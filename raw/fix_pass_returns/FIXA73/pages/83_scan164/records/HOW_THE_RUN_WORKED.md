# How the run worked: FIXA73_83_164

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA73_83_164

Page: cote 83, scan 164. Written by tools/done.py from out/progress.log, 2026-12-01 11:35:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 4 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 10 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 10:54:51 UTC  PLACES  places=16 pictures=6 his=0 placed_by_map=0
2026-12-01 10:55:33 UTC  CROP  P01 P01_c01.jpg scan_box=367,127,638,303 size=700x455 on=page
2026-12-01 10:55:33 UTC  CROP  P01 P01_c02.jpg scan_box=670,119,966,255 size=700x322 on=page
2026-12-01 10:55:33 UTC  CROP  P02 P02_c01.jpg scan_box=762,422,1201,602 size=700x287 on=page
2026-12-01 10:55:33 UTC  CROP  P04 P04_c01.jpg scan_box=594,619,887,694 size=700x179
2026-12-01 10:55:34 UTC  CROP  P04 P04_c02.jpg scan_box=875,608,1345,701 size=700x139
2026-12-01 10:55:34 UTC  CROP  P05 P05_c01.jpg scan_box=574,804,810,944 size=700x415 on=page
2026-12-01 10:55:34 UTC  CROP  P06 P06_c01.jpg scan_box=973,753,1141,917 size=700x683 on=page
2026-12-01 10:55:45 UTC  CROP  P01 P01_c03.jpg scan_box=921,199,1604,418 size=700x224 on=page
2026-12-01 10:55:45 UTC  CROP  P02 P02_c02.jpg scan_box=1037,426,1301,550 size=700x329 on=page
2026-12-01 10:55:45 UTC  CROP  P05 P05_c02.jpg scan_box=407,812,619,928 size=700x383 on=page
2026-12-01 10:55:45 UTC  CROP  P07 P07_c01.jpg scan_box=560,953,816,1058 size=700x287
2026-12-01 10:55:45 UTC  CROP  P07 P07_c02.jpg scan_box=835,962,1023,1019 size=700x212
2026-12-01 10:55:45 UTC  CROP  P08 P08_c01.jpg scan_box=839,1090,1159,1161 size=700x155
2026-12-01 10:55:45 UTC  CROP  P09 P09_c01.jpg scan_box=743,1204,956,1382 size=700x585
2026-12-01 10:55:45 UTC  CROP  P09 P09_c02.jpg scan_box=972,1195,1289,1300 size=700x232
2026-12-01 10:55:59 UTC  CROP  P10 P10_c01.jpg scan_box=694,1346,1628,1486 size=700x105 on=page
2026-12-01 10:55:59 UTC  CROP  P11 P11_c01.jpg scan_box=1302,1470,1577,1576 size=700x270
2026-12-01 10:55:59 UTC  CROP  P12 P12_c01.jpg scan_box=525,1774,843,1855 size=700x178
2026-12-01 10:55:59 UTC  CROP  P13 P13_c01.jpg scan_box=1095,1776,1372,1851 size=700x190
2026-12-01 10:56:00 UTC  CROP  P13 P13_c02.jpg scan_box=1380,1765,1658,1857 size=700x232
2026-12-01 10:56:00 UTC  CROP  P14 P14_c01.jpg scan_box=1485,1993,1567,2071 size=700x666
2026-12-01 10:56:00 UTC  CROP  P15 P15_c01.jpg scan_box=618,2205,790,2261 size=700x228
2026-12-01 10:56:00 UTC  CROP  P16 P16_c01.jpg scan_box=642,2256,1023,2341 size=700x156
2026-12-01 10:56:13 UTC  CROP  P13 P13_c03.jpg scan_box=1253,1791,1412,1838 size=700x207
2026-12-01 10:56:14 UTC  CROP  P16 P16_c02.jpg scan_box=737,2268,806,2329 size=700x619
2026-12-01 10:56:14 UTC  CROP  P16 P16_c03.jpg scan_box=867,2268,938,2326 size=700x572
2026-12-01 10:56:39 UTC  READINGS  places=16 letters=29 seen_sha256=e74e0f4d788921f14f611da7eaa48c5da0e54cffeadcf81c52f81b2cbf5eb47f
2026-12-01 10:56:53 UTC  CROP  P02 P02_c03.jpg scan_box=774,446,910,562 size=700x597 on=page
2026-12-01 10:56:53 UTC  CROP  P08 P08_c02.jpg scan_box=839,1113,969,1152 size=700x210
2026-12-01 10:56:53 UTC  CROP  P08 P08_c03.jpg scan_box=1016,1081,1150,1144 size=700x329
2026-12-01 10:57:35 UTC  APPLY  places=16 changed=4 page_sha256=0eaa5dee5b273a4a22399e7ea6a3ae3cf2a5a8fc0759948bbf6963ae587d7eed answers_sha256=5a54682bbe4ce29500e98624fe4c2158243d439bf755fe355185f46d52a8a48b unknown_commands=0
2026-12-01 10:57:36 UTC  DONE  all conditions hold
2026-12-01 11:35:56 UTC  DONE  all conditions hold
```
