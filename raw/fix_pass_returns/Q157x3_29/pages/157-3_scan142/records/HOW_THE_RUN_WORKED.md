# How the run worked: Q157x3_29_157-3_142

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_29_157-3_142

Page: cote 157-3, scan 142. Written by tools/done.py from out/progress.log, 2026-12-03 20:14:28 UTC.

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
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:07:51 UTC  PLACES  places=6 pictures=5 his=0 placed_by_map=13
2026-12-03 20:08:09 UTC  CROP  P01 P01_c01.jpg scan_box=500,225,682,328 size=700x396
2026-12-03 20:08:09 UTC  CROP  P01 P01_c02.jpg scan_box=430,366,702,542 size=700x453
2026-12-03 20:08:09 UTC  CROP  P04 P04_c01.jpg scan_box=576,877,850,1007 size=700x332
2026-12-03 20:08:09 UTC  CROP  P04 P04_c02.jpg scan_box=1000,831,1570,961 size=700x160
2026-12-03 20:08:09 UTC  CROP  P06 P06_c01.jpg scan_box=472,1031,767,1136 size=700x249
2026-12-03 20:08:09 UTC  CROP  P09 P09_c01.jpg scan_box=1132,1685,1479,1773 size=700x178
2026-12-03 20:08:09 UTC  CROP  P12 P12_c01.jpg scan_box=532,2269,757,2344 size=700x233
2026-12-03 20:08:09 UTC  CROP  P13 P13_c01.jpg scan_box=893,2243,1171,2332 size=700x224
2026-12-03 20:08:10 UTC  CROP  X01 X01_c01.jpg scan_box=612,1894,1145,2010 size=700x152 on=G04
2026-12-03 20:08:35 UTC  READINGS  places=6 letters=6 seen_sha256=363d003ea1f2fc9d3c70a3de44a6fbbfda8ff7c50d185c24e4fd33707da83cf8
2026-12-03 20:09:11 UTC  APPLY-STOPPED  out/extra.tsv, row 1: decided_by is empty or the confidence is not high, medium or low.
2026-12-03 20:09:15 UTC  APPLY  places=6 changed=4 page_sha256=091158f49b5e71ec9624ac4d8b1b0208729476aa87efd140ac32c1e26d474fc7 answers_sha256=f60479de125a652ad68b82f1a0342b164af6335ed3d974e982917634514348d8 unknown_commands=0
2026-12-03 20:09:15 UTC  DONE  all conditions hold
2026-12-03 20:14:28 UTC  DONE  all conditions hold
```
