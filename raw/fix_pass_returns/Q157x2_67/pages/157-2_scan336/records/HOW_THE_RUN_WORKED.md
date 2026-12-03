# How the run worked: Q157x2_67_157-2_336

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_67_157-2_336

Page: cote 157-2, scan 336. Written by tools/done.py from out/progress.log, 2026-12-03 17:28:20 UTC.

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
| mine | 8 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:22:11 UTC  PLACES  places=11 pictures=6 his=0 placed_by_map=21
2026-12-03 17:23:24 UTC  CROP  P03 P03_c01.jpg scan_box=277,366,497,433 size=700x213
2026-12-03 17:23:25 UTC  CROP  P04 P04_c01.jpg scan_box=1024,392,1425,479 size=700x152
2026-12-03 17:23:25 UTC  CROP  P05 P05_c01.jpg scan_box=530,528,653,600 size=700x410
2026-12-03 17:23:26 UTC  CROP  P06 P06_c01.jpg scan_box=1474,483,1563,550 size=700x527
2026-12-03 17:23:26 UTC  CROP  P07 P07_c01.jpg scan_box=569,704,866,826 size=700x288
2026-12-03 17:23:27 UTC  CROP  P08 P08_c01.jpg scan_box=281,812,743,945 size=700x202
2026-12-03 17:23:27 UTC  CROP  P11 P11_c01.jpg scan_box=1238,1274,1382,1357 size=700x403
2026-12-03 17:23:27 UTC  CROP  P12 P12_c01.jpg scan_box=279,1451,386,1529 size=700x510
2026-12-03 17:23:28 UTC  CROP  P13 P13_c01.jpg scan_box=404,1643,689,1739 size=700x236
2026-12-03 17:23:28 UTC  CROP  P15 P15_c01.jpg scan_box=1154,1666,1305,1745 size=700x366
2026-12-03 17:23:29 UTC  CROP  P21 P21_c01.jpg scan_box=1111,2268,1426,2323 size=700x122
2026-12-03 17:23:29 UTC  CROP  X01 X01_c01.jpg scan_box=889,1513,979,1572 size=700x459 on=G05
2026-12-03 17:23:30 UTC  CROP  X02 X02_c01.jpg scan_box=819,1604,918,1661 size=700x403 on=G05
2026-12-03 17:25:29 UTC  READINGS  places=11 letters=11 seen_sha256=0eaf72f601d2ca7ed6dba957d73cffe7b4590f50b3f0e8bf80c5e811cf1882cf
2026-12-03 17:28:20 UTC  APPLY  places=11 changed=13 page_sha256=739eb9faa4a4368e3e3929e576e1c81d69f42b149484659149918ec4ed205d2b answers_sha256=12886c7a75238d15d79a58dcaeda5ec1981317dc4d5b8cd7c23d6d5a246d04be unknown_commands=0
2026-12-03 17:28:20 UTC  DONE  all conditions hold
```
