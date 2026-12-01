# How the run worked: FIXA09_43_043

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA09_43_043

Page: cote 43, scan 43. Written by tools/done.py from out/progress.log, 2026-12-01 10:44:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:10:56 UTC  PLACES  places=6 pictures=2 his=0 placed_by_map=0
2026-12-01 10:11:14 UTC  CROP  P01 P01_c01.jpg scan_box=308,100,537,214 size=700x348
2026-12-01 10:11:14 UTC  CROP  P01 P01_c02.jpg scan_box=565,202,825,357 size=700x417
2026-12-01 10:11:14 UTC  CROP  P01 P01_c03.jpg scan_box=565,106,1025,221 size=700x175
2026-12-01 10:11:15 UTC  CROP  P02 P02_c01.jpg scan_box=607,415,790,521 size=700x405
2026-12-01 10:11:15 UTC  CROP  P02 P02_c02.jpg scan_box=1085,424,1365,544 size=700x300
2026-12-01 10:11:15 UTC  CROP  P02 P02_c03.jpg scan_box=1258,489,1595,624 size=700x280
2026-12-01 10:11:23 UTC  CROP  P03 P03_c01.jpg scan_box=83,937,777,1071 size=700x135 on=page
2026-12-01 10:11:23 UTC  CROP  P03 P03_c02.jpg scan_box=445,1059,742,1235 size=700x415 on=page
2026-12-01 10:11:23 UTC  CROP  P04 P04_c01.jpg scan_box=879,845,1089,1033 size=700x627 on=page
2026-12-01 10:11:23 UTC  CROP  P05 P05_c01.jpg scan_box=571,1249,1100,1383 size=700x177 on=page
2026-12-01 10:11:23 UTC  CROP  P06 P06_c01.jpg scan_box=277,1510,462,1634 size=700x469
2026-12-01 10:11:23 UTC  CROP  P06 P06_c02.jpg scan_box=590,1474,839,1609 size=700x380
2026-12-01 10:11:31 UTC  CROP  P06 P06_c03.jpg scan_box=944,1464,1253,1605 size=700x319
2026-12-01 10:11:31 UTC  CROP  P06 P06_c04.jpg scan_box=287,1622,542,1747 size=700x343
2026-12-01 10:11:31 UTC  CROP  P06 P06_c05.jpg scan_box=567,1627,956,1768 size=700x254 on=page
2026-12-01 10:11:31 UTC  CROP  P06 P06_c06.jpg scan_box=963,1558,1409,1734 size=700x276 on=page
2026-12-01 10:11:32 UTC  CROP  P02 P02_c04.jpg scan_box=323,544,693,690 size=700x276 on=page
2026-12-01 10:11:32 UTC  CROP  P02 P02_c05.jpg scan_box=373,598,1451,846 size=700x161 on=page
2026-12-01 10:11:50 UTC  READINGS  places=6 letters=11 seen_sha256=f33c6681dd18f3632aa62cd43c4c39ed3c0dc1b9f4b0568562f758890fc14e26
2026-12-01 10:12:17 UTC  APPLY  places=6 changed=4 page_sha256=2b5eac3888fc4bf7df98b4856e750fb323e84d712d02074c52dd2d4896d31526 answers_sha256=c89e45e164543ed5f646b9b7fb4fadc1bf4a38f7244d02e8ce398b7dc7377080 unknown_commands=0
2026-12-01 10:12:30 UTC  DONE  all conditions hold
2026-12-01 10:44:09 UTC  DONE  all conditions hold
```
