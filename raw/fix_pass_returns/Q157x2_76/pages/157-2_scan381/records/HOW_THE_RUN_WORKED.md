# How the run worked: Q157x2_76_157-2_381

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_76_157-2_381

Page: cote 157-2, scan 381. Written by tools/done.py from out/progress.log, 2026-12-03 18:40:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 2 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:20:32 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=17
2026-12-03 18:21:54 UTC  CROP  P04 P04_c01.jpg scan_box=1230,899,1576,983 size=700x170
2026-12-03 18:21:54 UTC  CROP  P05 P05_c01.jpg scan_box=825,1081,1004,1193 size=700x438
2026-12-03 18:21:54 UTC  CROP  P05 P05_c02.jpg scan_box=974,1104,1133,1224 size=700x528
2026-12-03 18:21:54 UTC  CROP  P06 P06_c01.jpg scan_box=1368,1076,1605,1197 size=700x357
2026-12-03 18:21:54 UTC  CROP  P08 P08_c01.jpg scan_box=1059,1369,1189,1450 size=700x436
2026-12-03 18:21:54 UTC  CROP  P11 P11_c01.jpg scan_box=844,1617,997,1703 size=700x393
2026-12-03 18:21:54 UTC  CROP  P12 P12_c01.jpg scan_box=589,1729,751,1830 size=700x436
2026-12-03 18:21:55 UTC  CROP  P13 P13_c01.jpg scan_box=882,1802,1188,1908 size=700x242
2026-12-03 18:21:55 UTC  CROP  P14 P14_c01.jpg scan_box=1195,1865,1414,1991 size=700x403
2026-12-03 18:21:55 UTC  CROP  P15 P15_c01.jpg scan_box=236,2003,526,2127 size=700x299
2026-12-03 18:21:55 UTC  CROP  P16 P16_c01.jpg scan_box=578,2034,987,2171 size=700x234
2026-12-03 18:21:55 UTC  CROP  P16 P16_c02.jpg scan_box=1048,1993,1658,2140 size=700x169
2026-12-03 18:21:55 UTC  CROP  P16 P16_c03.jpg scan_box=1169,2124,1664,2246 size=700x173
2026-12-03 18:21:56 UTC  CROP  P17 P17_c01.jpg scan_box=1160,2232,1344,2325 size=700x354
2026-12-03 18:23:46 UTC  CROP  P17 P17_c02.jpg scan_box=1167,2149,1322,2309 size=678x700
2026-12-03 18:24:38 UTC  READINGS  places=11 letters=11 seen_sha256=6beee90968ee939d972b859e1341cb612211a5edac3dde0495b4ea1d85f19f7c
2026-12-03 18:25:50 UTC  CROP-REFUSED  P11 used=15 cap=15
2026-12-03 18:25:50 UTC  CROP-REFUSED  P13 used=15 cap=15
2026-12-03 18:28:15 UTC  APPLY  places=11 changed=9 page_sha256=e778f54cec06165df99d898b5f73f25661b6884961aca61e5972777b3df637a8 answers_sha256=9930fdce56c51c87849a712e7e45eb5074231d3ee3be9535a2ff211c9f23aa4f unknown_commands=0
2026-12-03 18:28:15 UTC  DONE  all conditions hold
2026-12-03 18:40:06 UTC  DONE  all conditions hold
```
