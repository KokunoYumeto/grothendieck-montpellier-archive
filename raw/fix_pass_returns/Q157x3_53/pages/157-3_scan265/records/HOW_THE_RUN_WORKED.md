# How the run worked: Q157x3_53_157-3_265

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_53_157-3_265

Page: cote 157-3, scan 265. Written by tools/done.py from out/progress.log, 2026-12-03 20:44:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 6 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:42:35 UTC  PLACES  places=6 pictures=3 his=0 placed_by_map=17
2026-12-03 20:42:43 UTC  CROP  P01 P01_c01.jpg scan_box=582,365,826,470 size=700x301
2026-12-03 20:42:43 UTC  CROP  P01 P01_c02.jpg scan_box=821,343,1168,462 size=700x240
2026-12-03 20:42:43 UTC  CROP  P02 P02_c01.jpg scan_box=534,553,975,678 size=700x198
2026-12-03 20:42:43 UTC  CROP  P02 P02_c02.jpg scan_box=969,545,1158,650 size=700x389
2026-12-03 20:42:43 UTC  CROP  P02 P02_c03.jpg scan_box=1128,509,1447,643 size=700x294
2026-12-03 20:42:43 UTC  CROP  P07 P07_c01.jpg scan_box=387,1179,536,1285 size=700x498
2026-12-03 20:42:43 UTC  CROP  P08 P08_c01.jpg scan_box=1313,1076,1631,1202 size=700x277
2026-12-03 20:42:43 UTC  CROP  P15 P15_c01.jpg scan_box=1054,1873,1343,1979 size=700x257
2026-12-03 20:42:44 UTC  CROP  P16 P16_c01.jpg scan_box=1443,1849,1621,1962 size=700x444
2026-12-03 20:42:44 UTC  CROP  X01 X01_c01.jpg scan_box=199,83,1621,263 size=700x89 on=page.jpg
2026-12-03 20:42:54 UTC  READINGS  places=6 letters=6 seen_sha256=3e9688148cca143d7be7f4f01727764de96f1793938c241553130cb97fdc2131
2026-12-03 20:43:16 UTC  APPLY  places=6 changed=6 page_sha256=1f492fb607da73f6e3b91ceb1e9695c8dd7c0dced3f86c12762a57dd27af7d04 answers_sha256=ec67eb803446a811a364116109aa2f2da54c5261db34f432ec94e4eff137a4b9 unknown_commands=0
2026-12-03 20:43:16 UTC  DONE  all conditions hold
2026-12-03 20:44:16 UTC  DONE  all conditions hold
```
