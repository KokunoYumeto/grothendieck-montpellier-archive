# How the run worked: Q157x3_25_157-3_125

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_25_157-3_125

Page: cote 157-3, scan 125. Written by tools/done.py from out/progress.log, 2026-12-03 17:18:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:11:29 UTC  PLACES  places=7 pictures=3 his=0 placed_by_map=17
2026-12-03 17:12:28 UTC  CROP  P02 P02_c01.jpg scan_box=568,410,651,483 size=700x616
2026-12-03 17:12:28 UTC  CROP  P03 P03_c01.jpg scan_box=940,507,1036,598 size=700x664
2026-12-03 17:12:29 UTC  CROP  P04 P04_c01.jpg scan_box=247,701,463,795 size=700x305
2026-12-03 17:12:29 UTC  CROP  P14 P14_c01.jpg scan_box=586,1836,652,1918 size=563x700
2026-12-03 17:12:29 UTC  CROP  P15 P15_c01.jpg scan_box=1326,1770,1492,1879 size=700x460
2026-12-03 17:12:29 UTC  CROP  P15 P15_c02.jpg scan_box=1437,1759,1658,1880 size=700x383
2026-12-03 17:12:29 UTC  CROP  P16 P16_c01.jpg scan_box=419,2027,735,2105 size=700x173
2026-12-03 17:12:30 UTC  CROP  P17 P17_c01.jpg scan_box=947,2131,1122,2216 size=700x340
2026-12-03 17:12:30 UTC  CROP  P17 P17_c02.jpg scan_box=1183,2126,1534,2206 size=700x160
2026-12-03 17:12:30 UTC  CROP  P17 P17_c03.jpg scan_box=1177,2210,1551,2293 size=700x155
2026-12-03 17:12:30 UTC  CROP  X01 X01_c01.jpg scan_box=364,434,437,488 size=700x518 on=G01
2026-12-03 17:15:24 UTC  READINGS  places=7 letters=7 seen_sha256=f12725a58ee0315b7bee3d259d120b4d94804768ccef2816c8b7cfb3ffdaf658
2026-12-03 17:18:27 UTC  APPLY  places=7 changed=8 page_sha256=9e23ee0a2998b082578bf00ca567a0577e2ccdaf71c7d1744f1df08f72709b27 answers_sha256=e9de4c9743e73461acc9303bb4cfce36780d71e892bda2d39c726bb761073d4c unknown_commands=0
2026-12-03 17:18:27 UTC  DONE  all conditions hold
```
