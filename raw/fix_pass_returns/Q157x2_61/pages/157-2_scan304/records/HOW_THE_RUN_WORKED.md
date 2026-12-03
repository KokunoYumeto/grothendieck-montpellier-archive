# How the run worked: Q157x2_61_157-2_304

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_61_157-2_304

Page: cote 157-2, scan 304. Written by tools/done.py from out/progress.log, 2026-12-03 15:57:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 7 |
| low | 5 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:47:48 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=30
2026-12-03 15:49:08 UTC  CROP  P01 P01_c01.jpg scan_box=619,161,1362,240 size=700x74
2026-12-03 15:49:09 UTC  CROP  P02 P02_c01.jpg scan_box=899,273,1052,352 size=700x361
2026-12-03 15:49:09 UTC  CROP  P04 P04_c01.jpg scan_box=246,354,517,428 size=700x191
2026-12-03 15:49:09 UTC  CROP  P05 P05_c01.jpg scan_box=715,480,1199,610 size=700x188
2026-12-03 15:49:09 UTC  CROP  P06 P06_c01.jpg scan_box=469,693,707,865 size=700x506
2026-12-03 15:49:10 UTC  CROP  P13 P13_c01.jpg scan_box=1444,1006,1568,1115 size=700x615
2026-12-03 15:49:10 UTC  CROP  P16 P16_c01.jpg scan_box=675,1538,888,1650 size=700x368
2026-12-03 15:49:10 UTC  CROP  P17 P17_c01.jpg scan_box=1030,1525,1164,1601 size=700x397
2026-12-03 15:49:10 UTC  CROP  P19 P19_c01.jpg scan_box=753,1786,897,1851 size=700x316 on=G04
2026-12-03 15:49:10 UTC  CROP  P20 P20_c01.jpg scan_box=601,1824,1156,1960 size=700x172
2026-12-03 15:49:11 UTC  CROP  P24 P24_c01.jpg scan_box=884,1937,1499,2100 size=700x186
2026-12-03 15:49:11 UTC  CROP  P26 P26_c01.jpg scan_box=659,2143,866,2211 size=700x230
2026-12-03 15:49:11 UTC  CROP  P27 P27_c01.jpg scan_box=1213,2083,1463,2151 size=700x190
2026-12-03 15:49:12 UTC  CROP  P29 P29_c01.jpg scan_box=47,2123,475,2331 size=700x340 on=page.jpg
2026-12-03 15:49:12 UTC  CROP  P30 P30_c01.jpg scan_box=1094,2151,1382,2230 size=700x192
2026-12-03 15:50:25 UTC  READINGS  places=15 letters=15 seen_sha256=5294975ac127db91d3906a70e94efec7724461b6808aeff1a6e67162c2c29bde
2026-12-03 15:52:03 UTC  CROP  P05 P05_c02.jpg scan_box=1194,458,1415,538 size=700x253
2026-12-03 15:52:04 UTC  CROP  P24 P24_c02.jpg scan_box=47,2004,599,2327 size=700x410 on=page.jpg
2026-12-03 15:52:04 UTC  CROP  P26 P26_c02.jpg scan_box=39,2171,363,2347 size=700x380 on=page.jpg
2026-12-03 15:52:04 UTC  CROP  P13 P13_c02.jpg scan_box=598,1199,695,1268 size=700x498 on=G02
2026-12-03 15:57:48 UTC  APPLY  places=15 changed=11 page_sha256=150d10bee8c25442c340805da1097572aefcb887c996797f7e4197292c13dc70 answers_sha256=d41b139fcf89ce1f592ca19641e5b3f1052dc6427a633ab6ceb115d8ea5ae77d unknown_commands=0
2026-12-03 15:57:48 UTC  DONE  all conditions hold
```
