# How the run worked: Q157x1_10_157-1_047

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_10_157-1_047

Page: cote 157-1, scan 47. Written by tools/done.py from out/progress.log, 2026-12-03 15:59:05 UTC.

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
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 1 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:51:56 UTC  PLACES  places=7 pictures=6 his=0 placed_by_map=24
2026-12-03 15:52:53 UTC  CROP  P01 P01_c01.jpg scan_box=451,45,613,122 size=700x333
2026-12-03 15:52:53 UTC  CROP  P02 P02_c01.jpg scan_box=203,310,392,386 size=700x281
2026-12-03 15:52:53 UTC  CROP  P08 P08_c01.jpg scan_box=410,848,776,986 size=700x264
2026-12-03 15:52:54 UTC  CROP  P08 P08_c02.jpg scan_box=751,890,969,989 size=700x318
2026-12-03 15:52:54 UTC  CROP  P09 P09_c01.jpg scan_box=777,947,1455,1074 size=700x131
2026-12-03 15:52:54 UTC  CROP  P10 P10_c01.jpg scan_box=1276,841,1634,945 size=700x203
2026-12-03 15:52:54 UTC  CROP  P17 P17_c01.jpg scan_box=847,1567,1032,1657 size=700x341
2026-12-03 15:52:55 UTC  CROP  P20 P20_c01.jpg scan_box=991,1696,1195,1805 size=700x374
2026-12-03 15:52:55 UTC  CROP  P20 P20_c02.jpg scan_box=920,1910,1338,2035 size=700x209
2026-12-03 15:54:23 UTC  READINGS  places=7 letters=7 seen_sha256=fc38e80cf67a96ed1145e07152defc7bc1670c15ae86a73dc51d5d4d33ff2562
2026-12-03 15:56:03 UTC  CROP  P20 P20_c03.jpg scan_box=590,1794,954,1886 size=700x177
2026-12-03 15:59:04 UTC  APPLY  places=7 changed=6 page_sha256=eb5c0eb4a18ea6dd98b5a9102d6c39c0e8c289f7d269cacabd2a2d418004c7d1 answers_sha256=7d411564ba790a99bbb05a2806c0ffc11f84a3036b7dcc4839c7a11533de57ef unknown_commands=0
2026-12-03 15:59:05 UTC  DONE  all conditions hold
```
