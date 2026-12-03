# How the run worked: Q157x5_94_157-5_472

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_94_157-5_472

Page: cote 157-5, scan 472. Written by tools/done.py from out/progress.log, 2026-12-03 16:25:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:20:10 UTC  PLACES  places=7 pictures=3 his=0 placed_by_map=11
2026-12-03 16:21:03 UTC  CROP  P02 P02_c01.jpg scan_box=1103,474,1230,571 size=700x535
2026-12-03 16:21:03 UTC  CROP  P05 P05_c01.jpg scan_box=879,1167,1191,1321 size=700x346
2026-12-03 16:21:03 UTC  CROP  P05 P05_c02.jpg scan_box=1325,1166,1595,1280 size=700x296
2026-12-03 16:21:03 UTC  CROP  P06 P06_c01.jpg scan_box=480,1492,804,1624 size=700x285 on=G03
2026-12-03 16:21:04 UTC  CROP  P07 P07_c01.jpg scan_box=245,1611,547,1782 size=700x396 on=G03
2026-12-03 16:21:04 UTC  CROP  P08 P08_c01.jpg scan_box=1067,1663,1204,1832 size=567x700
2026-12-03 16:21:04 UTC  CROP  P09 P09_c01.jpg scan_box=291,1991,511,2119 size=700x407
2026-12-03 16:21:04 UTC  CROP  P11 P11_c01.jpg scan_box=502,2256,667,2341 size=700x361
2026-12-03 16:21:04 UTC  CROP  P11 P11_c02.jpg scan_box=673,2194,1136,2319 size=700x189
2026-12-03 16:21:05 UTC  CROP  P11 P11_c03.jpg scan_box=1184,2163,1576,2293 size=700x232
2026-12-03 16:22:35 UTC  READINGS  places=7 letters=7 seen_sha256=7095a24ca2b79554d183c5a27a0bebff94192d3a6537c700c542984dba9ff641
2026-12-03 16:24:29 UTC  CROP  X01 X01_c01.jpg scan_box=1371,1540,1484,1627 size=700x539 on=G03
2026-12-03 16:25:13 UTC  APPLY  places=7 changed=7 page_sha256=545dc730b428ed84ec3f15e60a25bdb81ab5fd7df306fcf7a97a50b45a217160 answers_sha256=359b74b462897fd8fe60a3f755ab25a8d297efa1c99fd62ae1a8f1ae5d1536a5 unknown_commands=0
2026-12-03 16:25:13 UTC  DONE  all conditions hold
```
