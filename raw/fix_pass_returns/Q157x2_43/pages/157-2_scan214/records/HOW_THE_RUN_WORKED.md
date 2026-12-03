# How the run worked: Q157x2_43_157-2_214

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_43_157-2_214

Page: cote 157-2, scan 214. Written by tools/done.py from out/progress.log, 2026-12-03 16:07:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 3 |
| low | 3 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:36:17 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=27
2026-12-03 15:38:05 UTC  CROP  P01 P01_c01.jpg scan_box=366,100,919,300 size=700x253
2026-12-03 15:38:05 UTC  CROP  P03 P03_c01.jpg scan_box=230,466,582,592 size=700x251
2026-12-03 15:38:05 UTC  CROP  P07 P07_c01.jpg scan_box=599,632,728,733 size=700x548
2026-12-03 15:38:06 UTC  CROP  P09 P09_c01.jpg scan_box=300,864,659,1002 size=700x269
2026-12-03 15:38:06 UTC  CROP  P16 P16_c01.jpg scan_box=814,1427,1069,1571 size=700x395
2026-12-03 15:38:07 UTC  CROP  P17 P17_c01.jpg scan_box=460,1537,824,1665 size=700x246
2026-12-03 15:38:07 UTC  CROP  P18 P18_c01.jpg scan_box=998,1504,1200,1633 size=700x447
2026-12-03 15:38:07 UTC  CROP  P22 P22_c01.jpg scan_box=1161,1696,1293,1805 size=700x578
2026-12-03 15:38:08 UTC  CROP  P26 P26_c01.jpg scan_box=1113,1948,1331,2058 size=700x353
2026-12-03 15:38:08 UTC  CROP  P27 P27_c01.jpg scan_box=670,2086,1143,2187 size=700x149
2026-12-03 15:38:08 UTC  CROP  P29 P29_c01.jpg scan_box=15,573,427,1108 size=539x700 on=page.jpg
2026-12-03 15:38:09 UTC  CROP  P30 P30_c01.jpg scan_box=15,836,595,1359 size=700x631 on=page.jpg
2026-12-03 15:38:09 UTC  CROP  P31 P31_c01.jpg scan_box=11,1239,547,1813 size=654x700 on=page.jpg
2026-12-03 15:38:09 UTC  CROP  P32 P32_c01.jpg scan_box=1315,237,1661,497 size=700x526 on=G01
2026-12-03 15:38:10 UTC  CROP  P32 P32_c02.jpg scan_box=1139,567,1523,710 size=700x261 on=G01
2026-12-03 15:41:06 UTC  READINGS  places=14 letters=14 seen_sha256=9e1d53fd5a6719708fe91e6afd4fe332b84d0c1568c07923708a1484ca2df026
2026-12-03 15:42:53 UTC  CROP  P32 P32_c03.jpg scan_box=291,832,591,1255 size=496x700 on=page.jpg
2026-12-03 15:44:12 UTC  CROP  X01 X01_c01.jpg scan_box=216,922,702,1044 size=700x176 on=G02
2026-12-03 15:46:32 UTC  APPLY  places=14 changed=11 page_sha256=29516386fd2a9f1125a62285425b6e8a42df81f33d2dcfc3d752af8eeee36c3a answers_sha256=1d971657f4b79c4cbb00140300c93805076300c4afbf3861b726754cf1bbfc9a unknown_commands=0
2026-12-03 15:46:32 UTC  DONE  all conditions hold
2026-12-03 16:07:31 UTC  DONE  all conditions hold
```
