# How the run worked: Q157x5_15_157-5_076

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_15_157-5_076

Page: cote 157-5, scan 76. Written by tools/done.py from out/progress.log, 2026-12-03 15:58:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:51:36 UTC  PLACES  places=10 pictures=3 his=0 placed_by_map=17
2026-12-03 15:52:34 UTC  CROP  P01 P01_c01.jpg scan_box=1442,157,1584,243 size=700x424
2026-12-03 15:52:35 UTC  CROP  P04 P04_c01.jpg scan_box=1184,457,1528,581 size=700x252
2026-12-03 15:52:35 UTC  CROP  P06 P06_c01.jpg scan_box=1182,606,1313,701 size=700x508
2026-12-03 15:52:35 UTC  CROP  P07 P07_c01.jpg scan_box=675,779,774,846 size=700x474
2026-12-03 15:52:35 UTC  CROP  P08 P08_c01.jpg scan_box=1251,1020,1438,1103 size=700x311
2026-12-03 15:52:36 UTC  CROP  P09 P09_c01.jpg scan_box=999,1082,1667,1231 size=700x156
2026-12-03 15:52:36 UTC  CROP  P10 P10_c01.jpg scan_box=579,1375,837,1472 size=700x263
2026-12-03 15:52:36 UTC  CROP  P11 P11_c01.jpg scan_box=1217,1372,1639,1572 size=700x332
2026-12-03 15:52:36 UTC  CROP  P11 P11_c02.jpg scan_box=552,1459,1103,1641 size=700x231
2026-12-03 15:52:37 UTC  CROP  P13 P13_c01.jpg scan_box=574,1891,823,2042 size=700x424
2026-12-03 15:52:37 UTC  CROP  P15 P15_c01.jpg scan_box=1077,1898,1305,1987 size=700x273
2026-12-03 15:54:10 UTC  CROP  P09 P09_c02.jpg scan_box=1570,1091,1667,1175 size=700x606
2026-12-03 15:55:03 UTC  READINGS  places=10 letters=10 seen_sha256=54c2c1619ec25e96797849c7fddf2f96bc64b956e76f2984e178efff4b10e5ad
2026-12-03 15:58:07 UTC  APPLY  places=10 changed=8 page_sha256=f8052e931bc09e1bf398fdee4a94ced85923453e66eea69c17fff09bc20e54f9 answers_sha256=5a875c0d97b2471775da60d8db76c9abda2460720aeaeaf21b9f2efbb8fc4ae1 unknown_commands=0
2026-12-03 15:58:08 UTC  DONE  all conditions hold
```
