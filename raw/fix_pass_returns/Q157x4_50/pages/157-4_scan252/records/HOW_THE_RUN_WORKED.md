# How the run worked: Q157x4_50_157-4_252

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_50_157-4_252

Page: cote 157-4, scan 252. Written by tools/done.py from out/progress.log, 2026-12-03 15:59:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 10 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| low | 3 |
| medium | 7 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:35:56 UTC  PLACES  places=16 pictures=6 his=0 placed_by_map=31
2026-12-03 15:37:39 UTC  CROP  P02 P02_c01.jpg scan_box=848,216,942,323 size=615x700
2026-12-03 15:37:40 UTC  CROP  P03 P03_c01.jpg scan_box=1081,375,1168,452 size=700x620
2026-12-03 15:37:40 UTC  CROP  P04 P04_c01.jpg scan_box=447,600,1019,732 size=700x162
2026-12-03 15:37:40 UTC  CROP  P04 P04_c02.jpg scan_box=1200,512,1375,624 size=700x448
2026-12-03 15:37:41 UTC  CROP  P05 P05_c01.jpg scan_box=499,654,790,754 size=700x241 on=G01
2026-12-03 15:37:41 UTC  CROP  P09 P09_c01.jpg scan_box=504,726,945,845 size=700x189
2026-12-03 15:37:41 UTC  CROP  P10 P10_c01.jpg scan_box=251,831,593,935 size=700x213
2026-12-03 15:37:42 UTC  CROP  P12 P12_c01.jpg scan_box=928,858,1070,962 size=700x513
2026-12-03 15:37:42 UTC  CROP  P14 P14_c01.jpg scan_box=702,1085,900,1172 size=700x308
2026-12-03 15:37:43 UTC  CROP  P20 P20_c01.jpg scan_box=1045,1403,1199,1530 size=700x577
2026-12-03 15:37:43 UTC  CROP  P23 P23_c01.jpg scan_box=1176,1549,1517,1660 size=700x228
2026-12-03 15:37:43 UTC  CROP  P26 P26_c01.jpg scan_box=1066,1817,1189,1933 size=700x660
2026-12-03 15:37:44 UTC  CROP  P28 P28_c01.jpg scan_box=433,2102,691,2181 size=700x214 on=G04
2026-12-03 15:37:44 UTC  CROP  P29 P29_c01.jpg scan_box=1143,1960,1445,2087 size=700x294 on=M02
2026-12-03 15:37:44 UTC  CROP  P31 P31_c01.jpg scan_box=497,2171,652,2253 size=700x370
2026-12-03 15:37:45 UTC  CROP  P32 P32_c01.jpg scan_box=11,31,368,375 size=700x675 on=page.jpg
2026-12-03 15:37:45 UTC  CROP  P33 P33_c01.jpg scan_box=19,351,352,751 size=583x700 on=page.jpg
2026-12-03 15:39:06 UTC  CROP  P32 P32_c02.jpg scan_box=190,97,276,193 size=627x700 on=G01
2026-12-03 15:39:30 UTC  READINGS  places=16 letters=16 seen_sha256=39a74de9575dc5593e5a0b768a39bfac47b2b3a7f92dbb8af31322d241281dc6
2026-12-03 15:41:23 UTC  CROP  X01 X01_c01.jpg scan_box=942,1699,1191,1809 size=700x309 on=G03
2026-12-03 15:41:24 UTC  CROP  X02 X02_c01.jpg scan_box=1123,826,1351,915 size=700x273 on=G02
2026-12-03 15:41:24 UTC  CROP  X03 X03_c01.jpg scan_box=1404,578,1555,664 size=700x399 on=G02
2026-12-03 15:43:20 UTC  APPLY  places=16 changed=11 page_sha256=1dda93ead3e318ec369bf4b906717643b4da526be839e92c20d29e756f74bee6 answers_sha256=6a29f109f2b3a4e122efb9cda34dd90d1b6b571f538ad5d9b2dbb74bfd93c071 unknown_commands=0
2026-12-03 15:43:20 UTC  DONE  all conditions hold
2026-12-03 15:59:05 UTC  DONE  all conditions hold
```
