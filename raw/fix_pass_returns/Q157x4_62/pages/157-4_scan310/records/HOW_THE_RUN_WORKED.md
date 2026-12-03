# How the run worked: Q157x4_62_157-4_310

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_62_157-4_310

Page: cote 157-4, scan 310. Written by tools/done.py from out/progress.log, 2026-12-03 17:04:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SKELETON | 4 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:59:13 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=19
2026-12-03 16:59:46 UTC  CROP  P01 P01_c01.jpg scan_box=501,295,627,372 size=700x428
2026-12-03 16:59:46 UTC  CROP  P02 P02_c01.jpg scan_box=1396,424,1509,538 size=694x700
2026-12-03 16:59:46 UTC  CROP  P03 P03_c01.jpg scan_box=1377,525,1487,618 size=700x592
2026-12-03 16:59:46 UTC  CROP  P04 P04_c01.jpg scan_box=260,710,601,858 size=700x304
2026-12-03 16:59:47 UTC  CROP  P07 P07_c01.jpg scan_box=1029,836,1313,948 size=700x276
2026-12-03 16:59:47 UTC  CROP  P10 P10_c01.jpg scan_box=257,1484,457,1615 size=700x458
2026-12-03 16:59:47 UTC  CROP  P11 P11_c01.jpg scan_box=530,1445,795,1606 size=700x425
2026-12-03 16:59:47 UTC  CROP  P12 P12_c01.jpg scan_box=463,1578,627,1715 size=700x585
2026-12-03 16:59:48 UTC  CROP  P13 P13_c01.jpg scan_box=705,1580,813,1678 size=700x635
2026-12-03 16:59:48 UTC  CROP  P15 P15_c01.jpg scan_box=1138,1643,1257,1727 size=700x494
2026-12-03 16:59:48 UTC  CROP  P16 P16_c01.jpg scan_box=1254,1590,1591,1727 size=700x285
2026-12-03 16:59:48 UTC  CROP  P19 P19_c01.jpg scan_box=634,2247,852,2333 size=700x276
2026-12-03 17:01:13 UTC  READINGS  places=12 letters=12 seen_sha256=49e9f5b2546141ad202e58e0288a7d67d2712fee378a4511440e4bdc61725708
2026-12-03 17:02:34 UTC  CROP  P03 P03_c02.jpg scan_box=657,460,741,555 size=619x700
2026-12-03 17:02:34 UTC  CROP  P03 P03_c03.jpg scan_box=671,1111,755,1218 size=550x700
2026-12-03 17:02:35 UTC  CROP  P05 P05_c01.jpg scan_box=1503,632,1614,732 size=700x631
2026-12-03 17:04:00 UTC  APPLY  places=12 changed=8 page_sha256=8a4b7fdc5d08cf02909015e7f7b9029dd827505e96a8ad0ff8efb40aded02ac8 answers_sha256=493d2d8db72f3213fd2f1721d09c5729812fb1a9266467b0bef3d64cad848e7e unknown_commands=0
2026-12-03 17:04:00 UTC  DONE  all conditions hold
```
