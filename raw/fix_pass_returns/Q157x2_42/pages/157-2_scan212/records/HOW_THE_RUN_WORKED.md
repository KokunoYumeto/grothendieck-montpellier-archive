# How the run worked: Q157x2_42_157-2_212

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_42_157-2_212

Page: cote 157-2, scan 212. Written by tools/done.py from out/progress.log, 2026-12-03 16:07:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:55:16 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=31
2026-12-03 15:56:37 UTC  CROP  P01 P01_c01.jpg scan_box=1271,89,1600,188 size=700x211
2026-12-03 15:56:37 UTC  CROP  P03 P03_c01.jpg scan_box=487,536,798,655 size=700x268
2026-12-03 15:56:37 UTC  CROP  P03 P03_c02.jpg scan_box=899,511,1199,632 size=700x282
2026-12-03 15:56:37 UTC  CROP  P05 P05_c01.jpg scan_box=1044,750,1266,870 size=700x378
2026-12-03 15:56:38 UTC  CROP  P08 P08_c01.jpg scan_box=1256,855,1365,955 size=700x642
2026-12-03 15:56:38 UTC  CROP  P11 P11_c01.jpg scan_box=673,1075,763,1168 size=677x700
2026-12-03 15:56:38 UTC  CROP  P14 P14_c01.jpg scan_box=1155,1245,1451,1324 size=700x187
2026-12-03 15:56:38 UTC  CROP  P16 P16_c01.jpg scan_box=350,1360,580,1447 size=700x265
2026-12-03 15:56:38 UTC  CROP  P18 P18_c01.jpg scan_box=488,1432,763,1549 size=700x298
2026-12-03 15:56:39 UTC  CROP  P20 P20_c01.jpg scan_box=255,1626,397,1737 size=700x547
2026-12-03 15:56:39 UTC  CROP  P20 P20_c02.jpg scan_box=472,1615,692,1709 size=700x299
2026-12-03 15:56:39 UTC  CROP  P25 P25_c01.jpg scan_box=1279,1997,1608,2113 size=700x247
2026-12-03 15:56:39 UTC  CROP  P31 P31_c01.jpg scan_box=1447,2257,1657,2339 size=700x273
2026-12-03 15:58:28 UTC  READINGS  places=11 letters=11 seen_sha256=0b9b1968e8d02f08f6d53a2da73b233e7c5a490a1746755ec2054ab7bc1dcd00
2026-12-03 16:00:27 UTC  CROP  P08 P08_c02.jpg scan_box=949,859,1214,941 size=700x217
2026-12-03 16:00:28 UTC  CROP  P20 P20_c03.jpg scan_box=603,1640,684,1702 size=700x536
2026-12-03 16:00:28 UTC  CROP  X01 X01_c01.jpg scan_box=546,365,610,435 size=640x700 on=G01
2026-12-03 16:03:50 UTC  CROP  P02 P02_c01.jpg scan_box=1015,169,1363,254 size=700x171 on=G01
2026-12-03 16:07:02 UTC  APPLY  places=11 changed=8 page_sha256=b0e18a0d9fa922c41eac3e61cd51b600e76d2d600ca8331ec3fd718ccafd9728 answers_sha256=30b1cf690cd88e5247e36b60507d78900583fe3d41d594955beeb800e6ec771f unknown_commands=0
2026-12-03 16:07:02 UTC  DONE  all conditions hold
2026-12-03 16:07:45 UTC  DONE  all conditions hold
```
