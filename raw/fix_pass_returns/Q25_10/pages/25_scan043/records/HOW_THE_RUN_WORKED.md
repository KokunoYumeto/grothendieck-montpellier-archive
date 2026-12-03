# How the run worked: Q25_10_25_043

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q25_10_25_043

Page: cote 25, scan 43. Written by tools/done.py from out/progress.log, 2026-12-03 15:44:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:37:38 UTC  PLACES  places=6 pictures=5 his=0 placed_by_map=15
2026-12-03 15:39:01 UTC  CROP  P01 P01_c01.jpg scan_box=398,135,562,206 size=700x303
2026-12-03 15:39:01 UTC  CROP  P02 P02_c01.jpg scan_box=1434,178,1665,251 size=700x221
2026-12-03 15:39:02 UTC  CROP  P04 P04_c01.jpg scan_box=946,270,1031,351 size=700x667
2026-12-03 15:39:02 UTC  CROP  P09 P09_c01.jpg scan_box=220,1377,571,1490 size=700x225
2026-12-03 15:39:03 UTC  CROP  P09 P09_c02.jpg scan_box=969,839,1178,980 size=700x472
2026-12-03 15:39:03 UTC  CROP  P09 P09_c03.jpg scan_box=828,1215,1177,1338 size=700x247
2026-12-03 15:39:04 UTC  CROP  P09 P09_c04.jpg scan_box=1266,1156,1344,1229 size=700x655
2026-12-03 15:39:04 UTC  CROP  P11 P11_c01.jpg scan_box=473,1868,549,1922 size=700x497
2026-12-03 15:39:04 UTC  CROP  P14 P14_c01.jpg scan_box=434,1912,695,1966 size=700x145
2026-12-03 15:39:05 UTC  CROP  X01 X01_c01.jpg scan_box=1030,1857,1426,1916 size=700x104 on=G05
2026-12-03 15:40:31 UTC  READINGS  places=6 letters=6 seen_sha256=db087983734c0328b1a2fdf2609034a5853ad87015dccd7068618ef6cd718c9a
2026-12-03 15:42:28 UTC  CROP  X02 X02_c01.jpg scan_box=1435,176,1662,252 size=700x234 on=G01
2026-12-03 15:44:04 UTC  APPLY  places=6 changed=8 page_sha256=90efa337a86a613e39da1ec8eb6074d999636e31268f66939a662b7f58454f9f answers_sha256=94aef14d3a7cffeba2f64630fa22572dc183f5ded29aa9c219c1e6026e2965d6 unknown_commands=0
2026-12-03 15:44:04 UTC  DONE  all conditions hold
```
