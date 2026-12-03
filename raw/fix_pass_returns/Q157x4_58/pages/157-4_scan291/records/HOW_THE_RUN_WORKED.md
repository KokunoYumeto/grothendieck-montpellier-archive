# How the run worked: Q157x4_58_157-4_291

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_58_157-4_291

Page: cote 157-4, scan 291. Written by tools/done.py from out/progress.log, 2026-12-03 16:29:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:04:06 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=19
2026-12-03 16:04:55 UTC  CROP  P03 P03_c01.jpg scan_box=500,413,653,500 size=700x398
2026-12-03 16:04:55 UTC  CROP  P04 P04_c01.jpg scan_box=704,339,1373,436 size=700x101
2026-12-03 16:04:56 UTC  CROP  P05 P05_c01.jpg scan_box=1134,377,1488,467 size=700x178
2026-12-03 16:04:56 UTC  CROP  P09 P09_c01.jpg scan_box=1205,808,1402,878 size=700x249
2026-12-03 16:04:56 UTC  CROP  P10 P10_c01.jpg scan_box=526,1079,676,1163 size=700x392
2026-12-03 16:04:56 UTC  CROP  P12 P12_c01.jpg scan_box=257,1513,364,1592 size=700x517
2026-12-03 16:04:56 UTC  CROP  P17 P17_c01.jpg scan_box=872,2156,1219,2223 size=700x135
2026-12-03 16:04:57 UTC  CROP  P18 P18_c01.jpg scan_box=1515,2119,1666,2204 size=700x394
2026-12-03 16:06:30 UTC  READINGS  places=8 letters=8 seen_sha256=77bd7f1155867aea5794797e2af9682bd28d1140fb8b7677536712a74069d3c0
2026-12-03 16:07:40 UTC  APPLY  places=8 changed=7 page_sha256=237ce4667026545bb7474678001aba8061135dcab3071187d691ab31b1553b1a answers_sha256=b95b967d37e4da3c321dc59184e63c21f8110f3d77d6117ad2cbba734fee8754 unknown_commands=0
2026-12-03 16:07:40 UTC  DONE  all conditions hold
2026-12-03 16:29:30 UTC  DONE  all conditions hold
```
