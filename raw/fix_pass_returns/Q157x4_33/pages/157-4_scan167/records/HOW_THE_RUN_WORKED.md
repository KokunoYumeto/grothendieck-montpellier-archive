# How the run worked: Q157x4_33_157-4_167

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_33_157-4_167

Page: cote 157-4, scan 167. Written by tools/done.py from out/progress.log, 2026-12-03 16:03:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:41:15 UTC  PLACES  places=6 pictures=4 his=0 placed_by_map=23
2026-12-03 15:42:01 UTC  CROP  P04 P04_c01.jpg scan_box=466,388,557,471 size=700x638
2026-12-03 15:42:01 UTC  CROP  P07 P07_c01.jpg scan_box=690,454,781,534 size=700x615
2026-12-03 15:42:02 UTC  CROP  P16 P16_c01.jpg scan_box=872,1175,1082,1258 size=700x277
2026-12-03 15:42:02 UTC  CROP  P17 P17_c01.jpg scan_box=545,1276,951,1398 size=700x210
2026-12-03 15:42:02 UTC  CROP  P17 P17_c02.jpg scan_box=988,1228,1236,1341 size=700x319
2026-12-03 15:42:03 UTC  CROP  P17 P17_c03.jpg scan_box=1236,1184,1492,1290 size=700x290
2026-12-03 15:42:03 UTC  CROP  P22 P22_c01.jpg scan_box=1236,1893,1354,1940 size=700x279 on=G04
2026-12-03 15:42:03 UTC  CROP  P23 P23_c01.jpg scan_box=522,2117,604,2197 size=700x683
2026-12-03 15:43:15 UTC  READINGS  places=6 letters=6 seen_sha256=fa6465896b0d7516edf8f6ee250c91697a098b04a91dd992133310d5344c2c99
2026-12-03 15:44:05 UTC  CROP  X01 X01_c01.jpg scan_box=623,899,720,982 size=700x599 on=G02
2026-12-03 15:44:05 UTC  CROP  X02 X02_c01.jpg scan_box=1430,1361,1517,1444 size=700x668 on=G03
2026-12-03 15:44:05 UTC  CROP  X03 X03_c01.jpg scan_box=1458,1858,1550,1920 size=700x472 on=G04
2026-12-03 15:45:25 UTC  APPLY  places=6 changed=7 page_sha256=b28748980c471c1e0d77681a84f9c26403205d5193b81cbd33be17175404f869 answers_sha256=4d2386139fa9918e623b7d9792ede3610a70761b7f2eb93303db9f5caa658270 unknown_commands=0
2026-12-03 15:45:25 UTC  DONE  all conditions hold
2026-12-03 16:03:01 UTC  DONE  all conditions hold
```
