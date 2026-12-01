# How the run worked: FIXB01_70_010

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXB01_70_010

Page: cote 70, scan 10. Written by tools/done.py from out/progress.log, 2026-12-01 11:36:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 11:20:59 UTC  PLACES  places=6 pictures=6 his=0 placed_by_map=0
2026-12-01 11:21:18 UTC  CROP  P01 P01_c01.jpg scan_box=224,65,518,155 size=700x214
2026-12-01 11:21:19 UTC  CROP  P02 P02_c01.jpg scan_box=195,359,795,743 size=700x448 on=page.jpg
2026-12-01 11:21:19 UTC  CROP  P03 P03_c01.jpg scan_box=898,483,1390,580 size=700x138 on=page.jpg
2026-12-01 11:21:20 UTC  CROP  P03 P03_c02.jpg scan_box=890,567,1578,639 size=700x73 on=page.jpg
2026-12-01 11:21:20 UTC  CROP  P03 P03_c03.jpg scan_box=894,639,1678,839 size=700x179 on=page.jpg
2026-12-01 11:21:21 UTC  CROP  P04 P04_c01.jpg scan_box=191,783,795,1303 size=700x603 on=page.jpg
2026-12-01 11:21:35 UTC  CROP  P05 P05_c01.jpg scan_box=191,1338,807,1802 size=700x527 on=page.jpg
2026-12-01 11:21:36 UTC  CROP  P05 P05_c02.jpg scan_box=235,1874,819,2354 size=700x575 on=page.jpg
2026-12-01 11:21:36 UTC  CROP  P05 P05_c03.jpg scan_box=946,2002,1151,2094 size=700x314 on=page.jpg
2026-12-01 11:21:37 UTC  CROP  P06 P06_c01.jpg scan_box=1186,1874,1550,2330 size=559x700 on=page.jpg
2026-12-01 11:21:37 UTC  CROP  P03 P03_c04.jpg scan_box=1378,551,1582,639 size=700x302 on=page.jpg
2026-12-01 11:21:38 UTC  CROP  P04 P04_c02.jpg scan_box=583,979,735,1175 size=543x700 on=page.jpg
2026-12-01 11:22:05 UTC  CROP  P05 P05_c04.jpg scan_box=575,2182,719,2286 size=700x506 on=page.jpg
2026-12-01 11:22:06 UTC  CROP  P02 P02_c02.jpg scan_box=155,351,284,528 size=510x700 on=page.jpg
2026-12-01 11:22:06 UTC  CROP  P01 P01_c02.jpg scan_box=203,139,771,336 size=700x243 on=page.jpg
2026-12-01 11:22:07 UTC  CROP  P03 P03_c05.jpg scan_box=1062,719,1378,831 size=700x248 on=page.jpg
2026-12-01 11:22:07 UTC  CROP  P02 P02_c03.jpg scan_box=563,655,811,743 size=700x248 on=page.jpg
2026-12-01 11:22:36 UTC  READINGS  places=6 letters=12 seen_sha256=5a9519462f0893c43e59f7e740c882a695792494a9b375431f3b52b87a279bb8
2026-12-01 11:23:29 UTC  APPLY  places=6 changed=2 page_sha256=0c39ec8a025657705f236c489956caf51910fd1b8d76e81a53c3a67c524e1d0f answers_sha256=94956b08ac837034179cc262fdcd0aa58aa98deccbde608cca7663b32231f9ec unknown_commands=0
2026-12-01 11:23:40 UTC  DONE  all conditions hold
2026-12-01 11:36:39 UTC  DONE  all conditions hold
```
