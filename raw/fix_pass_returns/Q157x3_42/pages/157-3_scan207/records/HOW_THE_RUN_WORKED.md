# How the run worked: Q157x3_42_157-3_207

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_42_157-3_207

Page: cote 157-3, scan 207. Written by tools/done.py from out/progress.log, 2026-12-03 17:11:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| SKELETON | 5 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:06:01 UTC  PLACES  places=12 pictures=8 his=0 placed_by_map=24
2026-12-03 17:07:13 UTC  CROP  P02 P02_c01.jpg scan_box=1393,107,1604,182 size=700x249
2026-12-03 17:07:13 UTC  CROP  P03 P03_c01.jpg scan_box=1028,357,1146,445 size=700x522
2026-12-03 17:07:13 UTC  CROP  P06 P06_c01.jpg scan_box=267,663,1022,736 size=700x68
2026-12-03 17:07:13 UTC  CROP  P08 P08_c01.jpg scan_box=268,1090,368,1196 size=660x700 on=G04
2026-12-03 17:07:14 UTC  CROP  P12 P12_c01.jpg scan_box=276,1452,461,1538 size=700x325
2026-12-03 17:07:14 UTC  CROP  P15 P15_c01.jpg scan_box=1092,1622,1305,1713 size=700x299
2026-12-03 17:07:14 UTC  CROP  P17 P17_c01.jpg scan_box=1449,1896,1672,2007 size=700x348
2026-12-03 17:07:14 UTC  CROP  P18 P18_c01.jpg scan_box=186,2002,535,2107 size=700x211 on=M01
2026-12-03 17:07:15 UTC  CROP  P21 P21_c01.jpg scan_box=334,2116,771,2213 size=700x155 on=M01
2026-12-03 17:07:15 UTC  CROP  P24 P24_c01.jpg scan_box=276,2269,669,2358 size=700x159 on=M01
2026-12-03 17:07:15 UTC  CROP  P25 P25_c01.jpg scan_box=75,1653,661,2087 size=700x518
2026-12-03 17:07:15 UTC  CROP  P26 P26_c01.jpg scan_box=689,1896,986,2106 size=700x495
2026-12-03 17:07:57 UTC  CROP  P06 P06_c02.jpg scan_box=577,653,700,763 size=700x626 on=G03
2026-12-03 17:07:57 UTC  CROP  P24 P24_c02.jpg scan_box=625,2261,1396,2344 size=700x75
2026-12-03 17:07:57 UTC  CROP  P18 P18_c02.jpg scan_box=569,1996,875,2090 size=700x215 on=M01
2026-12-03 17:09:13 UTC  READINGS  places=12 letters=12 seen_sha256=1732beb9c086c19e00d51761bdb5c563e5992a40286cd4d8a97ea8f53e1750e0
2026-12-03 17:11:29 UTC  APPLY  places=12 changed=8 page_sha256=66692cbf4f0a3465e5daf532296826cb9b47efa3a43777621f1eb4e013399029 answers_sha256=d8fa5b419f9c79e02357c1ab8618ac104ffcaa55d5a3426c8703334c52473465 unknown_commands=0
2026-12-03 17:11:29 UTC  DONE  all conditions hold
```
