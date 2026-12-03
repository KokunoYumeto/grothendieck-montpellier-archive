# How the run worked: Q29_21_29_145

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_21_29_145

Page: cote 29, scan 145. Written by tools/done.py from out/progress.log, 2026-12-03 12:02:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 5 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 4 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:57:41 UTC  PLACES  places=14 pictures=4 his=5 placed_by_map=19
2026-12-03 11:58:43 UTC  CROP  P01 P01_c01.jpg scan_box=105,182,556,286 size=700x161
2026-12-03 11:58:43 UTC  CROP  P02 P02_c01.jpg scan_box=236,287,586,406 size=700x238
2026-12-03 11:58:43 UTC  CROP  P03 P03_c01.jpg scan_box=409,310,627,419 size=700x350
2026-12-03 11:58:43 UTC  CROP  P03 P03_c02.jpg scan_box=610,314,778,404 size=700x375
2026-12-03 11:58:43 UTC  CROP  P04 P04_c01.jpg scan_box=887,317,1185,406 size=700x209
2026-12-03 11:58:43 UTC  CROP  P04 P04_c02.jpg scan_box=428,436,795,533 size=700x185
2026-12-03 11:58:44 UTC  CROP  P05 P05_c01.jpg scan_box=442,554,568,664 size=700x611
2026-12-03 11:58:44 UTC  CROP  P06 P06_c01.jpg scan_box=597,552,1086,639 size=700x125
2026-12-03 11:58:44 UTC  CROP  P06 P06_c02.jpg scan_box=599,638,1130,802 size=700x216
2026-12-03 11:58:44 UTC  CROP  P08 P08_c01.jpg scan_box=378,923,734,1038 size=700x226
2026-12-03 11:58:44 UTC  CROP  P09 P09_c01.jpg scan_box=335,1064,769,1164 size=700x161
2026-12-03 11:58:44 UTC  CROP  P10 P10_c01.jpg scan_box=592,1177,716,1330 size=567x700
2026-12-03 11:58:44 UTC  CROP  P10 P10_c02.jpg scan_box=1010,1501,1352,1682 size=700x370 on=G04
2026-12-03 11:58:45 UTC  CROP  P11 P11_c01.jpg scan_box=270,1634,472,1729 size=700x329
2026-12-03 11:58:45 UTC  CROP  P17 P17_c01.jpg scan_box=1383,1715,1663,1777 size=700x155
2026-12-03 11:58:45 UTC  CROP  P18 P18_c01.jpg scan_box=405,1798,1042,1975 size=700x195
2026-12-03 11:58:45 UTC  CROP  P18 P18_c02.jpg scan_box=412,1966,1028,2073 size=700x122
2026-12-03 11:58:45 UTC  CROP  X01 X01_c01.jpg scan_box=535,1712,796,1813 size=700x271 on=G04
2026-12-03 11:59:31 UTC  CROP  P02 P02_c02.jpg scan_box=46,311,172,422 size=700x617
2026-12-03 11:59:31 UTC  CROP  P03 P03_c03.jpg scan_box=877,317,940,378 size=700x678
2026-12-03 11:59:32 UTC  CROP  P10 P10_c03.jpg scan_box=402,1316,488,1412 size=627x700
2026-12-03 12:00:06 UTC  READINGS  places=14 letters=28 seen_sha256=5d8c4776956dbb9bc3a2f1c59314fca83df92af0ebbdcbdf7f2b1cc4cacaf0bc
2026-12-03 12:00:39 UTC  CROP  P09 P09_c02.jpg scan_box=1293,1067,1512,1158 size=700x291
2026-12-03 12:02:02 UTC  APPLY  places=14 changed=9 page_sha256=725edc9ed0c461aa93e9fb0711d11e80ac7fd7d22d92d24b560085b363da5c68 answers_sha256=b89fee06278378e1a7734ca88f69bc3da8d021a484a65179d68efe496c47272a unknown_commands=0
2026-12-03 12:02:02 UTC  DONE  all conditions hold
```
