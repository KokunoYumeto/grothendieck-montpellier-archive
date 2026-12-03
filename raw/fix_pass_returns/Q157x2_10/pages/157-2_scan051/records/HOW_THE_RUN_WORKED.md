# How the run worked: Q157x2_10_157-2_051

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_10_157-2_051

Page: cote 157-2, scan 51. Written by tools/done.py from out/progress.log, 2026-12-03 17:20:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:09:49 UTC  PLACES  places=5 pictures=5 his=0 placed_by_map=17
2026-12-03 17:10:35 UTC  CROP  P02 P02_c01.jpg scan_box=1397,199,1552,268 size=700x312
2026-12-03 17:10:35 UTC  CROP  P03 P03_c01.jpg scan_box=804,297,1111,378 size=700x185
2026-12-03 17:10:35 UTC  CROP  P10 P10_c01.jpg scan_box=237,1095,421,1201 size=700x403
2026-12-03 17:10:36 UTC  CROP  P10 P10_c02.jpg scan_box=488,1083,651,1170 size=700x374
2026-12-03 17:10:36 UTC  CROP  P13 P13_c01.jpg scan_box=665,2014,895,2097 size=700x253
2026-12-03 17:10:36 UTC  CROP  P17 P17_c01.jpg scan_box=740,2233,951,2299 size=700x219
2026-12-03 17:10:36 UTC  CROP  P14 P14_c01.jpg scan_box=628,2120,753,2204 size=700x470
2026-12-03 17:10:36 UTC  CROP  P16 P16_c01.jpg scan_box=336,2198,703,2289 size=700x174
2026-12-03 17:11:40 UTC  READINGS  places=5 letters=5 seen_sha256=dd8c8c99b3b010cd5eec0b410bf10c9fc124edaf0261e12be29903c641988a99
2026-12-03 17:13:30 UTC  APPLY  places=5 changed=4 page_sha256=881d79faf35179aa94817d794fa846ea870d8315c1704e6d0c8e0aaa65732268 answers_sha256=8724dc2f5187bfc66c648c683d3edeb00ec8f34c8923fad31c719551ad171f88 unknown_commands=0
2026-12-03 17:13:30 UTC  DONE  all conditions hold
2026-12-03 17:20:46 UTC  DONE  all conditions hold
```
