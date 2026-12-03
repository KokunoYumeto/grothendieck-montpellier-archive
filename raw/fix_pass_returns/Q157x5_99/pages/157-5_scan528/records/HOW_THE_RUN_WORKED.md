# How the run worked: Q157x5_99_157-5_528

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_99_157-5_528

Page: cote 157-5, scan 528. Written by tools/done.py from out/progress.log, 2026-12-03 16:04:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 2 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:50:33 UTC  PLACES  places=9 pictures=3 his=0 placed_by_map=23
2026-12-03 15:51:08 UTC  CROP  P01 P01_c01.jpg scan_box=239,115,1043,180 size=700x57
2026-12-03 15:51:08 UTC  CROP  P02 P02_c01.jpg scan_box=1115,196,1309,300 size=700x375
2026-12-03 15:51:08 UTC  CROP  P03 P03_c01.jpg scan_box=1020,362,1167,468 size=700x505
2026-12-03 15:51:09 UTC  CROP  P07 P07_c01.jpg scan_box=1224,700,1637,817 size=700x198
2026-12-03 15:51:09 UTC  CROP  P09 P09_c01.jpg scan_box=305,1179,481,1298 size=700x473
2026-12-03 15:51:09 UTC  CROP  P11 P11_c01.jpg scan_box=807,1486,1044,1577 size=700x269
2026-12-03 15:51:10 UTC  CROP  P12 P12_c01.jpg scan_box=896,1590,1022,1668 size=700x433
2026-12-03 15:51:10 UTC  CROP  P21 P21_c01.jpg scan_box=445,2183,664,2308 size=700x400
2026-12-03 15:52:13 UTC  CROP  P24 P24_c01.jpg scan_box=1566,1096,1662,1193 size=693x700
2026-12-03 15:52:53 UTC  READINGS  places=9 letters=9 seen_sha256=0842e78512bf3ee8bba7a0e1e1609ec4808ef349d320baf8c20a5c256f6235a2
2026-12-03 15:54:24 UTC  CROP  P24 P24_c02.jpg scan_box=1482,1083,1682,1299 size=648x700 on=page.jpg
2026-12-03 15:54:25 UTC  CROP  X02 X02_c01.jpg scan_box=614,2124,778,2217 size=700x397 on=G02
2026-12-03 15:54:25 UTC  CROP  X01 X01_c01.jpg scan_box=407,960,575,1057 size=700x404 on=G02
2026-12-03 15:56:05 UTC  APPLY  places=9 changed=8 page_sha256=d9caa8c1e3a230b5058d22fdc722168124a7b77d8c022807c6dfd88139233ce6 answers_sha256=690454c1acd16404566f5287780e2b0b327122feba8bd296d2baa7dcf9ee2f93 unknown_commands=0
2026-12-03 15:56:05 UTC  DONE  all conditions hold
2026-12-03 16:04:13 UTC  DONE  all conditions hold
```
