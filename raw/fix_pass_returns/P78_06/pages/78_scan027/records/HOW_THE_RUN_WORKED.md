# How the run worked: P78_06_78_027

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P78_06_78_027

Page: cote 78, scan 27. Written by tools/done.py from out/progress.log, 2026-12-01 18:35:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 11 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 18:32:17 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=14
2026-12-01 18:33:08 UTC  CROP  P01 P01_c01.jpg scan_box=444,138,796,233 size=700x189
2026-12-01 18:33:09 UTC  CROP  P02 P02_c01.jpg scan_box=308,230,609,316 size=700x200
2026-12-01 18:33:09 UTC  CROP  P03 P03_c01.jpg scan_box=451,345,617,420 size=700x316
2026-12-01 18:33:10 UTC  CROP  P05 P05_c01.jpg scan_box=291,455,761,527 size=700x107
2026-12-01 18:33:11 UTC  CROP  P06 P06_c01.jpg scan_box=930,383,1487,519 size=700x171
2026-12-01 18:33:12 UTC  CROP  P08 P08_c01.jpg scan_box=360,1130,945,1238 size=700x129
2026-12-01 18:33:12 UTC  CROP  P09 P09_c01.jpg scan_box=495,1434,611,1515 size=700x489
2026-12-01 18:33:13 UTC  CROP  P10 P10_c01.jpg scan_box=563,1562,786,1687 size=700x392
2026-12-01 18:33:14 UTC  CROP  P10 P10_c02.jpg scan_box=1138,1679,1383,1844 size=700x471
2026-12-01 18:33:15 UTC  CROP  P11 P11_c01.jpg scan_box=323,1835,765,1951 size=700x184
2026-12-01 18:33:16 UTC  CROP  P12 P12_c01.jpg scan_box=862,1943,976,2030 size=700x534
2026-12-01 18:33:17 UTC  CROP  P13 P13_c01.jpg scan_box=974,1935,1361,2065 size=700x235
2026-12-01 18:33:19 UTC  CROP  P14 P14_c01.jpg scan_box=742,2159,1131,2255 size=700x173
2026-12-01 18:33:19 UTC  CROP  P14 P14_c02.jpg scan_box=1100,2115,1521,2246 size=700x218
2026-12-01 18:33:57 UTC  CROP  P11 P11_c02.jpg scan_box=445,1945,579,2026 size=700x423
2026-12-01 18:34:24 UTC  READINGS  places=13 letters=26 seen_sha256=55459e559c742a2cba9ad9857844b6c68eb84bebe8d7ec3c8f36e5e7f91eb451
2026-12-01 18:35:41 UTC  APPLY  places=13 changed=2 page_sha256=907327ff8dde249d284a61da57ee0f8d6ac0b4d7aed6602b0cfc4a3d92affcd5 answers_sha256=90664ffc03d6873414a2691d1fb627e998967350c5b90961563e3ae69647e7fb unknown_commands=0
2026-12-01 18:35:42 UTC  DONE  all conditions hold
```
