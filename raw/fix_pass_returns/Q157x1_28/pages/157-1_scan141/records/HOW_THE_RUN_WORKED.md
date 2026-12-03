# How the run worked: Q157x1_28_157-1_141

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_28_157-1_141

Page: cote 157-1, scan 141. Written by tools/done.py from out/progress.log, 2026-12-03 15:27:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 3 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 7 |
| low | 5 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:21:23 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=20
2026-12-03 15:22:29 UTC  CROP  P02 P02_c01.jpg scan_box=1283,223,1667,339 size=700x211
2026-12-03 15:22:29 UTC  CROP  P03 P03_c01.jpg scan_box=327,396,1037,844 size=700x442
2026-12-03 15:22:30 UTC  CROP  P03 P03_c02.jpg scan_box=671,434,874,560 size=700x434
2026-12-03 15:22:30 UTC  CROP  P04 P04_c01.jpg scan_box=386,1185,991,1323 size=700x160 on=G02
2026-12-03 15:22:30 UTC  CROP  P05 P05_c01.jpg scan_box=1302,1193,1462,1280 size=700x381
2026-12-03 15:22:30 UTC  CROP  P06 P06_c01.jpg scan_box=160,1361,866,1499 size=700x137
2026-12-03 15:22:31 UTC  CROP  P06 P06_c02.jpg scan_box=555,1360,861,1486 size=700x288
2026-12-03 15:22:31 UTC  CROP  P08 P08_c01.jpg scan_box=1182,1395,1750,1536 size=700x174
2026-12-03 15:22:31 UTC  CROP  P09 P09_c01.jpg scan_box=259,1492,805,1686 size=700x249
2026-12-03 15:22:31 UTC  CROP  P09 P09_c02.jpg scan_box=852,1429,1041,1649 size=601x700
2026-12-03 15:22:32 UTC  CROP  P10 P10_c01.jpg scan_box=1293,1469,1592,1595 size=700x295
2026-12-03 15:22:32 UTC  CROP  P12 P12_c01.jpg scan_box=1484,1608,1577,1708 size=651x700
2026-12-03 15:22:32 UTC  CROP  P14 P14_c01.jpg scan_box=1698,1747,1787,1893 size=427x700
2026-12-03 15:22:33 UTC  CROP  P16 P16_c01.jpg scan_box=924,2000,1130,2086 size=700x292
2026-12-03 15:22:33 UTC  CROP  P18 P18_c01.jpg scan_box=1624,1973,1749,2054 size=700x454
2026-12-03 15:22:33 UTC  CROP  P19 P19_c01.jpg scan_box=903,2158,1044,2237 size=700x392
2026-12-03 15:22:34 UTC  CROP  P21 P21_c01.jpg scan_box=1315,427,1704,629 size=700x363
2026-12-03 15:24:08 UTC  READINGS  places=14 letters=14 seen_sha256=7e55d983ed2f40e9183569f0e268a8ad013d28c06c9e121e8333af500453185d
2026-12-03 15:25:41 UTC  CROP  P04 P04_c02.jpg scan_box=1047,1069,1179,1213 size=642x700 on=G02
2026-12-03 15:25:41 UTC  CROP  P10 P10_c02.jpg scan_box=1180,1409,1738,1652 size=700x305 on=G02
2026-12-03 15:27:59 UTC  APPLY  places=14 changed=10 page_sha256=60b39de29b87169124bb5878fa9d95c4c4ebd127104614efcf54ddf1ab793f30 answers_sha256=d7701ac2e2ebbde1038d6c1dafd4f069956fc5b07668349ddc7b6a4bbdf173bc unknown_commands=0
2026-12-03 15:27:59 UTC  DONE  all conditions hold
```
