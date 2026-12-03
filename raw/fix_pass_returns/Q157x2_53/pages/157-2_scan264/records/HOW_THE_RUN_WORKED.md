# How the run worked: Q157x2_53_157-2_264

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_53_157-2_264

Page: cote 157-2, scan 264. Written by tools/done.py from out/progress.log, 2026-12-03 15:58:20 UTC.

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
| INK | 7 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 5 |
| medium | 4 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:49:04 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=20
2026-12-03 15:50:26 UTC  CROP  P01 P01_c01.jpg scan_box=746,178,1131,268 size=700x164
2026-12-03 15:50:27 UTC  CROP  P05 P05_c01.jpg scan_box=1064,736,1312,813 size=700x217
2026-12-03 15:50:28 UTC  CROP  P06 P06_c01.jpg scan_box=880,805,1369,889 size=700x120
2026-12-03 15:50:29 UTC  CROP  P10 P10_c01.jpg scan_box=754,1053,885,1124 size=700x379
2026-12-03 15:50:29 UTC  CROP  P12 P12_c01.jpg scan_box=786,1111,959,1185 size=700x299 on=G02
2026-12-03 15:50:30 UTC  CROP  P14 P14_c01.jpg scan_box=802,1221,900,1295 size=700x529
2026-12-03 15:50:31 UTC  CROP  P15 P15_c01.jpg scan_box=1313,1225,1651,1308 size=700x172
2026-12-03 15:50:31 UTC  CROP  P16 P16_c01.jpg scan_box=309,1445,617,1541 size=700x218 on=G04
2026-12-03 15:50:32 UTC  CROP  P17 P17_c01.jpg scan_box=228,1784,343,1875 size=700x554 on=G04
2026-12-03 15:50:32 UTC  CROP  P18 P18_c01.jpg scan_box=1207,1693,1553,1772 size=700x160 on=G04
2026-12-03 15:50:33 UTC  CROP  P19 P19_c01.jpg scan_box=895,1850,1111,1952 size=700x331
2026-12-03 15:50:33 UTC  CROP  P21 P21_c01.jpg scan_box=3,928,287,1375 size=445x700 on=page.jpg
2026-12-03 15:50:34 UTC  CROP  P21 P21_c02.jpg scan_box=3,1334,287,1801 size=426x700 on=page.jpg
2026-12-03 15:53:20 UTC  CROP  P21 P21_c03.jpg scan_box=56,966,429,1364 size=656x700 on=G03
2026-12-03 15:54:47 UTC  READINGS  places=12 letters=12 seen_sha256=12f4515df5d7fb6c5cef827089a9bd92d4f7633f26f11171a855290f9d3f2621
2026-12-03 15:58:20 UTC  APPLY  places=12 changed=8 page_sha256=2b6bee7259b7890c043f52cf26f7925e056d56d053ba6c7fd2bd28f35cb585a3 answers_sha256=6cf92950dbda95552f984773f8ad1b4e9848676fdadb7f7924a02c19a861b4be unknown_commands=0
2026-12-03 15:58:20 UTC  DONE  all conditions hold
```
