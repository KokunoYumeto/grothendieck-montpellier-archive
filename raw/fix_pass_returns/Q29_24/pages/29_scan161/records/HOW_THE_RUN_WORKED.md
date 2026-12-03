# How the run worked: Q29_24_29_161

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_24_29_161

Page: cote 29, scan 161. Written by tools/done.py from out/progress.log, 2026-12-03 12:25:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 3 |
| SKELETON | 3 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:23:48 UTC  PLACES  places=9 pictures=1 his=0 placed_by_map=9
2026-12-03 12:24:18 UTC  CROP  P01 P01_c01.jpg scan_box=278,67,482,159 size=700x316
2026-12-03 12:24:18 UTC  CROP  P02 P02_c01.jpg scan_box=1087,93,1405,171 size=700x172
2026-12-03 12:24:18 UTC  CROP  P03 P03_c01.jpg scan_box=1491,93,1601,169 size=700x484
2026-12-03 12:24:18 UTC  CROP  P04 P04_c01.jpg scan_box=804,184,971,265 size=700x340
2026-12-03 12:24:19 UTC  CROP  P05 P05_c01.jpg scan_box=967,181,1195,268 size=700x267
2026-12-03 12:24:19 UTC  CROP  P06 P06_c01.jpg scan_box=496,261,980,345 size=700x121
2026-12-03 12:24:19 UTC  CROP  P07 P07_c01.jpg scan_box=316,356,437,408 size=700x301
2026-12-03 12:24:19 UTC  CROP  P08 P08_c01.jpg scan_box=462,355,747,438 size=700x204
2026-12-03 12:24:19 UTC  CROP  P09 P09_c01.jpg scan_box=1102,365,1334,439 size=700x223
2026-12-03 12:24:19 UTC  CROP  X01 X01_c01.jpg scan_box=1599,93,1670,170 size=645x700 on=G01
2026-12-03 12:24:48 UTC  READINGS  places=9 letters=18 seen_sha256=750ef65608497dea2d62813991afcbee3c2ef4b3d480a20739eaedfdcf1562e7
2026-12-03 12:25:15 UTC  CROP  P09 P09_c02.jpg scan_box=1243,360,1666,448 size=700x146
2026-12-03 12:25:47 UTC  APPLY  places=9 changed=4 page_sha256=cea03c77dc25e83f51a8a76f9298c4bf672d61461f82b96ef07e90b06cb7bd59 answers_sha256=3bd2d9c8e01013a307c61b0ecad9a71201ccfca9a2ea79d5b9893016616db43b unknown_commands=0
2026-12-03 12:25:47 UTC  DONE  all conditions hold
```
