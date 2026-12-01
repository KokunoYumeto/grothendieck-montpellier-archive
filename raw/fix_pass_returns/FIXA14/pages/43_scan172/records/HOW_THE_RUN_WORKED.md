# How the run worked: FIXA14_43_172

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA14_43_172

Page: cote 43, scan 172. Written by tools/done.py from out/progress.log, 2026-12-01 11:19:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 11:03:08 UTC  PLACES  places=10 pictures=2 his=0 placed_by_map=6
2026-12-01 11:03:34 UTC  CROP  P01 P01_c01.jpg scan_box=161,48,275,162 size=700x700
2026-12-01 11:03:35 UTC  CROP  P03 P03_c01.jpg scan_box=295,162,457,248 size=700x372
2026-12-01 11:03:35 UTC  CROP  P04 P04_c01.jpg scan_box=621,173,851,260 size=700x265
2026-12-01 11:03:36 UTC  CROP  P05 P05_c01.jpg scan_box=1042,171,1196,270 size=700x450
2026-12-01 11:03:36 UTC  CROP  P06 P06_c01.jpg scan_box=111,278,231,368 size=700x525
2026-12-01 11:03:36 UTC  CROP  P06 P06_c02.jpg scan_box=294,281,478,375 size=700x358
2026-12-01 11:03:37 UTC  CROP  P06 P06_c03.jpg scan_box=408,290,544,385 size=700x489
2026-12-01 11:03:37 UTC  CROP  P06 P06_c04.jpg scan_box=353,348,541,426 size=700x290
2026-12-01 11:03:50 UTC  CROP  P06 P06_c05.jpg scan_box=560,269,744,366 size=700x369
2026-12-01 11:03:51 UTC  CROP  P06 P06_c06.jpg scan_box=737,263,902,356 size=700x395
2026-12-01 11:03:51 UTC  CROP  P06 P06_c07.jpg scan_box=581,339,883,419 size=700x185
2026-12-01 11:03:52 UTC  CROP  P06 P06_c08.jpg scan_box=1020,314,1225,400 size=700x294
2026-12-01 11:03:52 UTC  CROP  P06 P06_c09.jpg scan_box=294,446,482,536 size=700x335
2026-12-01 11:03:52 UTC  CROP  P06 P06_c10.jpg scan_box=629,439,894,527 size=700x232
2026-12-01 11:03:53 UTC  CROP  P06 P06_c11.jpg scan_box=979,441,1325,534 size=700x188
2026-12-01 11:03:53 UTC  CROP  P07 P07_c01.jpg scan_box=339,642,607,734 size=700x240
2026-12-01 11:04:08 UTC  CROP  P08 P08_c01.jpg scan_box=755,660,954,736 size=700x267
2026-12-01 11:04:08 UTC  CROP  P09 P09_c01.jpg scan_box=1012,667,1313,736 size=700x160
2026-12-01 11:04:08 UTC  CROP  P10 P10_c01.jpg scan_box=589,810,1259,1001 size=700x200 on=page.jpg
2026-12-01 11:04:27 UTC  READINGS  places=10 letters=20 seen_sha256=336de9a3a368f0cd170c96efc82b9a5675c4d10d50f6bd5a708e8f82c4b3b4d8
2026-12-01 11:04:42 UTC  CROP  P07 P07_c02.jpg scan_box=971,599,1324,675 size=700x151
2026-12-01 11:04:42 UTC  CROP  P05 P05_c02.jpg scan_box=559,270,900,335 size=700x133
2026-12-01 11:04:43 UTC  CROP  P05 P05_c03.jpg scan_box=1001,305,1222,390 size=700x269
2026-12-01 11:04:43 UTC  CROP  P05 P05_c04.jpg scan_box=304,291,548,356 size=700x186
2026-12-01 11:04:43 UTC  CROP  P06 P06_c12.jpg scan_box=984,456,1321,517 size=700x127
2026-12-01 11:05:23 UTC  APPLY  places=10 changed=5 page_sha256=349bb9a99cf4e90033ee4fc735f3508154d58c8e52cc2e6324f3fd1b7716a48d answers_sha256=83b8f874821cef2458a3901e6f1ba45f5997ccfdb20a03111968211d513bbce0 unknown_commands=0
2026-12-01 11:05:24 UTC  DONE  all conditions hold
2026-12-01 11:19:21 UTC  DONE  all conditions hold
```
