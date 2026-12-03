# How the run worked: Q157x3_01_157-3_004

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_01_157-3_004

Page: cote 157-3, scan 4. Written by tools/done.py from out/progress.log, 2026-12-03 15:34:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| changed, without a close-up | 2 |
| kept, on a close-up | 4 |

Changed without a close-up: P19 (none (G03 x0.78)), P24 (none (G04 x0.79)).

## The log

```
2026-12-03 15:26:46 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=32
2026-12-03 15:28:14 UTC  CROP  P01 P01_c01.jpg scan_box=687,75,1211,245 size=700x227
2026-12-03 15:28:15 UTC  CROP  X01 X01_c01.jpg scan_box=801,467,912,525 size=700x366 on=G01
2026-12-03 15:28:15 UTC  CROP  P04 P04_c01.jpg scan_box=290,588,390,655 size=700x469
2026-12-03 15:28:16 UTC  CROP  P05 P05_c01.jpg scan_box=589,680,817,783 size=700x316
2026-12-03 15:28:17 UTC  CROP  P05 P05_c02.jpg scan_box=1263,683,1476,769 size=700x283
2026-12-03 15:28:17 UTC  CROP  P06 P06_c01.jpg scan_box=849,879,1547,966 size=700x87
2026-12-03 15:28:18 UTC  CROP  P08 P08_c01.jpg scan_box=471,1187,834,1351 size=700x316
2026-12-03 15:28:19 UTC  CROP  P08 P08_c02.jpg scan_box=836,1235,1508,1356 size=700x126
2026-12-03 15:28:20 UTC  CROP  P10 P10_c01.jpg scan_box=285,1491,411,1559 size=700x378
2026-12-03 15:28:21 UTC  CROP  P11 P11_c01.jpg scan_box=540,1434,833,1548 size=700x272
2026-12-03 15:28:21 UTC  CROP  P12 P12_c01.jpg scan_box=1131,1418,1251,1482 size=700x373
2026-12-03 15:28:22 UTC  CROP  P14 P14_c01.jpg scan_box=1536,1388,1664,1459 size=700x388
2026-12-03 15:29:18 UTC  CROP  P16 P16_c01.jpg scan_box=609,1539,810,1621 size=700x286
2026-12-03 15:29:18 UTC  CROP  P18 P18_c01.jpg scan_box=1044,1547,1101,1612 size=614x700
2026-12-03 15:29:19 UTC  CROP  P20 P20_c01.jpg scan_box=710,1704,1277,1792 size=700x109
2026-12-03 15:29:20 UTC  CROP  P22 P22_c01.jpg scan_box=1008,1783,1166,1851 size=700x301
2026-12-03 15:29:20 UTC  CROP  P23 P23_c01.jpg scan_box=593,1905,830,1988 size=700x245
2026-12-03 15:29:21 UTC  CROP  P27 P27_c01.jpg scan_box=702,1993,1175,2109 size=700x172
2026-12-03 15:29:21 UTC  CROP  P08 P08_c03.jpg scan_box=503,1272,701,1347 size=700x265
2026-12-03 15:29:22 UTC  CROP  P08 P08_c04.jpg scan_box=1264,1243,1495,1319 size=700x230
2026-12-03 15:30:35 UTC  READINGS  places=17 letters=17 seen_sha256=21b931e67a7af6f2296467ac3c437b75a6a8939b0cb09f94859dd1c7601821dc
2026-12-03 15:32:46 UTC  CROP  X02 X02_c01.jpg scan_box=610,1909,832,1996 size=700x274 on=G04
2026-12-03 15:34:03 UTC  APPLY  places=17 changed=15 page_sha256=669e1648d815ca27f1801f611bb1f319a6b5d71268d3daa20d27ead9e6099a3c answers_sha256=7febfb907e59f9148510e896d9935f68505d2e2f275425cd826641bb63d00349 unknown_commands=0
2026-12-03 15:34:03 UTC  DONE  all conditions hold
```
