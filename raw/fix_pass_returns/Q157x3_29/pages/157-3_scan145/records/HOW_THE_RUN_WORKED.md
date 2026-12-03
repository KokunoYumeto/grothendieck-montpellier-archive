# How the run worked: Q157x3_29_157-3_145

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_29_157-3_145

Page: cote 157-3, scan 145. Written by tools/done.py from out/progress.log, 2026-12-03 20:14:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:11:41 UTC  PLACES  places=6 pictures=5 his=0 placed_by_map=14
2026-12-03 20:11:50 UTC  CROP  P01 P01_c01.jpg scan_box=611,259,920,363 size=700x236
2026-12-03 20:11:50 UTC  CROP  P03 P03_c01.jpg scan_box=171,358,613,534 size=700x279 on=page.jpg
2026-12-03 20:11:50 UTC  CROP  P03 P03_c02.jpg scan_box=258,497,637,713 size=700x399 on=page.jpg
2026-12-03 20:11:50 UTC  CROP  P05 P05_c01.jpg scan_box=1127,540,1358,640 size=700x303
2026-12-03 20:11:50 UTC  CROP  P08 P08_c01.jpg scan_box=281,1250,582,1343 size=700x216
2026-12-03 20:11:50 UTC  CROP  P10 P10_c01.jpg scan_box=919,1277,1465,1385 size=700x138
2026-12-03 20:11:50 UTC  CROP  P13 P13_c01.jpg scan_box=789,1656,1061,1735 size=700x203
2026-12-03 20:12:03 UTC  READINGS  places=6 letters=6 seen_sha256=e544b2f91516057081defe74a51edd928cd52049c3e9443ec2f773fd198008ea
2026-12-03 20:12:08 UTC  CROP  P03 P03_c03.jpg scan_box=425,364,517,430 size=700x502
2026-12-03 20:12:08 UTC  CROP  P10 P10_c02.jpg scan_box=760,1314,923,1397 size=700x356
2026-12-03 20:12:33 UTC  APPLY  places=6 changed=4 page_sha256=a9557863b7ba637cc5f4eebf9084088ff2fffdde45ea45d6dcba9b5d6ee0b78d answers_sha256=6aabe5dbc58df4a29ec24f6346f84e43deb765f8e07016571ca6d15040412f56 unknown_commands=0
2026-12-03 20:12:33 UTC  DONE  all conditions hold
2026-12-03 20:14:28 UTC  DONE  all conditions hold
```
