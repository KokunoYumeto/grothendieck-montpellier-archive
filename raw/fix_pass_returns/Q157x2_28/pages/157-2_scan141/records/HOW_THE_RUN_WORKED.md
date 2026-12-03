# How the run worked: Q157x2_28_157-2_141

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_28_157-2_141

Page: cote 157-2, scan 141. Written by tools/done.py from out/progress.log, 2026-12-03 18:34:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 3 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:24:27 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=18
2026-12-03 18:25:26 UTC  CROP  P01 P01_c01.jpg scan_box=215,178,287,259 size=622x700
2026-12-03 18:25:26 UTC  CROP  P06 P06_c01.jpg scan_box=453,1099,536,1175 size=700x641
2026-12-03 18:25:26 UTC  CROP  P08 P08_c01.jpg scan_box=429,1174,816,1256 size=700x148
2026-12-03 18:25:26 UTC  CROP  P10 P10_c01.jpg scan_box=640,1697,1060,1815 size=700x197
2026-12-03 18:25:27 UTC  CROP  P12 P12_c01.jpg scan_box=1091,1866,1415,1968 size=700x220
2026-12-03 18:25:27 UTC  CROP  P13 P13_c01.jpg scan_box=223,2026,378,2096 size=700x316
2026-12-03 18:25:27 UTC  CROP  P17 P17_c01.jpg scan_box=1420,2042,1529,2108 size=700x424
2026-12-03 18:25:27 UTC  CROP  P18 P18_c01.jpg scan_box=819,2170,1042,2292 size=700x383
2026-12-03 18:25:27 UTC  CROP  P18 P18_c02.jpg scan_box=1323,2185,1641,2313 size=700x282
2026-12-03 18:25:28 UTC  CROP  P03 P03_c01.jpg scan_box=364,705,538,787 size=700x330 on=G02
2026-12-03 18:26:26 UTC  CROP  P10 P10_c02.jpg scan_box=245,1752,342,1835 size=700x599
2026-12-03 18:26:49 UTC  READINGS  places=8 letters=8 seen_sha256=fefdf790fcb91614da9d71ab4bdaa02ef84f9d63bb410021c93042d10a95d1e4
2026-12-03 18:28:24 UTC  CROP  X01 X01_c01.jpg scan_box=598,783,831,863 size=700x240 on=G02
2026-12-03 18:29:17 UTC  APPLY  places=8 changed=9 page_sha256=ea46d01a67b69b0baf9d82d717ce906903d894e103b16cdf0378e0c3a9ec1935 answers_sha256=0b60a1b264f18931b13c0c7bfaa3737e46cef9b69f3d73eeb9a565b01cf5c51e unknown_commands=0
2026-12-03 18:29:17 UTC  DONE  all conditions hold
2026-12-03 18:34:29 UTC  DONE  all conditions hold
```
