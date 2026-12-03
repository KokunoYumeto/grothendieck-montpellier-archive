# How the run worked: Q157x5_03_157-5_014

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_03_157-5_014

Page: cote 157-5, scan 14. Written by tools/done.py from out/progress.log, 2026-12-03 17:19:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SKELETON | 5 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 8 |
| low | 6 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| changed, without a close-up | 2 |
| kept, on a close-up | 7 |

Changed without a close-up: P11 (none (G03 x0.70)), P13 (none (G03 x0.70)).

## The log

```
2026-12-03 16:55:20 UTC  PLACES  places=17 pictures=7 his=0 placed_by_map=31
2026-12-03 16:56:37 UTC  CROP  P01 P01_c01.jpg scan_box=1125,108,1245,212 size=700x607
2026-12-03 16:56:38 UTC  CROP  P02 P02_c01.jpg scan_box=1268,96,1403,185 size=700x461
2026-12-03 16:56:38 UTC  CROP  P03 P03_c01.jpg scan_box=1408,99,1664,213 size=700x312
2026-12-03 16:56:38 UTC  CROP  P04 P04_c01.jpg scan_box=1221,199,1415,274 size=700x271
2026-12-03 16:56:38 UTC  CROP  P07 P07_c01.jpg scan_box=282,429,550,495 size=700x172
2026-12-03 16:56:38 UTC  CROP  P10 P10_c01.jpg scan_box=904,685,1080,1055 size=333x700
2026-12-03 16:56:39 UTC  CROP  P10 P10_c02.jpg scan_box=369,562,469,674 size=625x700
2026-12-03 16:56:39 UTC  CROP  P14 P14_c01.jpg scan_box=1144,1192,1656,1298 size=700x145
2026-12-03 16:56:39 UTC  CROP  P15 P15_c01.jpg scan_box=1212,1343,1332,1417 size=700x432
2026-12-03 16:56:39 UTC  CROP  P18 P18_c01.jpg scan_box=961,1552,1129,1627 size=700x312
2026-12-03 16:56:40 UTC  CROP  P20 P20_c01.jpg scan_box=352,1730,775,1809 size=700x131
2026-12-03 16:56:40 UTC  CROP  P26 P26_c01.jpg scan_box=698,2052,841,2131 size=700x387
2026-12-03 16:56:40 UTC  CROP  P32 P32_c01.jpg scan_box=11,23,416,576 size=513x700 on=page.jpg
2026-12-03 16:56:40 UTC  CROP  P33 P33_c01.jpg scan_box=1055,11,1655,336 size=700x379 on=page.jpg
2026-12-03 16:56:41 UTC  CROP  P34 P34_c01.jpg scan_box=699,23,1159,132 size=700x166 on=page.jpg
2026-12-03 16:56:41 UTC  CROP  P36 P36_c01.jpg scan_box=11,1398,552,1898 size=700x647 on=page.jpg
2026-12-03 16:56:41 UTC  CROP  P36 P36_c02.jpg scan_box=7,1862,596,2354 size=700x585 on=page.jpg
2026-12-03 16:57:41 UTC  CROP  P04 P04_c02.jpg scan_box=1330,209,1482,280 size=700x327
2026-12-03 16:57:41 UTC  CROP  X01 X01_c01.jpg scan_box=1344,1425,1610,1499 size=700x195 on=G05
2026-12-03 16:57:41 UTC  CROP  X02 X02_c01.jpg scan_box=1239,1533,1496,1616 size=700x226 on=G05
2026-12-03 16:57:42 UTC  CROP  X03 X03_c01.jpg scan_box=1039,1927,1235,1997 size=700x250 on=G06
2026-12-03 16:59:04 UTC  READINGS  places=17 letters=17 seen_sha256=7884105899f77cbee94ad1d6df0c3fdbc29936a63fd4a637dc487fc15a1fdfea
2026-12-03 17:00:43 UTC  CROP  X04 X04_c01.jpg scan_box=747,1641,1163,1765 size=700x209 on=G05
2026-12-03 17:02:22 UTC  APPLY  places=17 changed=14 page_sha256=29530508b752ff38656cdd944db647960fdbfdd4e1e727c355eb7cc6305e9dd6 answers_sha256=79da4073ab549d02544547e18ae499765027857056c644e5b6cd1914877b0d39 unknown_commands=0
2026-12-03 17:02:23 UTC  DONE  all conditions hold
2026-12-03 17:19:32 UTC  DONE  all conditions hold
```
