# How the run worked: Q157x5_84_157-5_422

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_84_157-5_422

Page: cote 157-5, scan 422. Written by tools/done.py from out/progress.log, 2026-12-03 15:29:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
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
| INK | 3 |
| PAGE | 3 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:26:36 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=19
2026-12-03 15:27:05 UTC  CROP  P01 P01_c01.jpg scan_box=207,118,585,217 size=700x183
2026-12-03 15:27:05 UTC  CROP  P02 P02_c01.jpg scan_box=1134,168,1266,248 size=700x424
2026-12-03 15:27:06 UTC  CROP  P04 P04_c01.jpg scan_box=1057,343,1352,410 size=700x159
2026-12-03 15:27:07 UTC  CROP  P06 P06_c01.jpg scan_box=1340,788,1493,888 size=700x458
2026-12-03 15:27:07 UTC  CROP  P08 P08_c01.jpg scan_box=224,1115,566,1240 size=700x256
2026-12-03 15:27:08 UTC  CROP  P09 P09_c01.jpg scan_box=1397,996,1582,1119 size=700x465
2026-12-03 15:27:09 UTC  CROP  P13 P13_c01.jpg scan_box=1372,1540,1682,1655 size=700x260
2026-12-03 15:27:11 UTC  CROP  P14 P14_c01.jpg scan_box=997,1698,1158,1803 size=700x457
2026-12-03 15:27:12 UTC  CROP  P16 P16_c01.jpg scan_box=952,1892,1060,1987 size=700x616
2026-12-03 15:27:12 UTC  CROP  P18 P18_c01.jpg scan_box=965,2019,1105,2069 size=700x250 on=G04
2026-12-03 15:27:13 UTC  CROP  P19 P19_c01.jpg scan_box=639,2100,1033,2305 size=700x364
2026-12-03 15:27:14 UTC  CROP  P19 P19_c02.jpg scan_box=1160,2023,1654,2227 size=700x289
2026-12-03 15:27:52 UTC  READINGS  places=11 letters=11 seen_sha256=d8dbaa3cdb45edb41423d0ac44cdc6710a7f4dafbe2bccd6fcbc80766a2d23c9
2026-12-03 15:29:19 UTC  APPLY  places=11 changed=10 page_sha256=5e346dfc83a42a44f6b446c3d764fd80bb14570b6476cef70877b7a483c4503a answers_sha256=781dd1d04b2a6b2b8a4affe2f6a02f0bd7b56977ae3bdf3c6bb976a81ac54f19 unknown_commands=0
2026-12-03 15:29:19 UTC  DONE  all conditions hold
```
