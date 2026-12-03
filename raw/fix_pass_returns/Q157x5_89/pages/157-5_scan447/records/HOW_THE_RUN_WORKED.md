# How the run worked: Q157x5_89_157-5_447

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_89_157-5_447

Page: cote 157-5, scan 447. Written by tools/done.py from out/progress.log, 2026-12-03 17:12:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:06:27 UTC  PLACES  places=12 pictures=3 his=0 placed_by_map=19
2026-12-03 17:07:37 UTC  CROP  P01 P01_c01.jpg scan_box=1119,77,1263,158 size=700x394
2026-12-03 17:07:37 UTC  CROP  P04 P04_c01.jpg scan_box=1199,352,1487,424 size=700x175
2026-12-03 17:07:37 UTC  CROP  P05 P05_c01.jpg scan_box=193,446,657,578 size=700x199
2026-12-03 17:07:38 UTC  CROP  P05 P05_c02.jpg scan_box=616,426,1199,561 size=700x162
2026-12-03 17:07:38 UTC  CROP  P05 P05_c03.jpg scan_box=1139,413,1665,550 size=700x182
2026-12-03 17:07:38 UTC  CROP  P06 P06_c01.jpg scan_box=267,1128,537,1249 size=700x314
2026-12-03 17:07:38 UTC  CROP  P07 P07_c01.jpg scan_box=1382,1137,1623,1234 size=700x282
2026-12-03 17:07:39 UTC  CROP  P11 P11_c01.jpg scan_box=851,1409,987,1508 size=700x510
2026-12-03 17:07:39 UTC  CROP  P13 P13_c01.jpg scan_box=1399,1349,1605,1453 size=700x353
2026-12-03 17:07:39 UTC  CROP  P16 P16_c01.jpg scan_box=999,1833,1103,1893 size=700x404 on=G03
2026-12-03 17:07:39 UTC  CROP  P17 P17_c01.jpg scan_box=285,1902,871,2022 size=700x143
2026-12-03 17:07:40 UTC  CROP  P18 P18_c01.jpg scan_box=942,2178,1137,2255 size=700x276
2026-12-03 17:07:40 UTC  CROP  P19 P19_c01.jpg scan_box=1461,2152,1618,2227 size=700x334
2026-12-03 17:07:40 UTC  CROP  P20 P20_c01.jpg scan_box=44,587,130,689 size=590x700 on=G01
2026-12-03 17:08:58 UTC  READINGS  places=12 letters=12 seen_sha256=59ccfa95b62a6efa69b6f8a9e7a4545383accd9a6e27977c3bea0ee16e3be958
2026-12-03 17:12:06 UTC  APPLY  places=12 changed=10 page_sha256=25cdd17daa6d0122b06a7b1c90f117aaadd5282e0a3cede67beda4e0be02f4b2 answers_sha256=0ef497b3c7905f30d378efe5ec736bb241f55d59ac2f77ebcaace9bad10acf40 unknown_commands=0
2026-12-03 17:12:07 UTC  DONE  all conditions hold
```
