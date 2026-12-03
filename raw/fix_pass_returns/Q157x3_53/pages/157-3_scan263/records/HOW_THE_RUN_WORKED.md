# How the run worked: Q157x3_53_157-3_263

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_53_157-3_263

Page: cote 157-3, scan 263. Written by tools/done.py from out/progress.log, 2026-12-03 20:44:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SKELETON | 4 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:41:01 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=29
2026-12-03 20:41:10 UTC  CROP  P03 P03_c01.jpg scan_box=321,377,462,473 size=700x477
2026-12-03 20:41:10 UTC  CROP  P05 P05_c01.jpg scan_box=370,543,739,650 size=700x203
2026-12-03 20:41:10 UTC  CROP  P06 P06_c01.jpg scan_box=782,511,1044,617 size=700x283
2026-12-03 20:41:10 UTC  CROP  P07 P07_c01.jpg scan_box=1304,498,1447,592 size=700x460
2026-12-03 20:41:10 UTC  CROP  P10 P10_c01.jpg scan_box=1407,835,1559,946 size=700x511
2026-12-03 20:41:10 UTC  CROP  P15 P15_c01.jpg scan_box=995,1011,1617,1159 size=700x167
2026-12-03 20:41:10 UTC  CROP  P17 P17_c01.jpg scan_box=989,1123,1095,1263 size=530x700
2026-12-03 20:41:10 UTC  CROP  P19 P19_c01.jpg scan_box=880,1209,1191,1346 size=700x308
2026-12-03 20:41:10 UTC  CROP  P24 P24_c01.jpg scan_box=627,1509,977,1644 size=700x270
2026-12-03 20:41:11 UTC  CROP  P24 P24_c02.jpg scan_box=626,1599,993,1728 size=700x246
2026-12-03 20:41:11 UTC  CROP  P25 P25_c01.jpg scan_box=968,1680,1305,1797 size=700x243
2026-12-03 20:41:11 UTC  CROP  P28 P28_c01.jpg scan_box=1056,2111,1624,2225 size=700x140
2026-12-03 20:41:11 UTC  CROP  X01 X01_c01.jpg scan_box=828,2058,1469,2167 size=700x119 on=G04
2026-12-03 20:41:11 UTC  CROP  X02 X02_c01.jpg scan_box=249,2199,619,2304 size=700x199 on=G04
2026-12-03 20:41:25 UTC  READINGS  places=11 letters=11 seen_sha256=e87a104b263f5db27ad1d54e2129fecb47ec50ca9f980b58db57bfe4d378b5fa
2026-12-03 20:41:56 UTC  APPLY  places=11 changed=8 page_sha256=2ece153fd5b7adeef90b730132b7cbb85ce2c7aeb7ad58fd598773d6ba7d7873 answers_sha256=8546f2f8453c52b3917e64d7453e1e7a5a3e11b70c015e03525e632b856408ea unknown_commands=0
2026-12-03 20:41:56 UTC  DONE  all conditions hold
2026-12-03 20:44:16 UTC  DONE  all conditions hold
```
