# How the run worked: Q29_14_29_086

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_14_29_086

Page: cote 29, scan 86. Written by tools/done.py from out/progress.log, 2026-12-03 16:09:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:01:12 UTC  PLACES  places=9 pictures=2 his=0 placed_by_map=9
2026-12-03 16:02:54 UTC  CROP  P01 P01_c01.jpg scan_box=593,73,761,146 size=700x304
2026-12-03 16:02:54 UTC  CROP  P02 P02_c01.jpg scan_box=908,85,1091,161 size=700x291
2026-12-03 16:02:55 UTC  CROP  P03 P03_c01.jpg scan_box=805,184,1036,255 size=700x215
2026-12-03 16:02:55 UTC  CROP  P05 P05_c01.jpg scan_box=347,363,441,443 size=700x596
2026-12-03 16:02:56 UTC  CROP  P06 P06_c01.jpg scan_box=77,320,413,537 size=700x452 on=page
2026-12-03 16:02:56 UTC  CROP  P07 P07_c01.jpg scan_box=1056,461,1375,545 size=700x184
2026-12-03 16:02:57 UTC  CROP  P09 P09_c01.jpg scan_box=1436,541,1595,610 size=700x304
2026-12-03 16:02:58 UTC  CROP  P11 P11_c01.jpg scan_box=533,307,612,359 size=700x461 on=G01
2026-12-03 16:02:58 UTC  CROP  P12 P12_c01.jpg scan_box=1131,352,1242,437 size=700x536 on=G01
2026-12-03 16:04:13 UTC  READINGS  places=9 letters=16 seen_sha256=f2254f088ba8894710f655045caa4a3ec0d61cc59d82a18e71e12b5ddae06369
2026-12-03 16:06:28 UTC  CROP  P03 P03_c02.jpg scan_box=831,196,895,231 size=700x383
2026-12-03 16:06:29 UTC  CROP  X01 X01_c01.jpg scan_box=1363,538,1452,606 size=700x535 on=G02
2026-12-03 16:09:13 UTC  APPLY  places=9 changed=5 page_sha256=ab4d42198ae798a0295aac68f18ef2ca620d262296b1a220b89af0c2997bca00 answers_sha256=45d4c4aadc6b3150520fc87680326a898bb7b80180dc38d76b5818003ef9adfc unknown_commands=0
2026-12-03 16:09:13 UTC  DONE  all conditions hold
2026-12-03 16:09:55 UTC  DONE  all conditions hold
```
