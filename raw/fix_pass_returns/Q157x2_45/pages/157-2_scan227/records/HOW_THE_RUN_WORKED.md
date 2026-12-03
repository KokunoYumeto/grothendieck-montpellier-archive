# How the run worked: Q157x2_45_157-2_227

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_45_157-2_227

Page: cote 157-2, scan 227. Written by tools/done.py from out/progress.log, 2026-12-03 18:37:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:32:17 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=27
2026-12-03 18:33:22 UTC  CROP  P01 P01_c01.jpg scan_box=733,102,937,166 size=700x220
2026-12-03 18:33:22 UTC  CROP  P02 P02_c01.jpg scan_box=1258,96,1603,166 size=700x142
2026-12-03 18:33:22 UTC  CROP  P05 P05_c01.jpg scan_box=723,474,828,532 size=700x387
2026-12-03 18:33:23 UTC  CROP  P07 P07_c01.jpg scan_box=239,749,438,822 size=700x257
2026-12-03 18:33:23 UTC  CROP  P08 P08_c01.jpg scan_box=690,733,975,803 size=700x172
2026-12-03 18:33:23 UTC  CROP  P09 P09_c01.jpg scan_box=440,809,552,887 size=700x488
2026-12-03 18:33:23 UTC  CROP  P15 P15_c01.jpg scan_box=1047,1250,1476,1344 size=700x153
2026-12-03 18:33:23 UTC  CROP  P24 P24_c01.jpg scan_box=233,2020,449,2090 size=700x227 on=G05
2026-12-03 18:33:23 UTC  CROP  P25 P25_c01.jpg scan_box=463,2030,561,2070 size=700x286 on=G05
2026-12-03 18:34:44 UTC  CROP  X01 X01_c01.jpg scan_box=1010,1986,1155,2093 size=700x517 on=G05
2026-12-03 18:34:45 UTC  READINGS  places=9 letters=9 seen_sha256=50c21a4d73223e5576ce6bbf264a987abf3cf5ba4f760c8906f25d0d4f372eae
2026-12-03 18:35:23 UTC  CROP  X01 X01_c02.jpg scan_box=232,123,339,207 size=700x550 on=G01
2026-12-03 18:37:08 UTC  APPLY  places=9 changed=8 page_sha256=08e9786d449612b2f50c49f56d1e9bef042dabc65a2a8657ffab1587bbecc76c answers_sha256=77d1982a31b593603a4daeef35c23c7eb816a57e0cb26379af064d0c522984dc unknown_commands=0
2026-12-03 18:37:08 UTC  DONE  all conditions hold
2026-12-03 18:37:37 UTC  DONE  all conditions hold
```
