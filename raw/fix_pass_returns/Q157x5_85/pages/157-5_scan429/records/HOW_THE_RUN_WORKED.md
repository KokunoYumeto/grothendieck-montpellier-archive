# How the run worked: Q157x5_85_157-5_429

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_85_157-5_429

Page: cote 157-5, scan 429. Written by tools/done.py from out/progress.log, 2026-12-03 16:18:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:07:25 UTC  PLACES  places=11 pictures=3 his=0 placed_by_map=20
2026-12-03 16:09:08 UTC  CROP  P01 P01_c01.jpg scan_box=1116,16,1514,205 size=700x332
2026-12-03 16:09:09 UTC  CROP  P02 P02_c01.jpg scan_box=452,190,806,311 size=700x239
2026-12-03 16:09:09 UTC  CROP  P03 P03_c01.jpg scan_box=1059,162,1540,274 size=700x163
2026-12-03 16:09:09 UTC  CROP  P04 P04_c01.jpg scan_box=1214,338,1346,434 size=700x509
2026-12-03 16:09:09 UTC  CROP  P05 P05_c01.jpg scan_box=1059,600,1174,682 size=700x499
2026-12-03 16:09:09 UTC  CROP  P06 P06_c01.jpg scan_box=1309,720,1541,827 size=700x323
2026-12-03 16:09:10 UTC  CROP  P08 P08_c01.jpg scan_box=229,960,676,1138 size=700x279
2026-12-03 16:09:10 UTC  CROP  P13 P13_c01.jpg scan_box=169,1355,482,1537 size=700x407 on=G03
2026-12-03 16:09:10 UTC  CROP  P15 P15_c01.jpg scan_box=1488,1351,1641,1457 size=700x485 on=G03
2026-12-03 16:09:10 UTC  CROP  P17 P17_c01.jpg scan_box=944,1695,1663,1818 size=700x120
2026-12-03 16:09:10 UTC  CROP  P21 P21_c01.jpg scan_box=17,886,669,1218 size=700x356 on=G02
2026-12-03 16:09:11 UTC  CROP  P21 P21_c02.jpg scan_box=17,1132,635,1499 size=700x416 on=G02
2026-12-03 16:09:11 UTC  CROP  P21 P21_c03.jpg scan_box=12,1430,416,1825 size=700x684 on=G02
2026-12-03 16:11:36 UTC  READINGS  places=11 letters=11 seen_sha256=9f6250c6e28ffa69fdf7c218258125315a3173f8706d40e577830c4cf736d081
2026-12-03 16:15:32 UTC  APPLY  places=11 changed=10 page_sha256=8a9b5e164a2ebafce284e74ee502efed00c364725399064602a21457c98114b8 answers_sha256=eb4802b7dc0f16a922b8b87f65c59d837f13f8da5a06f6b113d183de86840e61 unknown_commands=0
2026-12-03 16:15:32 UTC  DONE  all conditions hold
2026-12-03 16:18:13 UTC  DONE  all conditions hold
```
