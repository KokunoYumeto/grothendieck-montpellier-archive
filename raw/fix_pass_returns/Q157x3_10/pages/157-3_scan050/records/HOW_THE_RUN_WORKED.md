# How the run worked: Q157x3_10_157-3_050

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_10_157-3_050

Page: cote 157-3, scan 50. Written by tools/done.py from out/progress.log, 2026-12-03 17:18:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:00:26 UTC  PLACES  places=6 pictures=2 his=0 placed_by_map=6
2026-12-03 17:01:08 UTC  CROP  P01 P01_c01.jpg scan_box=1029,215,1410,295 size=700x147
2026-12-03 17:01:09 UTC  CROP  P03 P03_c01.jpg scan_box=1252,358,1549,444 size=700x203
2026-12-03 17:01:09 UTC  CROP  P04 P04_c01.jpg scan_box=1029,621,1265,717 size=700x285
2026-12-03 17:01:09 UTC  CROP  P05 P05_c01.jpg scan_box=1031,734,1128,797 size=700x455
2026-12-03 17:01:09 UTC  CROP  P06 P06_c01.jpg scan_box=1407,754,1643,844 size=700x267
2026-12-03 17:01:10 UTC  CROP  P07 P07_c01.jpg scan_box=944,664,990,729 size=495x700 on=G02
2026-12-03 17:01:10 UTC  CROP  P07 P07_c02.jpg scan_box=361,2269,608,2406 size=700x388 on=page.jpg
2026-12-03 17:02:22 UTC  READINGS  places=6 letters=6 seen_sha256=3a4978cca231a83dcad79eae6480abad6dec69da735e9018c032e819ddf42a92
2026-12-03 17:03:27 UTC  APPLY  places=6 changed=6 page_sha256=e1f4e10e60e3cdc635f00f6816758dc49bc49af8450db950ef0b841071c4ce27 answers_sha256=cafbe153666dfc1281cdd1a4c674b0cadf9252068f363eeb9b5a93f0524b8873 unknown_commands=0
2026-12-03 17:03:27 UTC  DONE  all conditions hold
2026-12-03 17:18:31 UTC  DONE  all conditions hold
```
