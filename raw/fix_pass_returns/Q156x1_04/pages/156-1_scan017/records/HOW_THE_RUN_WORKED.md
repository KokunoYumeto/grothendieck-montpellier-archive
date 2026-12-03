# How the run worked: Q156x1_04_156-1_017

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x1_04_156-1_017

Page: cote 156-1, scan 17. Written by tools/done.py from out/progress.log, 2026-12-03 15:02:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 3 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 4 |
| PLAIN | 1 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 4 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:52:04 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=15
2026-12-03 14:53:28 UTC  CROP  P01 P01_c01.jpg scan_box=802,137,1262,227 size=700x137
2026-12-03 14:53:29 UTC  CROP  P02 P02_c01.jpg scan_box=1150,182,1378,262 size=700x246
2026-12-03 14:53:29 UTC  CROP  P02 P02_c02.jpg scan_box=490,365,743,450 size=700x235
2026-12-03 14:53:29 UTC  CROP  P03 P03_c01.jpg scan_box=278,948,372,1002 size=700x402
2026-12-03 14:53:29 UTC  CROP  P04 P04_c01.jpg scan_box=798,906,880,960 size=700x461
2026-12-03 14:53:29 UTC  CROP  P05 P05_c01.jpg scan_box=1242,962,1486,1042 size=700x230
2026-12-03 14:53:29 UTC  CROP  P07 P07_c01.jpg scan_box=1271,1034,1637,1157 size=700x235
2026-12-03 14:53:30 UTC  CROP  P08 P08_c01.jpg scan_box=668,1222,758,1294 size=700x560
2026-12-03 14:53:30 UTC  CROP  P09 P09_c01.jpg scan_box=257,1351,319,1413 size=700x700 on=G04
2026-12-03 14:53:30 UTC  CROP  P10 P10_c01.jpg scan_box=363,1328,615,1413 size=700x236
2026-12-03 14:53:30 UTC  CROP  P11 P11_c01.jpg scan_box=382,1466,454,1523 size=700x554
2026-12-03 14:53:30 UTC  CROP  P12 P12_c01.jpg scan_box=843,1744,1217,1884 size=700x262
2026-12-03 14:53:31 UTC  CROP  P13 P13_c01.jpg scan_box=1292,1853,1508,1993 size=700x454
2026-12-03 14:53:31 UTC  CROP  P14 P14_c01.jpg scan_box=464,2016,899,2140 size=700x200
2026-12-03 14:53:31 UTC  CROP  P15 P15_c01.jpg scan_box=1235,2079,1635,2145 size=700x116
2026-12-03 14:53:31 UTC  CROP  P16 P16_c01.jpg scan_box=670,2184,740,2264 size=612x700
2026-12-03 14:55:38 UTC  READINGS  places=16 letters=32 seen_sha256=3ec4eeb5cc6f82a31a1648d2218bef822ca0d4e4848ac6d32ebbd530f7f4d803
2026-12-03 14:57:52 UTC  CROP  P15 P15_c02.jpg scan_box=1249,2080,1651,2181 size=700x176
2026-12-03 14:57:53 UTC  CROP  X01 X01_c01.jpg scan_box=551,2202,638,2297 size=641x700 on=G05
2026-12-03 15:01:46 UTC  APPLY-STOPPED  out/extra.tsv, row 1: the text under `before` stands 2 times in sealed/base.tex; give a stretch that stands there once, copied exactly (a word or two beside it as they stand, in both columns).
2026-12-03 15:02:07 UTC  APPLY  places=16 changed=12 page_sha256=b0e1f7073168f8d30418bc96a867dacd7f5db392af3d863fedc4e5e7a20f54d0 answers_sha256=97acc8bf7d27907e560182bf3f18a090a9c9b8ddeba029f826764adff7973f87 unknown_commands=0
2026-12-03 15:02:07 UTC  DONE  all conditions hold
```
