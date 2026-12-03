# How the run worked: Q157x3_02_157-3_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_02_157-3_007

Page: cote 157-3, scan 7. Written by tools/done.py from out/progress.log, 2026-12-03 18:42:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 3 |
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
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:37:42 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=11
2026-12-03 18:38:46 UTC  CROP  P01 P01_c01.jpg scan_box=516,283,638,400 size=700x671
2026-12-03 18:38:46 UTC  CROP  P02 P02_c01.jpg scan_box=1531,283,1635,350 size=700x451
2026-12-03 18:38:46 UTC  CROP  P03 P03_c01.jpg scan_box=1423,425,1539,495 size=700x422
2026-12-03 18:38:46 UTC  CROP  P04 P04_c01.jpg scan_box=607,699,911,879 size=700x414
2026-12-03 18:38:46 UTC  CROP  P05 P05_c01.jpg scan_box=769,1267,874,1497 size=320x700
2026-12-03 18:38:47 UTC  CROP  P06 P06_c01.jpg scan_box=815,1659,1110,1765 size=700x252
2026-12-03 18:38:47 UTC  CROP  P06 P06_c02.jpg scan_box=1213,1504,1623,1626 size=700x208
2026-12-03 18:38:47 UTC  CROP  P07 P07_c01.jpg scan_box=219,1980,331,2048 size=700x425
2026-12-03 18:38:47 UTC  CROP  P08 P08_c01.jpg scan_box=720,1870,1018,1981 size=700x261
2026-12-03 18:38:47 UTC  CROP  P11 P11_c01.jpg scan_box=1003,2004,1377,2108 size=700x195
2026-12-03 18:38:47 UTC  CROP  P11 P11_c02.jpg scan_box=803,2145,1099,2303 size=700x374
2026-12-03 18:39:13 UTC  CROP  P12 P12_c01.jpg scan_box=63,251,621,650 size=700x501 on=page.jpg
2026-12-03 18:39:13 UTC  CROP  P13 P13_c01.jpg scan_box=669,15,805,92 size=700x396 on=page.jpg
2026-12-03 18:39:51 UTC  READINGS  places=11 letters=11 seen_sha256=c7ec92305f6f8ebd9855d34a5d3632a33f58866defc4ad125e1435581af7d981
2026-12-03 18:40:36 UTC  CROP  P13 P13_c02.jpg scan_box=403,1641,470,1758 size=401x700 on=G03
2026-12-03 18:40:36 UTC  CROP  P06 P06_c03.jpg scan_box=1229,1726,1356,1823 size=700x535
2026-12-03 18:41:14 UTC  CROP  X01 X01_c01.jpg scan_box=32,2155,365,2263 size=700x227 on=G04
2026-12-03 18:42:12 UTC  APPLY  places=11 changed=11 page_sha256=56fba2a91c306841ca945ae1becb20345d29d6467d33d14f0e4dae5e594413bd answers_sha256=c8d052823355040ceb596670686fd0ac98de6749d9e6c41fad868281e8ced511 unknown_commands=0
2026-12-03 18:42:12 UTC  DONE  all conditions hold
```
