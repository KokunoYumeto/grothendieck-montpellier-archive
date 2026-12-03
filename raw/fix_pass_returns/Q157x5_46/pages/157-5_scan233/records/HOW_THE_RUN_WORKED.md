# How the run worked: Q157x5_46_157-5_233

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_46_157-5_233

Page: cote 157-5, scan 233. Written by tools/done.py from out/progress.log, 2026-12-03 15:35:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 5 |
| SENSE | 4 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| low | 3 |
| medium | 8 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| changed, without a close-up | 1 |

Changed without a close-up: P29 (none (G03 x0.55)).

## The log

```
2026-12-03 15:12:19 UTC  PLACES  places=17 pictures=3 his=0 placed_by_map=31
2026-12-03 15:14:09 UTC  CROP  P01 P01_c01.jpg scan_box=1018,96,1502,214 size=700x171
2026-12-03 15:14:09 UTC  CROP  P04 P04_c01.jpg scan_box=240,438,613,563 size=700x235
2026-12-03 15:14:10 UTC  CROP  P06 P06_c01.jpg scan_box=880,508,1081,640 size=700x460
2026-12-03 15:14:11 UTC  CROP  P07 P07_c01.jpg scan_box=1342,483,1467,580 size=700x543
2026-12-03 15:14:12 UTC  CROP  P08 P08_c01.jpg scan_box=253,652,878,767 size=700x129
2026-12-03 15:14:12 UTC  CROP  P12 P12_c01.jpg scan_box=466,1076,1159,1203 size=700x128
2026-12-03 15:14:13 UTC  CROP  P13 P13_c01.jpg scan_box=317,1130,1016,1272 size=700x142
2026-12-03 15:14:14 UTC  CROP  P15 P15_c01.jpg scan_box=392,1259,1215,1501 size=700x206
2026-12-03 15:14:14 UTC  CROP  P17 P17_c01.jpg scan_box=292,1472,736,1623 size=700x238
2026-12-03 15:14:15 UTC  CROP  P18 P18_c01.jpg scan_box=1137,1376,1486,1498 size=700x245
2026-12-03 15:14:16 UTC  CROP  P20 P20_c01.jpg scan_box=1037,1463,1278,1606 size=700x415
2026-12-03 15:14:17 UTC  CROP  P21 P21_c01.jpg scan_box=956,1713,1376,1840 size=700x212
2026-12-03 15:14:18 UTC  CROP  P23 P23_c01.jpg scan_box=435,1801,768,1934 size=700x280
2026-12-03 15:14:18 UTC  CROP  P25 P25_c01.jpg scan_box=854,1892,1374,2026 size=700x180
2026-12-03 15:14:19 UTC  CROP  P28 P28_c01.jpg scan_box=305,2187,710,2305 size=700x204
2026-12-03 15:14:20 UTC  CROP  P32 P32_c01.jpg scan_box=28,1563,671,2097 size=700x581 on=G03
2026-12-03 15:14:20 UTC  CROP  P32 P32_c02.jpg scan_box=17,1868,660,2356 size=700x531 on=G03
2026-12-03 15:16:39 UTC  CROP  P17 P17_c02.jpg scan_box=621,1430,866,1552 size=700x349
2026-12-03 15:16:40 UTC  CROP  P15 P15_c02.jpg scan_box=527,1403,750,1492 size=700x279
2026-12-03 15:16:40 UTC  CROP  P32 P32_c03.jpg scan_box=383,1537,799,2095 size=522x700 on=G03
2026-12-03 15:18:06 UTC  READINGS  places=17 letters=17 seen_sha256=e1fa7d08cf837df0bf66a63aa2a8d0b223f792a4dbbc98d566763c6355139c58
2026-12-03 15:22:17 UTC  APPLY  places=17 changed=17 page_sha256=a79cb068cec549aa229c9e6dd0248a25fec4249b4367ffaaffa6bd06fafc1e5d answers_sha256=1e96dceb76c03a16dc441c2c5f5b26c2e545375de5d9185f4c844d06f1e81af4 unknown_commands=0
2026-12-03 15:22:17 UTC  DONE  all conditions hold
2026-12-03 15:35:32 UTC  DONE  all conditions hold
```
