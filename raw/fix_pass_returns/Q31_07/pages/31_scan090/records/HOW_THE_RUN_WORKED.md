# How the run worked: Q31_07_31_090

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q31_07_31_090

Page: cote 31, scan 90. Written by tools/done.py from out/progress.log, 2026-12-02 13:40:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:01:37 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=13
2026-12-02 13:04:05 UTC  CROP  P01 P01_c01.jpg scan_box=599,204,808,324 size=700x402
2026-12-02 13:04:06 UTC  CROP  P02 P02_c01.jpg scan_box=1144,322,1275,398 size=700x406
2026-12-02 13:04:07 UTC  CROP  P03 P03_c01.jpg scan_box=799,423,1144,530 size=700x217
2026-12-02 13:04:07 UTC  CROP  P05 P05_c01.jpg scan_box=409,781,515,888 size=693x700
2026-12-02 13:04:08 UTC  CROP  P05 P05_c02.jpg scan_box=1155,797,1261,884 size=700x575
2026-12-02 13:04:09 UTC  CROP  P07 P07_c01.jpg scan_box=569,1311,798,1411 size=700x306
2026-12-02 13:04:10 UTC  CROP  P11 P11_c01.jpg scan_box=1252,1560,1491,1686 size=700x369
2026-12-02 13:04:10 UTC  CROP  P13 P13_c01.jpg scan_box=1463,1722,1544,1788 size=700x570
2026-12-02 13:05:26 UTC  CROP  P05 P05_c03.jpg scan_box=1371,789,1494,894 size=700x598
2026-12-02 13:06:24 UTC  READINGS  places=7 letters=14 seen_sha256=024de2b2a6da3feecb62120208612175616971ac4dcdfbd28dae8017e88d90f0
2026-12-02 13:08:25 UTC  CROP  X01 X01_c01.jpg scan_box=882,1482,1082,1564 size=700x287 on=G03
2026-12-02 13:10:11 UTC  APPLY  places=7 changed=4 page_sha256=50e50da54c88cc1da46006b19d890de269f1d2542ffa57797f1c807e42c4ee9b answers_sha256=6b322f23409c37973e5f5a0b59382276c5e073a6cfe3e5991210891a73757629 unknown_commands=1
2026-12-02 13:10:12 UTC  DONE  all conditions hold
2026-12-02 13:40:54 UTC  DONE  all conditions hold
```
