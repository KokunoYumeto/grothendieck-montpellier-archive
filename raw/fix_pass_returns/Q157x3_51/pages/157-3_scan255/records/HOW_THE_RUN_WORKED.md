# How the run worked: Q157x3_51_157-3_255

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_51_157-3_255

Page: cote 157-3, scan 255. Written by tools/done.py from out/progress.log, 2026-12-03 15:45:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| mine | 12 |
| open | 2 |

| decided by | places |
|---|---|
| PAGE | 5 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 11 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:33:12 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=21
2026-12-03 15:34:33 UTC  CROP  P01 P01_c01.jpg scan_box=649,171,779,281 size=700x592
2026-12-03 15:34:33 UTC  CROP  P01 P01_c02.jpg scan_box=827,211,1004,256 size=700x178
2026-12-03 15:34:34 UTC  CROP  P02 P02_c01.jpg scan_box=733,314,832,381 size=700x474
2026-12-03 15:34:34 UTC  CROP  P05 P05_c01.jpg scan_box=532,718,702,845 size=700x523
2026-12-03 15:34:34 UTC  CROP  P06 P06_c01.jpg scan_box=248,847,379,968 size=700x647
2026-12-03 15:34:35 UTC  CROP  P07 P07_c01.jpg scan_box=249,1362,300,1428 size=541x700
2026-12-03 15:34:35 UTC  CROP  P08 P08_c01.jpg scan_box=1337,1214,1453,1292 size=700x471
2026-12-03 15:34:35 UTC  CROP  P09 P09_c01.jpg scan_box=813,1567,913,1678 size=631x700
2026-12-03 15:34:35 UTC  CROP  P10 P10_c01.jpg scan_box=1037,1587,1133,1663 size=700x554
2026-12-03 15:34:36 UTC  CROP  P11 P11_c01.jpg scan_box=492,1685,877,1840 size=700x282
2026-12-03 15:34:36 UTC  CROP  P13 P13_c01.jpg scan_box=903,1903,1243,1987 size=700x173
2026-12-03 15:34:37 UTC  CROP  P13 P13_c02.jpg scan_box=1224,1859,1572,1947 size=700x177
2026-12-03 15:34:37 UTC  CROP  P14 P14_c01.jpg scan_box=1083,1928,1647,2036 size=700x134 on=G05
2026-12-03 15:34:37 UTC  CROP  P15 P15_c01.jpg scan_box=244,2121,554,2219 size=700x221
2026-12-03 15:34:37 UTC  CROP  P18 P18_c01.jpg scan_box=680,2252,764,2313 size=700x508
2026-12-03 15:34:38 UTC  CROP  P20 P20_c01.jpg scan_box=1163,2183,1342,2264 size=700x317
2026-12-03 15:36:16 UTC  CROP  P22 P22_c01.jpg scan_box=57,1966,293,2082 size=700x344 on=G05
2026-12-03 15:36:37 UTC  READINGS  places=14 letters=14 seen_sha256=1e7a391013ba04b9fefee2817094f8fa3ceada9531a67159ea4e3d0e06ff1e20
2026-12-03 15:39:00 UTC  APPLY  places=14 changed=14 page_sha256=b0b1fc1fca66c0169ea371e584dca896cef4877a50354bf79f17348f42e8e885 answers_sha256=438945302f189e8debfebd6d775ef98714317d7d82dad83dc38051f48e24f470 unknown_commands=0
2026-12-03 15:39:01 UTC  DONE  all conditions hold
2026-12-03 15:45:38 UTC  DONE  all conditions hold
```
