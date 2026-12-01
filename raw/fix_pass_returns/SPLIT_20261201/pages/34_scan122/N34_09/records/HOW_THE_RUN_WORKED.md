# How the run worked: N34_09_34_122

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_09_34_122

Page: cote 34, scan 122. Written by tools/done.py from out/progress.log, 2026-12-01 18:02:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 17:51:26 UTC  PLACES  places=7 pictures=3 his=0 placed_by_map=11
2026-12-01 17:52:06 UTC  CROP  P01 P01_c01.jpg scan_box=430,94,793,180 size=700x166
2026-12-01 17:52:07 UTC  CROP  P02 P02_c01.jpg scan_box=704,197,786,262 size=700x555
2026-12-01 17:52:07 UTC  CROP  P04 P04_c01.jpg scan_box=534,450,848,545 size=700x212
2026-12-01 17:52:08 UTC  CROP  P04 P04_c02.jpg scan_box=917,420,1148,510 size=700x273
2026-12-01 17:52:09 UTC  CROP  P12 P12_c01.jpg scan_box=854,958,1084,1074 size=700x353
2026-12-01 17:52:10 UTC  CROP  P15 P15_c01.jpg scan_box=1181,1145,1323,1216 size=700x350
2026-12-01 17:52:11 UTC  CROP  P20 P20_c01.jpg scan_box=1509,1292,1671,1377 size=700x367
2026-12-01 17:52:12 UTC  CROP  P25 P25_c01.jpg scan_box=728,1948,1084,2013 size=700x128
2026-12-01 17:52:52 UTC  READINGS  places=7 letters=10 seen_sha256=64a86cbc27bc11767f312c8ed54b559384327f4c6f604fcea4c6093004ddb041
2026-12-01 17:53:21 UTC  CROP  P25 P25_c02.jpg scan_box=943,1954,1048,2017 size=700x420
2026-12-01 17:53:30 UTC  CROP  P14 P14_c01.jpg scan_box=452,1155,605,1230 size=700x343
2026-12-01 17:54:29 UTC  APPLY  places=7 changed=4 page_sha256=4edb9d09f9f5f55b78b8f5e45cf1da70b010adf5bf7d986b841c279a61f83d51 answers_sha256=9898e4de2be39031c946057e8412281e085707012a1ef709fb8a8e8d242c06d2 unknown_commands=0
2026-12-01 17:54:30 UTC  DONE  all conditions hold
2026-12-01 18:02:31 UTC  DONE  all conditions hold
```
