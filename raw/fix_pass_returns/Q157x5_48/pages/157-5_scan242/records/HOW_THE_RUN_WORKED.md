# How the run worked: Q157x5_48_157-5_242

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_48_157-5_242

Page: cote 157-5, scan 242. Written by tools/done.py from out/progress.log, 2026-12-03 16:06:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:41:16 UTC  PLACES  places=6 pictures=4 his=0 placed_by_map=24
2026-12-03 15:42:09 UTC  CROP  P01 P01_c01.jpg scan_box=270,38,376,162 size=598x700
2026-12-03 15:42:10 UTC  CROP  P02 P02_c01.jpg scan_box=321,244,417,341 size=693x700
2026-12-03 15:42:10 UTC  CROP  P08 P08_c01.jpg scan_box=402,915,564,1027 size=700x484
2026-12-03 15:42:10 UTC  CROP  P11 P11_c01.jpg scan_box=230,1501,347,1620 size=688x700
2026-12-03 15:42:11 UTC  CROP  P20 P20_c01.jpg scan_box=1220,1714,1393,1832 size=700x477
2026-12-03 15:42:11 UTC  CROP  P21 P21_c01.jpg scan_box=543,1841,689,1957 size=700x556
2026-12-03 15:43:22 UTC  READINGS  places=6 letters=6 seen_sha256=3926ea46945f0d50ac80c839c6fcf85eb3d8ea3b4a26c91a4e407916577732e5
2026-12-03 15:44:36 UTC  CROP  P08 P08_c02.jpg scan_box=1023,777,1150,877 size=700x551
2026-12-03 15:44:36 UTC  CROP  P11 P11_c02.jpg scan_box=711,1570,835,1672 size=700x576 on=G04
2026-12-03 15:45:08 UTC  APPLY  places=6 changed=5 page_sha256=e00115f78b5ba456332f62a7309302a127153f0c5ff6a17c5509c2d5037dc5c1 answers_sha256=a58a52baa51654d38121031962f89f1a9641471baf33b68b9d08221b953b433b unknown_commands=0
2026-12-03 15:45:08 UTC  DONE  all conditions hold
2026-12-03 16:06:58 UTC  DONE  all conditions hold
```
