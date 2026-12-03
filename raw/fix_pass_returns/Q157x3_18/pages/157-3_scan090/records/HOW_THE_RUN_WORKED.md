# How the run worked: Q157x3_18_157-3_090

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_18_157-3_090

Page: cote 157-3, scan 90. Written by tools/done.py from out/progress.log, 2026-12-03 17:20:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 2 |
| low | 3 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:06:33 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=36
2026-12-03 17:07:33 UTC  CROP  P04 P04_c01.jpg scan_box=1493,77,1669,190 size=700x449
2026-12-03 17:07:34 UTC  CROP  P05 P05_c01.jpg scan_box=424,231,545,296 size=700x376
2026-12-03 17:07:34 UTC  CROP  P06 P06_c01.jpg scan_box=590,298,864,406 size=700x276
2026-12-03 17:07:35 UTC  CROP  P06 P06_c02.jpg scan_box=966,277,1302,407 size=700x271
2026-12-03 17:07:35 UTC  CROP  P13 P13_c01.jpg scan_box=246,978,345,1077 size=700x700 on=G03
2026-12-03 17:07:36 UTC  CROP  P16 P16_c01.jpg scan_box=255,1104,350,1222 size=564x700 on=G03
2026-12-03 17:07:36 UTC  CROP  P28 P28_c01.jpg scan_box=296,1843,387,1943 size=637x700
2026-12-03 17:07:37 UTC  CROP  P29 P29_c01.jpg scan_box=419,1854,560,1929 size=700x372
2026-12-03 17:07:37 UTC  CROP  P30 P30_c01.jpg scan_box=484,1917,676,1995 size=700x284
2026-12-03 17:07:38 UTC  CROP  P32 P32_c01.jpg scan_box=847,2013,1083,2090 size=700x228
2026-12-03 17:07:39 UTC  CROP  P35 P35_c01.jpg scan_box=899,2242,1006,2310 size=700x445
2026-12-03 17:07:39 UTC  CROP  P37 P37_c01.jpg scan_box=26,319,364,798 size=494x700
2026-12-03 17:07:40 UTC  CROP  P38 P38_c01.jpg scan_box=57,2077,295,2311 size=700x688 on=G04
2026-12-03 17:07:40 UTC  CROP  X01 X01_c01.jpg scan_box=660,387,924,447 size=700x159 on=G01
2026-12-03 17:10:23 UTC  READINGS  places=12 letters=12 seen_sha256=dea6dacf8f3f5af4483be56d471c1ed5ad5777ca1f26da41853df9f9ddfa1af7
2026-12-03 17:13:45 UTC  APPLY  places=12 changed=9 page_sha256=ba845273a3c97e8ceef8c5f05d103b7ee5c697819256a0ad0771e1eb57408945 answers_sha256=53183660a529e748945d625c934307f5ce6009d2ae66fdbb69d19d35110d049e unknown_commands=0
2026-12-03 17:13:46 UTC  DONE  all conditions hold
2026-12-03 17:20:17 UTC  DONE  all conditions hold
```
