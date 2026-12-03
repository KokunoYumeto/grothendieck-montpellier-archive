# How the run worked: Q157x5_56_157-5_284

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_56_157-5_284

Page: cote 157-5, scan 284. Written by tools/done.py from out/progress.log, 2026-12-03 16:03:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 9 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:48:59 UTC  PLACES  places=17 pictures=4 his=0 placed_by_map=27
2026-12-03 15:51:09 UTC  CROP  P01 P01_c01.jpg scan_box=437,35,544,107 size=700x471
2026-12-03 15:51:09 UTC  CROP  P02 P02_c01.jpg scan_box=1568,14,1673,114 size=700x667
2026-12-03 15:51:10 UTC  CROP  P03 P03_c01.jpg scan_box=195,84,665,169 size=700x127
2026-12-03 15:51:10 UTC  CROP  P05 P05_c01.jpg scan_box=958,112,1095,223 size=700x567
2026-12-03 15:51:11 UTC  CROP  P06 P06_c01.jpg scan_box=700,221,878,325 size=700x409
2026-12-03 15:51:12 UTC  CROP  P07 P07_c01.jpg scan_box=1337,182,1536,288 size=700x373
2026-12-03 15:51:12 UTC  CROP  P08 P08_c01.jpg scan_box=995,263,1461,395 size=700x198
2026-12-03 15:51:12 UTC  CROP  P10 P10_c01.jpg scan_box=1208,392,1570,515 size=700x238
2026-12-03 15:51:12 UTC  CROP  P11 P11_c01.jpg scan_box=1110,476,1219,576 size=700x642
2026-12-03 15:51:13 UTC  CROP  P12 P12_c01.jpg scan_box=1254,477,1333,580 size=537x700
2026-12-03 15:51:13 UTC  CROP  P14 P14_c01.jpg scan_box=517,634,703,732 size=700x369
2026-12-03 15:51:13 UTC  CROP  P16 P16_c01.jpg scan_box=821,721,969,833 size=700x530
2026-12-03 15:51:14 UTC  CROP  P18 P18_c01.jpg scan_box=555,1323,887,1462 size=700x293
2026-12-03 15:51:14 UTC  CROP  P20 P20_c01.jpg scan_box=629,1513,812,1640 size=700x486
2026-12-03 15:51:14 UTC  CROP  P20 P20_c02.jpg scan_box=808,1522,979,1647 size=700x512
2026-12-03 15:51:14 UTC  CROP  P21 P21_c01.jpg scan_box=1300,1416,1553,1562 size=700x404
2026-12-03 15:51:15 UTC  CROP  P22 P22_c01.jpg scan_box=1142,1574,1431,1695 size=700x293
2026-12-03 15:51:15 UTC  CROP  P27 P27_c01.jpg scan_box=573,2074,693,2171 size=700x566
2026-12-03 15:54:37 UTC  CROP  P13 P13_c01.jpg scan_box=219,648,366,748 size=700x476
2026-12-03 15:56:12 UTC  READINGS  places=17 letters=17 seen_sha256=c74b24fd7885a884ee9bd541b651444e4263e5c6581053fdc4cab5a7c76803e8
2026-12-03 15:59:45 UTC  CROP  X01 X01_c01.jpg scan_box=1341,73,1430,121 size=700x378 on=G01
2026-12-03 15:59:45 UTC  CROP  X02 X02_c01.jpg scan_box=979,148,1059,196 size=700x420 on=G01
2026-12-03 15:59:46 UTC  CROP  X03 X03_c01.jpg scan_box=297,687,355,755 size=597x700 on=G02
2026-12-03 15:59:46 UTC  CROP  X04 X04_c01.jpg scan_box=357,783,443,830 size=700x383 on=G02
2026-12-03 15:59:46 UTC  CROP  X05 X05_c01.jpg scan_box=1164,1734,1238,1784 size=700x473 on=G04
2026-12-03 16:01:06 UTC  CROP  X06 X06_c01.jpg scan_box=281,1798,384,1860 size=700x421 on=G04
2026-12-03 16:03:26 UTC  APPLY  places=17 changed=17 page_sha256=5dbea57c257e8b2911d62f869f9f8c2876f0ab9fc0b2955219a0c633aacd1651 answers_sha256=4bb44582c135716dba2484c62b8029886c71db1c2fff31e68f60cb0d6ce417aa unknown_commands=0
2026-12-03 16:03:26 UTC  DONE  all conditions hold
```
