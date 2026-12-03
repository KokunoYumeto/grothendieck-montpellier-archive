# How the run worked: Q157x4_51_157-4_256

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_51_157-4_256

Page: cote 157-4, scan 256. Written by tools/done.py from out/progress.log, 2026-12-03 16:04:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SENSE | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:35:03 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=32
2026-12-03 15:38:11 UTC  CROP  P01 P01_c01.jpg scan_box=577,27,702,118 size=700x510
2026-12-03 15:38:11 UTC  CROP  P02 P02_c01.jpg scan_box=1258,17,1407,124 size=700x503
2026-12-03 15:38:11 UTC  CROP  P07 P07_c01.jpg scan_box=506,305,1185,421 size=700x120
2026-12-03 15:38:12 UTC  CROP  P08 P08_c01.jpg scan_box=352,431,505,507 size=700x348
2026-12-03 15:38:12 UTC  CROP  P10 P10_c01.jpg scan_box=1377,346,1504,428 size=700x452
2026-12-03 15:38:12 UTC  CROP  P17 P17_c01.jpg scan_box=504,682,588,761 size=700x658
2026-12-03 15:38:12 UTC  CROP  P18 P18_c01.jpg scan_box=587,682,666,755 size=700x647
2026-12-03 15:38:13 UTC  CROP  P24 P24_c01.jpg scan_box=393,1788,487,1877 size=700x663 on=M01
2026-12-03 15:38:13 UTC  CROP  P33 P33_c01.jpg scan_box=17,18,367,504 size=504x700 on=G01
2026-12-03 15:38:13 UTC  CROP  P35 P35_c01.jpg scan_box=7,1443,451,1858 size=700x654 on=page.jpg
2026-12-03 15:38:14 UTC  CROP  P36 P36_c01.jpg scan_box=10,1813,398,2111 size=700x538
2026-12-03 15:38:14 UTC  CROP  P36 P36_c02.jpg scan_box=15,2081,286,2314 size=700x602
2026-12-03 15:38:14 UTC  CROP  P37 P37_c01.jpg scan_box=1166,2246,1351,2316 size=700x265 on=G04
2026-12-03 15:39:49 UTC  READINGS  places=12 letters=12 seen_sha256=9cb033cbb845d582476448389fe192dd2df0e0f88fa45ee559fe86c0f96ee72b
2026-12-03 15:42:37 UTC  CROP  P37 P37_c02.jpg scan_box=75,1690,410,2021 size=700x692 on=M01
2026-12-03 15:42:37 UTC  CROP  X01 X01_c01.jpg scan_box=378,2216,489,2289 size=700x460 on=G04
2026-12-03 15:42:37 UTC  CROP  X02 X02_c01.jpg scan_box=497,2198,602,2280 size=700x547 on=G04
2026-12-03 15:42:37 UTC  CROP  P20 P20_c01.jpg scan_box=1179,682,1655,761 size=700x116 on=G01
2026-12-03 15:45:55 UTC  APPLY  places=12 changed=12 page_sha256=1034791392ed212e6d02294c8fabb70df946fcfa0f8d7d74219c6ea2d73b0c99 answers_sha256=d375145591c63dae10f7ca939ddeef2f40d398070800bd23e33a69dda13f7fdf unknown_commands=0
2026-12-03 15:45:55 UTC  DONE  all conditions hold
2026-12-03 16:04:14 UTC  DONE  all conditions hold
```
