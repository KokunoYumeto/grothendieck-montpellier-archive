# How the run worked: Q157x5a_19_157-5_620

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_19_157-5_620

Page: cote 157-5, scan 620. Written by tools/done.py from out/progress.log, 2026-12-03 15:53:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:48:07 UTC  PLACES  places=8 pictures=3 his=0 placed_by_map=16
2026-12-03 15:48:55 UTC  CROP  P02 P02_c01.jpg scan_box=1161,79,1229,162 size=573x700
2026-12-03 15:48:55 UTC  CROP  P03 P03_c01.jpg scan_box=429,235,887,378 size=700x219
2026-12-03 15:48:55 UTC  CROP  P03 P03_c02.jpg scan_box=389,415,577,506 size=700x339
2026-12-03 15:48:56 UTC  CROP  P04 P04_c01.jpg scan_box=713,1126,859,1225 size=700x475
2026-12-03 15:48:56 UTC  CROP  P05 P05_c01.jpg scan_box=775,1168,1167,1302 size=700x239
2026-12-03 15:48:56 UTC  CROP  P07 P07_c01.jpg scan_box=916,1605,1204,1736 size=700x318 on=G03
2026-12-03 15:48:56 UTC  CROP  P07 P07_c02.jpg scan_box=463,1671,725,1787 size=700x310 on=G03
2026-12-03 15:48:57 UTC  CROP  P09 P09_c01.jpg scan_box=501,1953,836,2066 size=700x236
2026-12-03 15:48:57 UTC  CROP  P09 P09_c02.jpg scan_box=881,1893,1126,2005 size=700x320
2026-12-03 15:48:57 UTC  CROP  P12 P12_c01.jpg scan_box=471,2136,662,2239 size=700x377
2026-12-03 15:48:57 UTC  CROP  P14 P14_c01.jpg scan_box=1264,2077,1454,2179 size=700x376
2026-12-03 15:50:35 UTC  READINGS  places=8 letters=8 seen_sha256=5f66c8285e2a7f79029ed2032abca7231f359541548d1be99ea3b62c4a1a1f2c
2026-12-03 15:52:06 UTC  CROP  P03 P03_c03.jpg scan_box=735,287,872,359 size=700x368
2026-12-03 15:52:06 UTC  CROP  X01 X01_c01.jpg scan_box=1265,1004,1374,1077 size=700x469 on=G02
2026-12-03 15:53:45 UTC  APPLY  places=8 changed=8 page_sha256=fa7520655059d9ccc953f15873c04dc837b17cbc34a460f5f659b627371eaca8 answers_sha256=11d9ae94a750df4db108aecc1738114c5a458150af23f6d00267f76311c46103 unknown_commands=0
2026-12-03 15:53:45 UTC  DONE  all conditions hold
```
