# How the run worked: Q157x3_10_157-3_047

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_10_157-3_047

Page: cote 157-3, scan 47. Written by tools/done.py from out/progress.log, 2026-12-03 16:48:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |

| confidence | places |
|---|---|
| high | 1 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:43:56 UTC  PLACES  places=5 pictures=4 his=0 placed_by_map=20
2026-12-03 16:44:42 UTC  CROP  P01 P01_c01.jpg scan_box=702,265,968,373 size=700x284
2026-12-03 16:44:42 UTC  CROP  P01 P01_c02.jpg scan_box=727,381,814,475 size=648x700
2026-12-03 16:44:42 UTC  CROP  P13 P13_c01.jpg scan_box=302,2010,406,2075 size=700x438
2026-12-03 16:44:42 UTC  CROP  P16 P16_c01.jpg scan_box=657,2066,864,2137 size=700x240
2026-12-03 16:44:43 UTC  CROP  P19 P19_c01.jpg scan_box=401,2165,505,2282 size=622x700
2026-12-03 16:44:43 UTC  CROP  P19 P19_c02.jpg scan_box=550,2165,745,2273 size=700x388
2026-12-03 16:44:43 UTC  CROP  P20 P20_c01.jpg scan_box=752,2234,917,2332 size=700x416
2026-12-03 16:46:17 UTC  READINGS  places=5 letters=5 seen_sha256=738dc0e89541332fdf94f5f40a66c0051978506ddb5e0c4cf967c5a38012f4fe
2026-12-03 16:47:18 UTC  CROP  P01 P01_c03.jpg scan_box=592,538,646,603 size=582x700
2026-12-03 16:47:18 UTC  CROP  X01 X01_c01.jpg scan_box=1273,1722,1355,1776 size=700x461 on=G04
2026-12-03 16:48:52 UTC  APPLY  places=5 changed=5 page_sha256=af2e71e3ed15e889d963b0612f8dfa96866480c7dc1cf387e45e017ab9f506bd answers_sha256=67a07f5a6c2feec18c7f1f59d0d6e403c6ad61c7bc0ef2bcaef79a9acb9158ba unknown_commands=0
2026-12-03 16:48:52 UTC  DONE  all conditions hold
```
