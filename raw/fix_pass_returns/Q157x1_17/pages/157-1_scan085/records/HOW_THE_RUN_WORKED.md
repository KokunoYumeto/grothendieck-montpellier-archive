# How the run worked: Q157x1_17_157-1_085

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_17_157-1_085

Page: cote 157-1, scan 85. Written by tools/done.py from out/progress.log, 2026-12-03 15:57:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 1 |
| SENSE | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 6 |
| low | 4 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:34:25 UTC  PLACES  places=18 pictures=6 his=0 placed_by_map=28
2026-12-03 15:35:57 UTC  CROP  P01 P01_c01.jpg scan_box=973,90,1061,166 size=700x605
2026-12-03 15:35:57 UTC  CROP  P02 P02_c01.jpg scan_box=668,288,889,391 size=700x326
2026-12-03 15:35:58 UTC  CROP  P02 P02_c02.jpg scan_box=1079,278,1341,383 size=700x281
2026-12-03 15:35:58 UTC  CROP  P03 P03_c01.jpg scan_box=605,462,1009,717 size=700x442
2026-12-03 15:35:58 UTC  CROP  P03 P03_c02.jpg scan_box=1028,454,1300,866 size=462x700
2026-12-03 15:35:58 UTC  CROP  P04 P04_c01.jpg scan_box=260,877,667,963 size=700x148
2026-12-03 15:35:59 UTC  CROP  P05 P05_c01.jpg scan_box=812,856,1270,1064 size=700x318
2026-12-03 15:35:59 UTC  CROP  P06 P06_c01.jpg scan_box=264,1024,435,1133 size=700x446
2026-12-03 15:36:00 UTC  CROP  P08 P08_c01.jpg scan_box=1434,902,1655,1015 size=700x358
2026-12-03 15:36:00 UTC  CROP  P09 P09_c01.jpg scan_box=652,1097,776,1192 size=700x536
2026-12-03 15:36:00 UTC  CROP  P12 P12_c01.jpg scan_box=313,1186,645,1294 size=700x228
2026-12-03 15:36:01 UTC  CROP  P13 P13_c01.jpg scan_box=758,1130,1312,1258 size=700x162
2026-12-03 15:36:02 UTC  CROP  P15 P15_c01.jpg scan_box=843,1256,929,1368 size=538x700
2026-12-03 15:36:02 UTC  CROP  P16 P16_c01.jpg scan_box=250,1588,655,1679 size=700x157 on=G04
2026-12-03 15:36:03 UTC  CROP  P18 P18_c01.jpg scan_box=1416,1577,1528,1647 size=700x438
2026-12-03 15:36:03 UTC  CROP  P19 P19_c01.jpg scan_box=262,1742,639,1851 size=700x202
2026-12-03 15:36:04 UTC  CROP  P21 P21_c01.jpg scan_box=1453,1675,1625,1784 size=700x444
2026-12-03 15:36:04 UTC  CROP  P24 P24_c01.jpg scan_box=1392,1825,1528,1917 size=700x474
2026-12-03 15:36:05 UTC  CROP  P26 P26_c01.jpg scan_box=1230,1908,1501,2024 size=700x300
2026-12-03 15:36:05 UTC  CROP  P28 P28_c01.jpg scan_box=998,2195,1205,2306 size=700x375
2026-12-03 15:36:05 UTC  CROP  P28 P28_c02.jpg scan_box=1427,2168,1659,2302 size=700x404
2026-12-03 15:38:06 UTC  CROP  P03 P03_c03.jpg scan_box=608,511,732,621 size=700x621
2026-12-03 15:38:06 UTC  CROP  P05 P05_c02.jpg scan_box=812,952,982,1042 size=700x371
2026-12-03 15:38:07 UTC  CROP  P29 P29_c01.jpg scan_box=23,1667,303,2035 size=533x700 on=page.jpg
2026-12-03 15:39:53 UTC  READINGS  places=18 letters=18 seen_sha256=b35088c9afdf3daf5693355783cca9841eade097e1e36a05f8a2f3089f79b591
2026-12-03 15:42:38 UTC  CROP  X01 X01_c01.jpg scan_box=628,184,700,257 size=690x700 on=G01
2026-12-03 15:44:41 UTC  APPLY  places=18 changed=17 page_sha256=7897f4f01cb9221c3915d80cb649aec44ba2621e51374e39d7827167c87f7581 answers_sha256=8cb13598b670e450852b8d4de7a64d28b2ad77881290b6f703ca5780ca4ab53e unknown_commands=0
2026-12-03 15:44:41 UTC  DONE  all conditions hold
2026-12-03 15:57:35 UTC  DONE  all conditions hold
```
