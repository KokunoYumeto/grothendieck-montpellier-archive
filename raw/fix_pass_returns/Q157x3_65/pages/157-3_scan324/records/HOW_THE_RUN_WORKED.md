# How the run worked: Q157x3_65_157-3_324

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_65_157-3_324

Page: cote 157-3, scan 324. Written by tools/done.py from out/progress.log, 2026-12-03 20:14:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 3 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:11:38 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=19
2026-12-03 20:11:47 UTC  CROP  P02 P02_c01.jpg scan_box=850,97,1089,206 size=700x319
2026-12-03 20:11:48 UTC  CROP  P03 P03_c01.jpg scan_box=207,412,618,563 size=700x257
2026-12-03 20:11:48 UTC  CROP  P04 P04_c01.jpg scan_box=917,430,1432,613 size=700x249
2026-12-03 20:11:48 UTC  CROP  P04 P04_c02.jpg scan_box=1365,403,1677,567 size=700x368
2026-12-03 20:11:48 UTC  CROP  P06 P06_c01.jpg scan_box=1231,816,1576,948 size=700x268
2026-12-03 20:11:48 UTC  CROP  P07 P07_c01.jpg scan_box=809,955,1129,1084 size=700x282
2026-12-03 20:11:48 UTC  CROP  P08 P08_c01.jpg scan_box=559,1171,1136,1311 size=700x170
2026-12-03 20:11:48 UTC  CROP  P10 P10_c01.jpg scan_box=554,1517,933,1625 size=700x199
2026-12-03 20:11:48 UTC  CROP  P16 P16_c01.jpg scan_box=1200,1936,1363,2063 size=700x545
2026-12-03 20:11:48 UTC  CROP  P17 P17_c01.jpg scan_box=1356,1935,1492,2055 size=700x618
2026-12-03 20:11:48 UTC  CROP  P16 P16_c02.jpg scan_box=704,1815,991,2022 size=700x505
2026-12-03 20:12:20 UTC  READINGS  places=9 letters=9 seen_sha256=7f4c90b3ff0de4c74a7bf671259fa96862717298d3e48b611255b839b3754889
2026-12-03 20:12:34 UTC  CROP  X01 X01_c01.jpg scan_box=1158,831,1358,927 size=700x336 on=G02
2026-12-03 20:12:34 UTC  CROP  X02 X02_c01.jpg scan_box=309,451,468,543 size=700x405 on=G02
2026-12-03 20:13:01 UTC  APPLY  places=9 changed=8 page_sha256=8f03ad0e2ea1be5c1e8a28a962c9cedee56664dd814fcc3f720c1cdb61a4b14d answers_sha256=fd950be154435370402e3a7879d6fb941194cfae9795a748677a50383bffb83d unknown_commands=0
2026-12-03 20:13:01 UTC  DONE  all conditions hold
2026-12-03 20:14:58 UTC  DONE  all conditions hold
```
