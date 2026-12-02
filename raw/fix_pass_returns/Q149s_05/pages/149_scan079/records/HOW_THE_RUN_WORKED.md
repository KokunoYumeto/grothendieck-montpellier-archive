# How the run worked: Q149s_05_149_079

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q149s_05_149_079

Page: cote 149, scan 79. Written by tools/done.py from out/progress.log, 2026-12-02 16:35:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 2 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 16:26:53 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=13
2026-12-02 16:28:14 UTC  CROP  P01 P01_c01.jpg scan_box=495,154,585,226 size=700x560
2026-12-02 16:28:14 UTC  CROP  P02 P02_c01.jpg scan_box=590,136,783,317 size=700x656
2026-12-02 16:28:15 UTC  CROP  P02 P02_c02.jpg scan_box=905,138,1128,248 size=700x345
2026-12-02 16:28:15 UTC  CROP  P05 P05_c01.jpg scan_box=293,939,427,1021 size=700x428
2026-12-02 16:28:16 UTC  CROP  P10 P10_c01.jpg scan_box=1184,1261,1636,1428 size=700x259
2026-12-02 16:28:16 UTC  CROP  P15 P15_c01.jpg scan_box=23,415,312,922 size=399x700 on=page.jpg
2026-12-02 16:28:16 UTC  CROP  P15 P15_c02.jpg scan_box=23,882,312,1390 size=398x700 on=page.jpg
2026-12-02 16:28:17 UTC  CROP  P17 P17_c01.jpg scan_box=19,1792,316,2144 size=591x700 on=page.jpg
2026-12-02 16:28:17 UTC  CROP  X01 X01_c01.jpg scan_box=459,1218,1273,1344 size=700x108 on=G03
2026-12-02 16:28:18 UTC  CROP  X02 X02_c01.jpg scan_box=19,1266,409,1553 size=700x515 on=M02
2026-12-02 16:29:51 UTC  READINGS  places=7 letters=8 seen_sha256=9f11057717610f2fb690c0510dc545f6718e50fb8c4a2b31069995016c9e2553
2026-12-02 16:31:35 UTC  CROP  P16 P16_c01.jpg scan_box=142,1385,248,1466 size=700x535 on=M02
2026-12-02 16:31:35 UTC  CROP  P08 P08_c01.jpg scan_box=465,1243,719,1334 size=700x251 on=G03
2026-12-02 16:34:42 UTC  APPLY  places=7 changed=5 page_sha256=923d74585f13610b493d352bcd1b1fdc9cc5522061313fdf7c43765b7369093b answers_sha256=33a2e58bbee47b305897809188429527cdd9fbe19d0055b8ae8bfd01b9305037 unknown_commands=0
2026-12-02 16:34:42 UTC  DONE  all conditions hold
2026-12-02 16:35:53 UTC  DONE  all conditions hold
```
