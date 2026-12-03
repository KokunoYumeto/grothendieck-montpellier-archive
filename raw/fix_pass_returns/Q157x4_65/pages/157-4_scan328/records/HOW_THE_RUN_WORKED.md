# How the run worked: Q157x4_65_157-4_328

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_65_157-4_328

Page: cote 157-4, scan 328. Written by tools/done.py from out/progress.log, 2026-12-03 16:17:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:05:38 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=23
2026-12-03 16:07:21 UTC  CROP  P01 P01_c01.jpg scan_box=407,172,728,286 size=700x249
2026-12-03 16:07:22 UTC  CROP  P02 P02_c01.jpg scan_box=818,174,1036,290 size=700x372
2026-12-03 16:07:22 UTC  CROP  P03 P03_c01.jpg scan_box=722,329,886,433 size=700x444
2026-12-03 16:07:22 UTC  CROP  P04 P04_c01.jpg scan_box=825,585,1153,697 size=700x239
2026-12-03 16:07:22 UTC  CROP  P06 P06_c01.jpg scan_box=449,726,555,799 size=700x482
2026-12-03 16:07:23 UTC  CROP  P07 P07_c01.jpg scan_box=764,766,1163,912 size=700x256
2026-12-03 16:07:23 UTC  CROP  P08 P08_c01.jpg scan_box=281,923,557,1146 size=700x566
2026-12-03 16:07:23 UTC  CROP  P09 P09_c01.jpg scan_box=805,942,1287,1110 size=700x244
2026-12-03 16:07:23 UTC  CROP  P10 P10_c01.jpg scan_box=1092,1154,1291,1265 size=700x390
2026-12-03 16:07:23 UTC  CROP  P14 P14_c01.jpg scan_box=721,1403,1054,1528 size=700x263
2026-12-03 16:07:24 UTC  CROP  P17 P17_c01.jpg scan_box=328,1640,561,1738 size=700x294
2026-12-03 16:07:24 UTC  CROP  P20 P20_c01.jpg scan_box=1357,1621,1524,1720 size=700x415
2026-12-03 16:07:24 UTC  CROP  P23 P23_c01.jpg scan_box=683,1951,845,2060 size=700x471
2026-12-03 16:08:48 UTC  CROP  P20 P20_c02.jpg scan_box=1163,1631,1282,1724 size=700x547
2026-12-03 16:10:19 UTC  READINGS  places=13 letters=13 seen_sha256=44f2d23bdf61622d4e57f60f55ed7ddd4639756e038f668d7b075640807aebe7
2026-12-03 16:12:56 UTC  CROP  P12 P12_c01.jpg scan_box=268,1330,540,1601 size=700x697 on=G03
2026-12-03 16:12:57 UTC  CROP  P22 P22_c01.jpg scan_box=1179,1792,1357,1894 size=700x401 on=G04
2026-12-03 16:16:38 UTC  APPLY  places=13 changed=11 page_sha256=bfd5103cb7041c21c2d0186abe31e12da5b3b7dfce9db412ee678b83f60fe3f2 answers_sha256=a05c05ac7257668bc131dda3cb101051d1e638493a0f777e730c61db9bbf0269 unknown_commands=0
2026-12-03 16:16:38 UTC  DONE  all conditions hold
2026-12-03 16:17:14 UTC  DONE  all conditions hold
```
