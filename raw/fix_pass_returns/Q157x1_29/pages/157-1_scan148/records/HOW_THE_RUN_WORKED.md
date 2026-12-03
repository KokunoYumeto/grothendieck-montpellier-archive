# How the run worked: Q157x1_29_157-1_148

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_29_157-1_148

Page: cote 157-1, scan 148. Written by tools/done.py from out/progress.log, 2026-12-03 16:41:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 4 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:26:49 UTC  PLACES  places=12 pictures=6 his=0 placed_by_map=37
2026-12-03 16:27:41 UTC  CROP  P01 P01_c01.jpg scan_box=443,46,604,154 size=700x470
2026-12-03 16:27:41 UTC  CROP  P04 P04_c01.jpg scan_box=1118,192,1203,247 size=700x453
2026-12-03 16:27:41 UTC  CROP  P06 P06_c01.jpg scan_box=1389,190,1483,248 size=700x432
2026-12-03 16:27:42 UTC  CROP  P11 P11_c01.jpg scan_box=706,594,1024,663 size=700x152
2026-12-03 16:27:42 UTC  CROP  P11 P11_c02.jpg scan_box=1118,594,1442,656 size=700x134
2026-12-03 16:27:42 UTC  CROP  P15 P15_c01.jpg scan_box=209,955,434,1012 size=700x177
2026-12-03 16:27:42 UTC  CROP  P18 P18_c01.jpg scan_box=1252,1020,1380,1084 size=700x350
2026-12-03 16:27:42 UTC  CROP  P19 P19_c01.jpg scan_box=462,1169,1036,1273 size=700x127
2026-12-03 16:27:42 UTC  CROP  P21 P21_c01.jpg scan_box=946,1334,1174,1399 size=700x200
2026-12-03 16:27:43 UTC  CROP  P24 P24_c01.jpg scan_box=415,1521,654,1581 size=700x176 on=G05
2026-12-03 16:27:43 UTC  CROP  P25 P25_c01.jpg scan_box=777,1485,903,1564 size=700x439 on=G05
2026-12-03 16:27:43 UTC  CROP  P26 P26_c01.jpg scan_box=500,1578,1113,1670 size=700x105
2026-12-03 16:27:43 UTC  CROP  P26 P26_c02.jpg scan_box=1106,1563,1428,1664 size=700x220
2026-12-03 16:27:43 UTC  CROP  P29 P29_c01.jpg scan_box=758,1822,1269,1929 size=700x147
2026-12-03 16:27:43 UTC  CROP  P29 P29_c02.jpg scan_box=1314,1815,1664,1978 size=700x326
2026-12-03 16:28:55 UTC  READINGS  places=12 letters=12 seen_sha256=96475c9f911564f1c0498182ded14e715ee79e474ef0a4bf162885d0ce4c38ac
2026-12-03 16:30:15 UTC  CROP  X01 X01_c01.jpg scan_box=463,2236,802,2302 size=700x136 on=G06
2026-12-03 16:31:14 UTC  APPLY  places=12 changed=9 page_sha256=f6088483ccc256ba280986285c90d353bdf88576c1fdb8785ccca3fed9244eca answers_sha256=34a1bad8a8c62ea2ddbf67a801927029cdcbebf336e1588e35e16b8ff4fca911 unknown_commands=0
2026-12-03 16:31:14 UTC  DONE  all conditions hold
2026-12-03 16:41:59 UTC  DONE  all conditions hold
```
