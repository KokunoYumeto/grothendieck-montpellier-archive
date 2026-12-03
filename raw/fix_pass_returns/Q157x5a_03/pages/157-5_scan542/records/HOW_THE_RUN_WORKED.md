# How the run worked: Q157x5a_03_157-5_542

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_03_157-5_542

Page: cote 157-5, scan 542. Written by tools/done.py from out/progress.log, 2026-12-03 17:51:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| changed, without a close-up | 1 |
| kept, on a close-up | 1 |

Changed without a close-up: P12 (none (G03 x0.75)).

## The log

```
2026-12-03 17:35:04 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=27
2026-12-03 17:36:00 UTC  CROP  P02 P02_c01.jpg scan_box=961,215,1050,289 size=700x582
2026-12-03 17:36:01 UTC  CROP  P03 P03_c01.jpg scan_box=767,304,944,413 size=700x431
2026-12-03 17:36:02 UTC  CROP  P04 P04_c01.jpg scan_box=606,498,727,601 size=700x596
2026-12-03 17:36:02 UTC  CROP  P04 P04_c02.jpg scan_box=794,487,1009,630 size=700x466
2026-12-03 17:36:03 UTC  CROP  P08 P08_c01.jpg scan_box=530,1145,1209,1297 size=700x157
2026-12-03 17:36:04 UTC  CROP  P08 P08_c02.jpg scan_box=898,1121,1660,1301 size=700x165
2026-12-03 17:36:05 UTC  CROP  P08 P08_c03.jpg scan_box=902,1261,1659,1360 size=700x92
2026-12-03 17:36:05 UTC  CROP  P09 P09_c01.jpg scan_box=936,1315,1195,1407 size=700x249
2026-12-03 17:36:06 UTC  CROP  P13 P13_c01.jpg scan_box=645,1517,879,1608 size=700x272
2026-12-03 17:36:07 UTC  CROP  P15 P15_c01.jpg scan_box=216,1727,464,1809 size=700x231
2026-12-03 17:36:08 UTC  CROP  P15 P15_c02.jpg scan_box=617,1685,1021,1807 size=700x211
2026-12-03 17:36:08 UTC  CROP  P17 P17_c01.jpg scan_box=227,1953,487,2048 size=700x256
2026-12-03 17:37:30 UTC  READINGS  places=9 letters=9 seen_sha256=ca4593ed13668e855b02d5636df344785fa4c8561e605bc9680a1e45720d7476
2026-12-03 17:39:31 UTC  APPLY  places=9 changed=8 page_sha256=298abfa536314064d0d08e00ed5c746e2553bface19baaa68d2a32506a300a3e answers_sha256=5cadb6bb45a3a5b136c9b9dac44b5b30c792f87bac7c3459a5b8560075e7294d unknown_commands=0
2026-12-03 17:39:32 UTC  DONE  all conditions hold
2026-12-03 17:46:02 UTC  APPLY  places=9 changed=8 page_sha256=b35c34951b3b49a105f0c776a0140fec33fba8448fa949b80e0fccb38f50484e answers_sha256=83472402b43d3abd5e7cb98cc720581a9e47744b5d6225f35fa96e0ea798e323 unknown_commands=0
2026-12-03 17:46:02 UTC  DONE  all conditions hold
2026-12-03 17:51:37 UTC  DONE  all conditions hold
```
