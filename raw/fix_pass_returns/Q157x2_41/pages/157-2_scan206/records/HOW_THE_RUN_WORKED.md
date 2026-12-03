# How the run worked: Q157x2_41_157-2_206

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_41_157-2_206

Page: cote 157-2, scan 206. Written by tools/done.py from out/progress.log, 2026-12-03 18:26:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 1 |

| decided by | places |
|---|---|
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| changed, without a close-up | 1 |

Changed without a close-up: X02 (none (G04 x1.00)).

## The log

```
2026-12-03 18:22:30 UTC  PLACES  places=7 pictures=7 his=0 placed_by_map=13
2026-12-03 18:23:23 UTC  CROP  P03 P03_c01.jpg scan_box=261,654,490,736 size=700x251
2026-12-03 18:23:23 UTC  CROP  P04 P04_c01.jpg scan_box=892,700,1253,802 size=700x198
2026-12-03 18:23:23 UTC  CROP  P05 P05_c01.jpg scan_box=351,1183,534,1305 size=700x467
2026-12-03 18:23:23 UTC  CROP  P06 P06_c01.jpg scan_box=893,1483,1183,1633 size=700x362
2026-12-03 18:23:23 UTC  CROP  P08 P08_c01.jpg scan_box=285,1999,560,2125 size=700x321
2026-12-03 18:23:23 UTC  CROP  P13 P13_c01.jpg scan_box=1235,2207,1355,2290 size=700x484
2026-12-03 18:23:56 UTC  CROP  P14 P14_c01.jpg scan_box=15,1179,434,1733 size=529x700 on=page.jpg
2026-12-03 18:23:57 UTC  CROP  P14 P14_c02.jpg scan_box=199,928,629,1362 size=694x700 on=page.jpg
2026-12-03 18:25:17 UTC  READINGS  places=7 letters=7 seen_sha256=db1dced9a3134df87d8f82c6f7aa854a4f860296e1846b97014e70fb5a794474
2026-12-03 18:26:01 UTC  CROP  P05 P05_c02.jpg scan_box=1307,1129,1408,1213 size=700x582
2026-12-03 18:26:01 UTC  CROP  P06 P06_c02.jpg scan_box=325,1572,426,1646 size=700x513
2026-12-03 18:26:01 UTC  CROP  X01 X01_c01.jpg scan_box=257,2278,355,2335 size=700x407 on=G06
2026-12-03 18:26:59 UTC  APPLY  places=7 changed=9 page_sha256=afb98868709b6fbe7a9fe5ca686ee84ebd7ee384102b9d013d9da05bbb83c026 answers_sha256=985f7c241f6ddb6e5f8369aa368ded944308edd331930effdcb158d0da9fc44d unknown_commands=0
2026-12-03 18:26:59 UTC  DONE  all conditions hold
```
