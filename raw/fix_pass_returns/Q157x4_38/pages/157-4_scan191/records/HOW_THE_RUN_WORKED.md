# How the run worked: Q157x4_38_157-4_191

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_38_157-4_191

Page: cote 157-4, scan 191. Written by tools/done.py from out/progress.log, 2026-12-03 16:28:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:10:45 UTC  PLACES  places=9 pictures=3 his=0 placed_by_map=20
2026-12-03 16:11:35 UTC  CROP  P01 P01_c01.jpg scan_box=1184,90,1367,170 size=700x306
2026-12-03 16:11:35 UTC  CROP  P02 P02_c01.jpg scan_box=1249,154,1377,224 size=700x383
2026-12-03 16:11:36 UTC  CROP  P03 P03_c01.jpg scan_box=650,331,1044,494 size=700x290
2026-12-03 16:11:36 UTC  CROP  P06 P06_c01.jpg scan_box=899,832,1205,946 size=700x261
2026-12-03 16:11:36 UTC  CROP  P08 P08_c01.jpg scan_box=547,1099,682,1178 size=700x410
2026-12-03 16:11:36 UTC  CROP  P09 P09_c01.jpg scan_box=871,1045,1011,1141 size=700x480
2026-12-03 16:11:37 UTC  CROP  P10 P10_c01.jpg scan_box=815,1141,1070,1241 size=700x275
2026-12-03 16:11:37 UTC  CROP  P13 P13_c01.jpg scan_box=798,1384,1028,1480 size=700x292
2026-12-03 16:11:37 UTC  CROP  P16 P16_c01.jpg scan_box=571,1841,1028,1967 size=700x193
2026-12-03 16:11:37 UTC  CROP  P16 P16_c02.jpg scan_box=1134,1757,1550,1895 size=700x232
2026-12-03 16:12:47 UTC  CROP  P03 P03_c02.jpg scan_box=903,330,1033,421 size=700x490
2026-12-03 16:13:03 UTC  READINGS  places=9 letters=9 seen_sha256=14bd3824f2ec29a946510712ad5fc3d2dfd882fd93caca8d740006e5575975e6
2026-12-03 16:14:10 UTC  CROP  X01 X01_c01.jpg scan_box=773,569,903,669 size=700x538 on=G01
2026-12-03 16:14:11 UTC  CROP  X02 X02_c01.jpg scan_box=653,868,810,961 size=700x415 on=G02
2026-12-03 16:14:56 UTC  APPLY  places=9 changed=10 page_sha256=7aa2dff8e110f9621841e4f8ce6b369821c37a3ddcc1b6fbe3cffa9d4915427e answers_sha256=224b5f4274b681ce86b5dd2de0a2f47a8c51bc94c09beb9e16a8e444eb2c9ea8 unknown_commands=0
2026-12-03 16:14:56 UTC  DONE  all conditions hold
2026-12-03 16:28:13 UTC  DONE  all conditions hold
```
