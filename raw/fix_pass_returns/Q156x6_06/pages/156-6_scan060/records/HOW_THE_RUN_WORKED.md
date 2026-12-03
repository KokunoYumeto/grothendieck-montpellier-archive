# How the run worked: Q156x6_06_156-6_060

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x6_06_156-6_060

Page: cote 156-6, scan 60. Written by tools/done.py from out/progress.log, 2026-12-03 12:02:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 2 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 10 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 6 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 14 |
| low | 2 |
| medium | 11 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 10 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:51:10 UTC  PLACES  places=27 pictures=6 his=2 placed_by_map=26
2026-12-03 11:53:12 UTC  CROP  P01 P01_c01.jpg scan_box=750,154,868,223 size=700x409
2026-12-03 11:53:12 UTC  CROP  P02 P02_c01.jpg scan_box=892,155,1140,242 size=700x246
2026-12-03 11:53:12 UTC  CROP  P04 P04_c01.jpg scan_box=305,437,852,575 size=700x177
2026-12-03 11:53:12 UTC  CROP  P06 P06_c01.jpg scan_box=892,562,981,672 size=566x700
2026-12-03 11:53:12 UTC  CROP  P07 P07_c01.jpg scan_box=333,674,664,787 size=700x239
2026-12-03 11:53:12 UTC  CROP  P08 P08_c01.jpg scan_box=804,675,1100,757 size=700x194
2026-12-03 11:53:12 UTC  CROP  P09 P09_c01.jpg scan_box=1202,768,1294,854 size=700x654
2026-12-03 11:53:13 UTC  CROP  P12 P12_c01.jpg scan_box=1090,1008,1531,1118 size=700x175
2026-12-03 11:53:13 UTC  CROP  P13 P13_c01.jpg scan_box=339,1150,661,1278 size=700x278
2026-12-03 11:53:13 UTC  CROP  P14 P14_c01.jpg scan_box=1115,1136,1598,1232 size=700x139
2026-12-03 11:53:13 UTC  CROP  P14 P14_c02.jpg scan_box=593,1270,856,1372 size=700x271
2026-12-03 11:53:13 UTC  CROP  P15 P15_c01.jpg scan_box=774,1402,1029,1497 size=700x261
2026-12-03 11:53:13 UTC  CROP  P17 P17_c01.jpg scan_box=688,1502,864,1612 size=700x438
2026-12-03 11:53:13 UTC  CROP  P17 P17_c02.jpg scan_box=846,1498,1051,1608 size=700x376
2026-12-03 11:53:14 UTC  CROP  P18 P18_c01.jpg scan_box=1028,1448,1341,1561 size=700x253
2026-12-03 11:53:14 UTC  CROP  P20 P20_c01.jpg scan_box=366,1783,725,1931 size=700x289
2026-12-03 11:53:14 UTC  CROP  P21 P21_c01.jpg scan_box=329,1966,686,2097 size=700x257 on=G05
2026-12-03 11:53:14 UTC  CROP  P23 P23_c01.jpg scan_box=288,2072,620,2196 size=700x261 on=G05
2026-12-03 11:53:14 UTC  CROP  P24 P24_c01.jpg scan_box=1002,2056,1087,2173 size=509x700
2026-12-03 11:53:14 UTC  CROP  P25 P25_c01.jpg scan_box=1104,2039,1347,2123 size=700x242
2026-12-03 11:53:14 UTC  CROP  P26 P26_c01.jpg scan_box=417,2204,548,2311 size=700x572
2026-12-03 11:53:15 UTC  CROP  P27 P27_c01.jpg scan_box=27,1577,472,2156 size=538x700
2026-12-03 11:53:15 UTC  CROP  P28 P28_c01.jpg scan_box=19,519,592,1078 size=700x683 on=page.jpg
2026-12-03 11:53:15 UTC  CROP  P29 P29_c01.jpg scan_box=15,1445,628,2029 size=700x667 on=page.jpg
2026-12-03 11:53:15 UTC  CROP  P29 P29_c02.jpg scan_box=19,1792,588,2352 size=700x689 on=page.jpg
2026-12-03 11:55:21 UTC  CROP  P28 P28_c02.jpg scan_box=243,335,620,667 size=700x616 on=page.jpg
2026-12-03 11:55:22 UTC  CROP  P28 P28_c03.jpg scan_box=7,774,556,1126 size=700x449 on=page.jpg
2026-12-03 11:55:22 UTC  CROP  P13 P13_c02.jpg scan_box=214,1196,353,1286 size=700x453
2026-12-03 11:55:22 UTC  CROP  P11 P11_c01.jpg scan_box=822,1016,1088,1145 size=700x339
2026-12-03 11:56:23 UTC  READINGS  places=27 letters=50 seen_sha256=3de063df8b3917eea9dd5919306c0298921319f27501bb58f090a48e25f88813
2026-12-03 11:59:38 UTC  CROP  P29 P29_c03.jpg scan_box=339,2028,448,2144 size=658x700 on=page.jpg
2026-12-03 12:02:43 UTC  APPLY  places=27 changed=13 page_sha256=f7dbe1d396f814fec560f50e0d3b15fd26a19a27803209a968e6fb45f14cb056 answers_sha256=4b244fe5029dea23cc8fb21dcdf39dd444d078740b5db92af996b6f79d6c45e6 unknown_commands=0
2026-12-03 12:02:43 UTC  DONE  all conditions hold
```
