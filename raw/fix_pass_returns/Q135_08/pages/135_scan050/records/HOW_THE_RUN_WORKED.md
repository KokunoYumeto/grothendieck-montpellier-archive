# How the run worked: Q135_08_135_050

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q135_08_135_050

Page: cote 135, scan 50. Written by tools/done.py from out/progress.log, 2026-12-03 08:27:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:12:21 UTC  PLACES  places=7 pictures=8 his=0 placed_by_map=35
2026-12-03 08:13:15 UTC  CROP  P01 P01_c01.jpg scan_box=1307,175,1368,240 size=657x700
2026-12-03 08:13:15 UTC  CROP  P01 P01_c02.jpg scan_box=1384,186,1551,245 size=700x247
2026-12-03 08:13:15 UTC  CROP  P03 P03_c01.jpg scan_box=777,336,839,389 size=700x598
2026-12-03 08:13:15 UTC  CROP  P11 P11_c01.jpg scan_box=750,782,850,851 size=700x483
2026-12-03 08:13:15 UTC  CROP  P11 P11_c02.jpg scan_box=794,946,849,1009 size=611x700
2026-12-03 08:13:15 UTC  CROP  P13 P13_c01.jpg scan_box=505,1089,561,1149 size=653x700
2026-12-03 08:13:16 UTC  CROP  P14 P14_c01.jpg scan_box=662,1226,860,1300 size=700x262
2026-12-03 08:13:16 UTC  CROP  P17 P17_c01.jpg scan_box=1471,1359,1662,1419 size=700x220
2026-12-03 08:13:16 UTC  CROP  P17 P17_c02.jpg scan_box=168,1439,311,1497 size=700x284
2026-12-03 08:13:16 UTC  CROP  P35 P35_c01.jpg scan_box=1273,2370,1547,2442 size=700x184
2026-12-03 08:14:01 UTC  READINGS  places=7 letters=14 seen_sha256=fd0ab875ddb838cca6a7ce63a6efe5c9e0a19ddba224853f61a04aecaeafb43e
2026-12-03 08:15:15 UTC  CROP  P30 P30_c01.jpg scan_box=733,2096,901,2201 size=700x438
2026-12-03 08:16:12 UTC  APPLY  places=7 changed=2 page_sha256=12bcce56274ec9e7326002791720dc4a51cdc1cb9ed19078fcadf194ac3c19cd answers_sha256=93165052f10ca2c23b04a21ff763ca23909c1c471d7a5a80d14328e7c3939889 unknown_commands=0
2026-12-03 08:16:12 UTC  DONE  all conditions hold
2026-12-03 08:27:35 UTC  APPLY  places=7 changed=2 page_sha256=12bcce56274ec9e7326002791720dc4a51cdc1cb9ed19078fcadf194ac3c19cd answers_sha256=14062c2e00872c1faadda9254a0252f1504078afa3911e36f86e37714308f8b6 unknown_commands=0
2026-12-03 08:27:35 UTC  DONE  all conditions hold
```
