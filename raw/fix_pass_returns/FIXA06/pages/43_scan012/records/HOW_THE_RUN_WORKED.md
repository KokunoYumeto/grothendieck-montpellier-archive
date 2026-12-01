# How the run worked: FIXA06_43_012

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA06_43_012

Page: cote 43, scan 12. Written by tools/done.py from out/progress.log, 2026-12-01 10:39:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SKELETON | 6 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 12 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:27:48 UTC  PLACES  places=19 pictures=4 his=0 placed_by_map=0
2026-12-01 10:28:04 UTC  CROP  P01 P01_c01.jpg scan_box=1208,141,1281,215 size=691x700
2026-12-01 10:28:04 UTC  CROP  P02 P02_c01.jpg scan_box=1083,236,1304,308 size=700x228
2026-12-01 10:28:04 UTC  CROP  P06 P06_c01.jpg scan_box=583,400,932,536 size=700x273 on=page.jpg
2026-12-01 10:28:04 UTC  CROP  P06 P06_c02.jpg scan_box=801,408,1190,536 size=700x230 on=page.jpg
2026-12-01 10:28:04 UTC  CROP  P07 P07_c01.jpg scan_box=468,690,1011,901 size=700x272 on=page.jpg
2026-12-01 10:28:05 UTC  CROP  P07 P07_c02.jpg scan_box=1304,730,1674,849 size=700x225 on=page.jpg
2026-12-01 10:28:11 UTC  CROP  P08 P08_c01.jpg scan_box=1456,958,1645,1013 size=700x204
2026-12-01 10:28:11 UTC  CROP  P08 P08_c02.jpg scan_box=295,1049,756,1146 size=700x147
2026-12-01 10:28:12 UTC  CROP  P12 P12_c01.jpg scan_box=606,1499,1047,1667 size=700x267 on=page.jpg
2026-12-01 10:28:12 UTC  CROP  P12 P12_c02.jpg scan_box=1031,1503,1610,1675 size=700x208 on=page.jpg
2026-12-01 10:28:12 UTC  CROP  P15 P15_c01.jpg scan_box=286,1806,532,1912 size=700x302
2026-12-01 10:28:12 UTC  CROP  P17 P17_c01.jpg scan_box=1083,1917,1246,2031 size=700x490
2026-12-01 10:28:23 UTC  CROP  P12 P12_c03.jpg scan_box=1542,1484,1698,1639 size=700x696 on=page.jpg
2026-12-01 10:28:23 UTC  CROP  P08 P08_c03.jpg scan_box=1475,928,1690,1020 size=700x300 on=page.jpg
2026-12-01 10:28:23 UTC  CROP  P09 P09_c01.jpg scan_box=301,1147,625,1234 size=700x188
2026-12-01 10:28:49 UTC  READINGS  places=19 letters=32 seen_sha256=4679f2c44f3f4059f8f669c8fcec20df4aed0a98d7d2612eff1c4a16c9394150
2026-12-01 10:29:14 UTC  CROP  P05 P05_c01.jpg scan_box=1232,307,1387,377 size=700x316
2026-12-01 10:29:14 UTC  CROP  P10 P10_c01.jpg scan_box=801,1260,970,1346 size=700x356
2026-12-01 10:29:14 UTC  CROP  P12 P12_c04.jpg scan_box=1107,1377,1683,1474 size=700x118 on=G03
2026-12-01 10:29:14 UTC  CROP  P18 P18_c01.jpg scan_box=521,2038,867,2117 size=700x160
2026-12-01 10:29:14 UTC  CROP  P19 P19_c01.jpg scan_box=1513,2019,1689,2100 size=700x322
2026-12-01 10:29:44 UTC  APPLY  places=19 changed=6 page_sha256=f047face39fef5db5b130d206592f42760e9c3e930a8ca53aef1470d4a66a523 answers_sha256=6f6e0e9609e9a0efb0dc1a87baafc027c50351c15358ebcd21d77f200c45d277 unknown_commands=0
2026-12-01 10:30:12 UTC  APPLY  places=19 changed=5 page_sha256=ad028c94d633d9b2fe12970b5e11bbbc7f1fa0e20a73d9c6245fce37bd071cd1 answers_sha256=ffd8320ea235c6a73d456e065bd9d98812fffb51203bea7ff8b823cc7b95f06b unknown_commands=0
2026-12-01 10:30:14 UTC  DONE  all conditions hold
2026-12-01 10:39:51 UTC  DONE  all conditions hold
```
