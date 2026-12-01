# How the run worked: FIXB02_70_018

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXB02_70_018

Page: cote 70, scan 18. Written by tools/done.py from out/progress.log, 2026-12-01 15:38:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:16:05 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=13
2026-12-01 15:16:29 UTC  CROP  P01 P01_c01.jpg scan_box=314,30,580,117 size=700x229
2026-12-01 15:16:29 UTC  CROP  P01 P01_c02.jpg scan_box=771,45,1012,118 size=700x212
2026-12-01 15:16:29 UTC  CROP  P01 P01_c03.jpg scan_box=322,128,524,190 size=700x215
2026-12-01 15:16:29 UTC  CROP  P01 P01_c04.jpg scan_box=329,197,581,266 size=700x192
2026-12-01 15:16:29 UTC  CROP  P01 P01_c05.jpg scan_box=1172,133,1428,218 size=700x232
2026-12-01 15:16:29 UTC  CROP  P02 P02_c01.jpg scan_box=326,321,437,389 size=700x429
2026-12-01 15:16:29 UTC  CROP  P03 P03_c01.jpg scan_box=595,291,943,389 size=700x197
2026-12-01 15:16:29 UTC  CROP  P04 P04_c01.jpg scan_box=506,507,728,588 size=700x255
2026-12-01 15:16:30 UTC  CROP  P04 P04_c02.jpg scan_box=509,591,811,660 size=700x160
2026-12-01 15:16:30 UTC  CROP  P05 P05_c01.jpg scan_box=536,676,640,743 size=700x451
2026-12-01 15:16:30 UTC  CROP  P06 P06_c01.jpg scan_box=418,780,503,860 size=700x659
2026-12-01 15:16:30 UTC  CROP  P08 P08_c01.jpg scan_box=534,976,1035,1074 size=700x137
2026-12-01 15:16:30 UTC  CROP  P11 P11_c01.jpg scan_box=568,1164,814,1256 size=700x262
2026-12-01 15:16:30 UTC  CROP  P11 P11_c02.jpg scan_box=840,1155,1158,1254 size=700x218
2026-12-01 15:16:30 UTC  CROP  P12 P12_c01.jpg scan_box=297,1308,628,1413 size=700x222
2026-12-01 15:16:31 UTC  CROP  P12 P12_c02.jpg scan_box=697,1321,1073,1413 size=700x171
2026-12-01 15:16:31 UTC  CROP  P13 P13_c01.jpg scan_box=969,1398,1204,1482 size=700x250
2026-12-01 15:16:31 UTC  CROP  P14 P14_c01.jpg scan_box=609,1491,996,1580 size=700x161
2026-12-01 15:16:31 UTC  CROP  P15 P15_c01.jpg scan_box=1132,1589,1466,1680 size=700x191
2026-12-01 15:16:31 UTC  CROP  P16 P16_c01.jpg scan_box=513,1823,663,1888 size=700x303
2026-12-01 15:16:31 UTC  CROP  P16 P16_c02.jpg scan_box=685,1776,867,1919 size=700x550
2026-12-01 15:16:31 UTC  CROP  P16 P16_c03.jpg scan_box=876,1879,1278,1982 size=700x179
2026-12-01 15:16:32 UTC  CROP  P16 P16_c04.jpg scan_box=1265,1879,1552,1990 size=700x271
2026-12-01 15:16:32 UTC  CROP  P16 P16_c05.jpg scan_box=1010,1980,1170,2106 size=700x551
2026-12-01 15:16:32 UTC  CROP  P16 P16_c06.jpg scan_box=1352,2033,1607,2272 size=700x656
2026-12-01 15:16:32 UTC  CROP  P16 P16_c07.jpg scan_box=699,1983,758,2281 size=139x700
2026-12-01 15:17:07 UTC  READINGS  places=13 letters=20 seen_sha256=e3c014bb1bf1e05480f151170231278a364898aaa1b641e63385a3c3a6a7e6d6
2026-12-01 15:17:55 UTC  APPLY  places=13 changed=5 page_sha256=788f0d2adb60c4f7378f188650b2e6dcf84a460112a05280709385c684331f53 answers_sha256=d2bb363ec9b923a36aab502943fce43f5406de59f1639a073acc452db1196324 unknown_commands=0
2026-12-01 15:17:55 UTC  DONE  all conditions hold
2026-12-01 15:38:33 UTC  DONE  all conditions hold
```
