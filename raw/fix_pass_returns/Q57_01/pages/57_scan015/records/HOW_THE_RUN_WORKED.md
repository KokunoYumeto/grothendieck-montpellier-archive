# How the run worked: Q57_01_57_015

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_01_57_015

Page: cote 57, scan 15. Written by tools/done.py from out/progress.log, 2026-12-03 15:24:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 7 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:17:59 UTC  PLACES  places=16 pictures=3 his=0 placed_by_map=16
2026-12-03 15:19:09 UTC  CROP  P01 P01_c01.jpg scan_box=411,69,509,128 size=700x421
2026-12-03 15:19:09 UTC  CROP  P02 P02_c01.jpg scan_box=503,217,623,291 size=700x432
2026-12-03 15:19:10 UTC  CROP  P03 P03_c01.jpg scan_box=489,311,778,407 size=700x233
2026-12-03 15:19:10 UTC  CROP  P04 P04_c01.jpg scan_box=359,412,493,482 size=700x366
2026-12-03 15:19:10 UTC  CROP  P05 P05_c01.jpg scan_box=1043,223,1252,316 size=700x311
2026-12-03 15:19:10 UTC  CROP  P07 P07_c01.jpg scan_box=587,606,867,728 size=700x305
2026-12-03 15:19:10 UTC  CROP  P07 P07_c02.jpg scan_box=989,662,1294,831 size=700x388
2026-12-03 15:19:11 UTC  CROP  P08 P08_c01.jpg scan_box=104,774,239,850 size=700x394
2026-12-03 15:19:11 UTC  CROP  P10 P10_c01.jpg scan_box=656,745,935,838 size=700x233
2026-12-03 15:19:11 UTC  CROP  P11 P11_c01.jpg scan_box=848,882,1014,949 size=700x283
2026-12-03 15:19:11 UTC  CROP  P12 P12_c01.jpg scan_box=1268,868,1521,941 size=700x202
2026-12-03 15:19:11 UTC  CROP  P13 P13_c01.jpg scan_box=354,971,502,1027 size=700x265
2026-12-03 15:19:12 UTC  CROP  P15 P15_c01.jpg scan_box=732,949,990,1029 size=700x217
2026-12-03 15:19:12 UTC  CROP  P16 P16_c01.jpg scan_box=1009,943,1328,1013 size=700x154
2026-12-03 15:19:12 UTC  CROP  P18 P18_c01.jpg scan_box=26,868,285,1018 size=700x405 on=G03
2026-12-03 15:20:05 UTC  CROP  P05 P05_c02.jpg scan_box=1038,105,1495,301 size=700x300 on=page.jpg
2026-12-03 15:20:05 UTC  CROP  P19 P19_c01.jpg scan_box=999,673,1288,838 size=700x400 on=G03
2026-12-03 15:20:05 UTC  CROP  P20 P20_c01.jpg scan_box=10,953,73,1070 size=377x700 on=page.jpg
2026-12-03 15:20:05 UTC  CROP  P15 P15_c02.jpg scan_box=718,941,865,1034 size=700x443
2026-12-03 15:20:55 UTC  READINGS  places=16 letters=29 seen_sha256=1b2f458d67d41a912c8adeaa498b6c2b5ba64f95ff94aac8ed7f90f18f9cf037
2026-12-03 15:21:57 UTC  CROP  P03 P03_c02.jpg scan_box=300,329,427,405 size=700x419
2026-12-03 15:21:58 UTC  CROP  P07 P07_c03.jpg scan_box=691,611,782,703 size=692x700
2026-12-03 15:22:39 UTC  CROP  P03 P03_c03.jpg scan_box=106,332,376,411 size=700x205
2026-12-03 15:24:46 UTC  APPLY  places=16 changed=9 page_sha256=b302bbc19d9ddd969e9cf77fd03f54ec8c091e78e8991cd517f78bce7a04f11d answers_sha256=6599467867afd91dc320cf989737026596a00cee7aa2cec49c1a8592e88273ba unknown_commands=0
2026-12-03 15:24:46 UTC  DONE  all conditions hold
```
