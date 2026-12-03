# How the run worked: Q157x2_08_157-2_040

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_08_157-2_040

Page: cote 157-2, scan 40. Written by tools/done.py from out/progress.log, 2026-12-03 15:55:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:51:20 UTC  PLACES  places=7 pictures=6 his=0 placed_by_map=19
2026-12-03 15:52:07 UTC  CROP  P01 P01_c01.jpg scan_box=1303,84,1510,184 size=700x338
2026-12-03 15:52:07 UTC  CROP  P01 P01_c02.jpg scan_box=678,126,904,207 size=700x251
2026-12-03 15:52:08 UTC  CROP  P03 P03_c01.jpg scan_box=899,319,1262,413 size=700x181 on=G02
2026-12-03 15:52:08 UTC  CROP  P03 P03_c02.jpg scan_box=1040,509,1289,657 size=700x416 on=G02
2026-12-03 15:52:08 UTC  CROP  P08 P08_c01.jpg scan_box=554,744,857,825 size=700x187
2026-12-03 15:52:08 UTC  CROP  P10 P10_c01.jpg scan_box=265,1270,508,1342 size=700x207
2026-12-03 15:52:09 UTC  CROP  P15 P15_c01.jpg scan_box=764,1599,1545,1708 size=700x98
2026-12-03 15:52:10 UTC  CROP  P16 P16_c01.jpg scan_box=1219,1636,1579,1729 size=700x181
2026-12-03 15:52:10 UTC  CROP  P20 P20_c01.jpg scan_box=1120,1451,1649,1614 size=700x216 on=G04
2026-12-03 15:53:23 UTC  READINGS  places=7 letters=7 seen_sha256=2bc4f7697450d0ddea28ccdece0b70bf05159841ad9a4c0d2f9e0539bd40ffe6
2026-12-03 15:55:18 UTC  APPLY  places=7 changed=6 page_sha256=3153ab755c535fe54df993eac19ce9e1bf3e2839ebea938503a8e9e8312ad797 answers_sha256=71c0e99d5f97f69e221176f6d3e395e0f04314816753ee96064085c99ae14acf unknown_commands=0
2026-12-03 15:55:18 UTC  DONE  all conditions hold
```
