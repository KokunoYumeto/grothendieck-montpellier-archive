# How the run worked: Q157x2_68_157-2_342

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_68_157-2_342

Page: cote 157-2, scan 342. Written by tools/done.py from out/progress.log, 2026-12-03 18:39:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:29:31 UTC  PLACES  places=8 pictures=3 his=0 placed_by_map=11
2026-12-03 18:30:27 UTC  CROP  P01 P01_c01.jpg scan_box=385,385,548,473 size=700x378
2026-12-03 18:30:27 UTC  CROP  P02 P02_c01.jpg scan_box=814,466,971,546 size=700x357
2026-12-03 18:30:27 UTC  CROP  P03 P03_c01.jpg scan_box=1166,658,1614,789 size=700x205
2026-12-03 18:30:27 UTC  CROP  P03 P03_c02.jpg scan_box=1199,947,1665,1055 size=700x162
2026-12-03 18:30:28 UTC  CROP  P04 P04_c01.jpg scan_box=1074,1015,1261,1116 size=700x378
2026-12-03 18:30:28 UTC  CROP  P05 P05_c01.jpg scan_box=1336,1083,1441,1171 size=700x587
2026-12-03 18:30:28 UTC  CROP  P07 P07_c01.jpg scan_box=1433,1192,1651,1272 size=700x257
2026-12-03 18:30:28 UTC  CROP  P09 P09_c01.jpg scan_box=612,2028,924,2119 size=700x204
2026-12-03 18:30:28 UTC  CROP  P09 P09_c02.jpg scan_box=989,2024,1231,2105 size=700x234
2026-12-03 18:30:29 UTC  CROP  P10 P10_c01.jpg scan_box=378,2139,465,2194 size=700x443
2026-12-03 18:32:18 UTC  READINGS  places=8 letters=8 seen_sha256=e9a8ac6fde92b02abcf8d4d1862d94882cbca97e245cefc4909a0e0fb755faa8
2026-12-03 18:33:39 UTC  CROP  P09 P09_c03.jpg scan_box=668,2042,726,2103 size=666x700
2026-12-03 18:33:39 UTC  CROP  P09 P09_c04.jpg scan_box=851,2038,929,2095 size=700x512
2026-12-03 18:36:37 UTC  APPLY  places=8 changed=7 page_sha256=9e5d6c7b0945aa9830bb46e8011dceb525262223180dff6bdd85f4acee03e369 answers_sha256=48c160706374596e87e42a659cb1393ea96abc2a4620ac713a535ecef4b67211 unknown_commands=0
2026-12-03 18:36:37 UTC  DONE  all conditions hold
2026-12-03 18:39:49 UTC  DONE  all conditions hold
```
