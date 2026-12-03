# How the run worked: Q157x4_60_157-4_300

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_60_157-4_300

Page: cote 157-4, scan 300. Written by tools/done.py from out/progress.log, 2026-12-03 17:09:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:02:35 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=25
2026-12-03 17:03:42 UTC  CROP  P01 P01_c01.jpg scan_box=690,18,779,102 size=700x661
2026-12-03 17:03:42 UTC  CROP  P05 P05_c01.jpg scan_box=252,278,515,410 size=700x351
2026-12-03 17:03:43 UTC  CROP  P06 P06_c01.jpg scan_box=1173,234,1409,338 size=700x308
2026-12-03 17:03:43 UTC  CROP  P08 P08_c01.jpg scan_box=369,556,671,717 size=700x373
2026-12-03 17:03:43 UTC  CROP  P09 P09_c01.jpg scan_box=888,544,1190,656 size=700x260
2026-12-03 17:03:44 UTC  CROP  P12 P12_c01.jpg scan_box=274,870,485,988 size=700x391 on=G02
2026-12-03 17:03:44 UTC  CROP  P17 P17_c01.jpg scan_box=1264,1522,1489,1621 size=700x308
2026-12-03 17:03:44 UTC  CROP  P20 P20_c01.jpg scan_box=1486,1757,1654,1851 size=700x392
2026-12-03 17:03:44 UTC  CROP  P23 P23_c01.jpg scan_box=492,1977,825,2067 size=700x189
2026-12-03 17:03:45 UTC  CROP  P27 P27_c01.jpg scan_box=263,570,631,958 size=664x700 on=page.jpg
2026-12-03 17:03:45 UTC  CROP  P27 P27_c02.jpg scan_box=3,782,447,1432 size=478x700 on=page.jpg
2026-12-03 17:05:38 UTC  READINGS  places=10 letters=10 seen_sha256=ca1ae4d038de96d2c42f006bd6515d3ff59fd7242750f93868962d7dd47c25db
2026-12-03 17:07:17 UTC  CROP  P10 P10_c01.jpg scan_box=607,773,747,830 size=700x285 on=G02
2026-12-03 17:07:17 UTC  CROP  X01 X01_c01.jpg scan_box=657,1045,860,1215 size=700x586 on=G02
2026-12-03 17:07:17 UTC  CROP  X02 X02_c01.jpg scan_box=23,418,291,650 size=700x606 on=page.jpg
2026-12-03 17:09:22 UTC  APPLY  places=10 changed=10 page_sha256=d778ebc1145c47fae0996d0f87f87b3afc9ca18581692c25d24e5a0000ff0c75 answers_sha256=a0493222975ae8c75a4b12aa266d0c5b54c34bc06d3937ef202926620e78f769 unknown_commands=0
2026-12-03 17:09:23 UTC  DONE  all conditions hold
```
