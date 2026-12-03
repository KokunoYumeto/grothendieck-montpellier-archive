# How the run worked: Q157x2_07_157-2_032

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_07_157-2_032

Page: cote 157-2, scan 32. Written by tools/done.py from out/progress.log, 2026-12-03 15:34:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:30:48 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=16
2026-12-03 15:31:34 UTC  CROP  P01 P01_c01.jpg scan_box=562,188,724,285 size=700x419
2026-12-03 15:31:36 UTC  CROP  P03 P03_c01.jpg scan_box=553,558,734,624 size=700x255
2026-12-03 15:31:37 UTC  CROP  P04 P04_c01.jpg scan_box=573,657,781,765 size=700x363
2026-12-03 15:31:38 UTC  CROP  P05 P05_c01.jpg scan_box=719,886,869,966 size=700x373
2026-12-03 15:31:39 UTC  CROP  P05 P05_c02.jpg scan_box=1092,877,1273,1006 size=700x499
2026-12-03 15:31:40 UTC  CROP  P06 P06_c01.jpg scan_box=771,1045,923,1116 size=700x327
2026-12-03 15:31:42 UTC  CROP  P07 P07_c01.jpg scan_box=1048,1022,1266,1104 size=700x263
2026-12-03 15:31:43 UTC  CROP  P09 P09_c01.jpg scan_box=808,1190,1320,1290 size=700x137
2026-12-03 15:31:44 UTC  CROP  P10 P10_c01.jpg scan_box=263,1349,541,1437 size=700x222
2026-12-03 15:31:45 UTC  CROP  P14 P14_c01.jpg scan_box=255,1985,454,2069 size=700x295
2026-12-03 15:32:46 UTC  READINGS  places=9 letters=9 seen_sha256=00b27b6c2f5eef3a007688846c0a8c2444da53b0f5ab3415be7b4310df1a79bc
2026-12-03 15:34:30 UTC  APPLY  places=9 changed=6 page_sha256=f35ec805cfa52452345f6fe190a2ef86a2b75afc9eda4dc77265f5e3c3b273fe answers_sha256=5485ab5c754fef567fb18729cdd0d83887875f3347a74cc0ba9e55840b08ea08 unknown_commands=0
2026-12-03 15:34:30 UTC  DONE  all conditions hold
```
