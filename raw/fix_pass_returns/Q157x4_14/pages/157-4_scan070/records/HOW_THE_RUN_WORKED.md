# How the run worked: Q157x4_14_157-4_070

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_14_157-4_070

Page: cote 157-4, scan 70. Written by tools/done.py from out/progress.log, 2026-12-03 17:34:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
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
2026-12-03 17:23:52 UTC  PLACES  places=6 pictures=5 his=0 placed_by_map=14
2026-12-03 17:24:57 UTC  CROP  P01 P01_c01.jpg scan_box=955,82,1049,169 size=700x648
2026-12-03 17:24:57 UTC  CROP  P08 P08_c01.jpg scan_box=717,1058,1173,1163 size=700x161
2026-12-03 17:24:58 UTC  CROP  P08 P08_c02.jpg scan_box=1126,1007,1541,1115 size=700x182
2026-12-03 17:24:58 UTC  CROP  P09 P09_c01.jpg scan_box=1066,1102,1238,1195 size=700x378
2026-12-03 17:24:59 UTC  CROP  P10 P10_c01.jpg scan_box=480,1367,843,1805 size=580x700
2026-12-03 17:24:59 UTC  CROP  P10 P10_c02.jpg scan_box=799,1328,1335,1713 size=700x503
2026-12-03 17:25:00 UTC  CROP  P14 P14_c01.jpg scan_box=835,2218,1054,2303 size=700x272
2026-12-03 17:25:00 UTC  CROP  P15 P15_c01.jpg scan_box=9,352,547,862 size=700x664 on=G02
2026-12-03 17:25:01 UTC  CROP  P15 P15_c02.jpg scan_box=7,793,549,1285 size=700x635 on=G02
2026-12-03 17:26:52 UTC  READINGS  places=6 letters=6 seen_sha256=0a3f53f798686e509c8cd6ed947b55add2a6672e0199e33926a2194d4c3b528f
2026-12-03 17:29:00 UTC  APPLY  places=6 changed=6 page_sha256=3b324bb0f79464e4365c6858613a47680dee0864594470d1ee654359103dda0c answers_sha256=b4a12cdb1f90f790784718f140ba8b9fd3dd8effaa76aacd1d23d3b52b219870 unknown_commands=0
2026-12-03 17:29:00 UTC  DONE  all conditions hold
2026-12-03 17:34:35 UTC  DONE  all conditions hold
```
