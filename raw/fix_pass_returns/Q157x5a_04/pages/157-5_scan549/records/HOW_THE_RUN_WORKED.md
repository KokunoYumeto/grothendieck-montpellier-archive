# How the run worked: Q157x5a_04_157-5_549

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_04_157-5_549

Page: cote 157-5, scan 549. Written by tools/done.py from out/progress.log, 2026-12-03 18:55:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:49:19 UTC  PLACES  places=6 pictures=3 his=0 placed_by_map=14
2026-12-03 18:49:54 UTC  CROP  P01 P01_c01.jpg scan_box=341,99,655,173 size=700x165
2026-12-03 18:49:54 UTC  CROP  P02 P02_c01.jpg scan_box=622,158,1132,314 size=700x214
2026-12-03 18:49:54 UTC  CROP  P03 P03_c01.jpg scan_box=704,351,1067,547 size=700x378
2026-12-03 18:49:54 UTC  CROP  P04 P04_c01.jpg scan_box=439,583,529,659 size=700x591
2026-12-03 18:49:54 UTC  CROP  P07 P07_c01.jpg scan_box=857,931,1193,1048 size=700x244
2026-12-03 18:49:55 UTC  CROP  P13 P13_c01.jpg scan_box=521,1711,701,1820 size=700x424
2026-12-03 18:51:05 UTC  READINGS  places=6 letters=6 seen_sha256=d091a8cf3a38c669432e63f1bc5e1deb9518b6d86c1ce75e875f7f7c84799d3f
2026-12-03 18:51:47 UTC  CROP  X01 X01_c01.jpg scan_box=469,1364,588,1439 size=700x441 on=G02
2026-12-03 18:51:47 UTC  CROP  P06 P06_c01.jpg scan_box=905,604,1477,682 size=700x95 on=G01
2026-12-03 18:54:29 UTC  APPLY  places=6 changed=7 page_sha256=2ca47ac4b5499475651d854a03c29d7d515912570e59c86c80e68416a4854ab1 answers_sha256=4e3aead92e8a0dd000f7b2533d6c1bbb3392ab97eda3d3ecc00ed1a65d2de2d8 unknown_commands=0
2026-12-03 18:54:29 UTC  DONE  all conditions hold
2026-12-03 18:55:55 UTC  DONE  all conditions hold
```
