# How the run worked: Q157x1_06_157-1_029

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_06_157-1_029

Page: cote 157-1, scan 29. Written by tools/done.py from out/progress.log, 2026-12-03 18:25:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:20:27 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=12
2026-12-03 18:21:31 UTC  CROP  P01 P01_c01.jpg scan_box=770,114,851,176 size=700x536
2026-12-03 18:21:31 UTC  CROP  P02 P02_c01.jpg scan_box=765,223,895,317 size=700x506
2026-12-03 18:21:32 UTC  CROP  P03 P03_c01.jpg scan_box=736,520,1098,649 size=700x249
2026-12-03 18:21:32 UTC  CROP  P05 P05_c01.jpg scan_box=637,969,879,1044 size=700x217
2026-12-03 18:21:33 UTC  CROP  P07 P07_c01.jpg scan_box=1264,1187,1375,1252 size=700x410
2026-12-03 18:21:33 UTC  CROP  P09 P09_c01.jpg scan_box=250,1659,447,1774 size=700x409
2026-12-03 18:21:33 UTC  CROP  P09 P09_c02.jpg scan_box=624,1640,726,1719 size=700x542
2026-12-03 18:21:34 UTC  CROP  P12 P12_c01.jpg scan_box=692,2018,1105,2165 size=700x249
2026-12-03 18:21:34 UTC  CROP  P12 P12_c02.jpg scan_box=1203,2048,1365,2126 size=700x337
2026-12-03 18:21:35 UTC  CROP  P12 P12_c03.jpg scan_box=1195,2166,1371,2245 size=700x314
2026-12-03 18:22:28 UTC  READINGS  places=7 letters=7 seen_sha256=8d3e887b60583ce0c5076a75a4b7b8e0c8404bcf6a2b0198251f693fab57169c
2026-12-03 18:23:36 UTC  CROP  P03 P03_c02.jpg scan_box=712,408,884,520 size=700x456
2026-12-03 18:23:37 UTC  CROP  P12 P12_c04.jpg scan_box=955,2123,1002,2168 size=700x670
2026-12-03 18:25:12 UTC  APPLY  places=7 changed=6 page_sha256=1c2ce2af0db46783997a36e32890fa7484398c82007f3ebf98772ae9149aae39 answers_sha256=6863e52c6f106208f186ef89ef2f14e3a5986734f29f173a436570de84d9c4d2 unknown_commands=0
2026-12-03 18:25:13 UTC  DONE  all conditions hold
```
