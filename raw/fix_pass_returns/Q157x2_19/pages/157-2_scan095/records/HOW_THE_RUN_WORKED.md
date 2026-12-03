# How the run worked: Q157x2_19_157-2_095

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_19_157-2_095

Page: cote 157-2, scan 95. Written by tools/done.py from out/progress.log, 2026-12-03 16:27:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 1 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:02:00 UTC  PLACES  places=5 pictures=5 his=0 placed_by_map=16
2026-12-03 16:03:02 UTC  CROP  P02 P02_c01.jpg scan_box=715,212,782,285 size=642x700
2026-12-03 16:03:02 UTC  CROP  P03 P03_c01.jpg scan_box=1200,250,1293,342 size=700x692
2026-12-03 16:03:02 UTC  CROP  P04 P04_c01.jpg scan_box=278,377,659,527 size=700x276
2026-12-03 16:03:02 UTC  CROP  P04 P04_c02.jpg scan_box=730,416,1031,527 size=700x258
2026-12-03 16:03:02 UTC  CROP  P04 P04_c03.jpg scan_box=1048,357,1381,463 size=700x223
2026-12-03 16:03:03 UTC  CROP  P12 P12_c01.jpg scan_box=1232,1308,1493,1425 size=700x314
2026-12-03 16:03:03 UTC  CROP  P13 P13_c01.jpg scan_box=1386,1431,1485,1512 size=700x573
2026-12-03 16:03:03 UTC  CROP  X01 X01_c01.jpg scan_box=620,222,690,270 size=700x480 on=G01
2026-12-03 16:03:03 UTC  CROP  X02 X02_c01.jpg scan_box=937,1757,1022,1812 size=700x453 on=G04
2026-12-03 16:04:26 UTC  READINGS  places=5 letters=5 seen_sha256=594227091d552f186473cabaf6cd6df26a91af2faf828870b6cd93cd2c2968c5
2026-12-03 16:07:37 UTC  APPLY  places=5 changed=5 page_sha256=29d3f8d124fff619992be1f6cf0239e3bd9c0e980d8c6ec878874c062946698c answers_sha256=9be658956d8cce0df0bf7f4bfb84c1b51ebb85f049ffbfa12246598c7553d5a2 unknown_commands=0
2026-12-03 16:07:37 UTC  DONE  all conditions hold
2026-12-03 16:27:24 UTC  APPLY  places=5 changed=5 page_sha256=29d3f8d124fff619992be1f6cf0239e3bd9c0e980d8c6ec878874c062946698c answers_sha256=9be658956d8cce0df0bf7f4bfb84c1b51ebb85f049ffbfa12246598c7553d5a2 unknown_commands=0
2026-12-03 16:27:24 UTC  DONE  all conditions hold
```
