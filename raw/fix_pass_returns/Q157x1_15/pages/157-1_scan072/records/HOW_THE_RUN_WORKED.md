# How the run worked: Q157x1_15_157-1_072

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_15_157-1_072

Page: cote 157-1, scan 72. Written by tools/done.py from out/progress.log, 2026-12-03 16:16:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| low | 4 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:10:02 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=30
2026-12-03 16:11:35 UTC  CROP  P01 P01_c01.jpg scan_box=569,115,1078,205 size=700x124
2026-12-03 16:11:36 UTC  CROP  P02 P02_c01.jpg scan_box=243,328,545,420 size=700x213
2026-12-03 16:11:36 UTC  CROP  P05 P05_c01.jpg scan_box=648,413,1111,511 size=700x148
2026-12-03 16:11:36 UTC  CROP  P15 P15_c01.jpg scan_box=994,1193,1105,1273 size=700x505
2026-12-03 16:11:37 UTC  CROP  P17 P17_c01.jpg scan_box=1445,1178,1668,1273 size=700x298
2026-12-03 16:11:37 UTC  CROP  P20 P20_c01.jpg scan_box=617,1392,1038,1474 size=700x136
2026-12-03 16:11:37 UTC  CROP  P21 P21_c01.jpg scan_box=866,1486,1058,1544 size=700x211
2026-12-03 16:11:37 UTC  CROP  P22 P22_c01.jpg scan_box=257,1626,787,1706 size=700x106
2026-12-03 16:11:38 UTC  CROP  P24 P24_c01.jpg scan_box=388,1869,722,1998 size=700x270
2026-12-03 16:11:38 UTC  CROP  P24 P24_c02.jpg scan_box=449,1694,714,1863 size=700x446
2026-12-03 16:11:38 UTC  CROP  P28 P28_c01.jpg scan_box=1221,2191,1556,2282 size=700x190
2026-12-03 16:11:38 UTC  CROP  P29 P29_c01.jpg scan_box=1463,2178,1641,2247 size=700x271
2026-12-03 16:11:39 UTC  CROP  P31 P31_c01.jpg scan_box=830,15,942,92 size=700x481 on=page.jpg
2026-12-03 16:11:39 UTC  CROP  P31 P31_c02.jpg scan_box=39,2262,136,2350 size=700x635 on=page.jpg
2026-12-03 16:12:19 UTC  CROP  P31 P31_c03.jpg scan_box=1565,23,1669,108 size=700x572 on=page.jpg
2026-12-03 16:13:17 UTC  READINGS  places=12 letters=12 seen_sha256=aaa9f1935b3c02d45b8e6227b804bd28f6c6573a8d377b3048adf249e579bb7b
2026-12-03 16:15:19 UTC  CROP  X01 X01_c01.jpg scan_box=1139,940,1489,1029 size=700x178 on=G02
2026-12-03 16:16:15 UTC  APPLY  places=12 changed=9 page_sha256=3a1378cd05d999488ef1090fd6507af8f2f8a37d761b3de3a5aff42a0863ddc1 answers_sha256=acd9d33a07ed5ea835e14e1d3ed37da42c121983a03e76152a01d38e350057f9 unknown_commands=0
2026-12-03 16:16:15 UTC  DONE  all conditions hold
```
