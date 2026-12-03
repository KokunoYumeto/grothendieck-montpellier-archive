# How the run worked: Q83_08_83_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q83_08_83_005

Page: cote 83, scan 5. Written by tools/done.py from out/progress.log, 2026-12-03 15:34:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 7 |
| low | 5 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:29:14 UTC  PLACES  places=14 pictures=8 his=0 placed_by_map=36
2026-12-03 15:30:16 UTC  CROP  P02 P02_c01.jpg scan_box=811,156,971,230 size=700x324
2026-12-03 15:30:16 UTC  CROP  P03 P03_c01.jpg scan_box=1498,233,1645,289 size=700x267
2026-12-03 15:30:16 UTC  CROP  P03 P03_c02.jpg scan_box=191,288,389,333 size=700x159
2026-12-03 15:30:16 UTC  CROP  P05 P05_c01.jpg scan_box=188,335,321,390 size=700x289
2026-12-03 15:30:17 UTC  CROP  P07 P07_c01.jpg scan_box=929,326,1317,396 size=700x126
2026-12-03 15:30:17 UTC  CROP  P10 P10_c01.jpg scan_box=403,519,458,564 size=700x573
2026-12-03 15:30:17 UTC  CROP  P15 P15_c01.jpg scan_box=787,724,960,779 size=700x223
2026-12-03 15:30:18 UTC  CROP  P17 P17_c01.jpg scan_box=1348,914,1684,1010 size=700x200 on=page.jpg
2026-12-03 15:30:18 UTC  CROP  P19 P19_c01.jpg scan_box=1173,987,1286,1039 size=700x322
2026-12-03 15:30:18 UTC  CROP  P22 P22_c01.jpg scan_box=748,1256,1230,1305 size=700x71
2026-12-03 15:30:19 UTC  CROP  P23 P23_c01.jpg scan_box=647,1530,769,1585 size=700x316
2026-12-03 15:30:19 UTC  CROP  P27 P27_c01.jpg scan_box=918,1846,988,1896 size=700x500
2026-12-03 15:30:19 UTC  CROP  P31 P31_c01.jpg scan_box=1079,1962,1226,2005 size=700x205
2026-12-03 15:30:19 UTC  CROP  P35 P35_c01.jpg scan_box=321,2169,389,2221 size=700x535
2026-12-03 15:30:20 UTC  CROP  P36 P36_c01.jpg scan_box=398,2168,526,2221 size=700x290
2026-12-03 15:31:47 UTC  READINGS  places=14 letters=14 seen_sha256=e6acd81cca028b2668433b2ea144e6edb161c4d120c152b054c8ff4720cc0d5e
2026-12-03 15:33:48 UTC  CROP  X01 X01_c01.jpg scan_box=1281,189,1428,238 size=700x233 on=G01
2026-12-03 15:34:44 UTC  APPLY  places=14 changed=13 page_sha256=611ca74932b510e98a3c2667b8dbcdfe57d17fe60b7cc0110f7a55f94dee746b answers_sha256=87e4f64d53de95aa9f6c879febb8f3cebd21e2f33ee8dcef9fde2ce27a30786c unknown_commands=0
2026-12-03 15:34:44 UTC  DONE  all conditions hold
```
