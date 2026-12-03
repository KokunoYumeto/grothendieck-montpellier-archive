# How the run worked: Q157x1_44_157-1_223

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_44_157-1_223

Page: cote 157-1, scan 223. Written by tools/done.py from out/progress.log, 2026-12-03 16:27:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 10 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 3 |
| SKELETON | 4 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| changed, without a close-up | 1 |
| kept, on a close-up | 1 |

Changed without a close-up: P01 (none (G01 x0.79)).

## The log

```
2026-12-03 15:53:07 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=19
2026-12-03 15:55:35 UTC  CROP  P02 P02_c01.jpg scan_box=766,50,1020,120 size=700x193
2026-12-03 15:55:36 UTC  CROP  P03 P03_c01.jpg scan_box=567,116,755,186 size=700x261
2026-12-03 15:55:36 UTC  CROP  P04 P04_c01.jpg scan_box=607,179,726,291 size=700x659
2026-12-03 15:55:36 UTC  CROP  P04 P04_c02.jpg scan_box=705,173,884,345 size=700x673
2026-12-03 15:55:36 UTC  CROP  P08 P08_c01.jpg scan_box=938,691,1244,785 size=700x215
2026-12-03 15:55:37 UTC  CROP  P09 P09_c01.jpg scan_box=816,807,959,896 size=700x436
2026-12-03 15:55:37 UTC  CROP  P10 P10_c01.jpg scan_box=230,895,783,1056 size=700x204
2026-12-03 15:55:37 UTC  CROP  P15 P15_c01.jpg scan_box=266,2096,609,2187 size=700x186
2026-12-03 15:55:38 UTC  CROP  P16 P16_c01.jpg scan_box=265,2106,943,2225 size=700x123
2026-12-03 15:55:38 UTC  CROP  P16 P16_c02.jpg scan_box=630,2071,1141,2181 size=700x151 on=G04
2026-12-03 15:55:38 UTC  CROP  P16 P16_c03.jpg scan_box=1091,2027,1663,2142 size=700x141 on=G04
2026-12-03 15:55:38 UTC  CROP  P17 P17_c01.jpg scan_box=1091,2198,1312,2263 size=700x206
2026-12-03 15:55:39 UTC  CROP  P18 P18_c01.jpg scan_box=1480,2166,1655,2253 size=700x348
2026-12-03 15:55:39 UTC  CROP  P19 P19_c01.jpg scan_box=1400,2246,1644,2328 size=700x235
2026-12-03 15:55:39 UTC  CROP  P20 P20_c01.jpg scan_box=27,1908,272,2256 size=493x700 on=page.jpg
2026-12-03 15:55:40 UTC  CROP  P20 P20_c02.jpg scan_box=27,1557,272,1961 size=425x700 on=page.jpg
2026-12-03 15:58:17 UTC  READINGS  places=13 letters=13 seen_sha256=df912bcdabc2f2ebf741b01d0aa152a378a9f2bd1e01a912bb41c691ddcfcfb7
2026-12-03 16:00:58 UTC  CROP  X01 X01_c01.jpg scan_box=1268,1528,1485,1621 size=700x300 on=G03
2026-12-03 16:03:58 UTC  APPLY  places=13 changed=12 page_sha256=5723afbc928b6e5082beac061c793363d901d60cd2055488085fdf9009438879 answers_sha256=2f62aa7024ca1071160c353c4c03c96984c17f46964f6aab6fbd44993f35195c unknown_commands=0
2026-12-03 16:03:58 UTC  DONE  all conditions hold
2026-12-03 16:27:12 UTC  DONE  all conditions hold
```
