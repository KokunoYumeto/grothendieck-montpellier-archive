# How the run worked: Q134x2_08_134-2_080

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_08_134-2_080

Page: cote 134-2, scan 80. Written by tools/done.py from out/progress.log, 2026-12-03 08:28:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 4 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:06:57 UTC  PLACES  places=4 pictures=8 his=0 placed_by_map=22
2026-12-03 08:07:38 UTC  CROP  P13 P13_c01.jpg scan_box=868,1185,958,1256 size=700x552
2026-12-03 08:07:38 UTC  CROP  P14 P14_c01.jpg scan_box=318,1287,402,1359 size=700x600
2026-12-03 08:07:38 UTC  CROP  P20 P20_c01.jpg scan_box=225,1978,334,2050 size=700x462
2026-12-03 08:07:38 UTC  CROP  P23 P23_c01.jpg scan_box=664,2170,743,2236 size=700x585
2026-12-03 08:08:08 UTC  READINGS  places=4 letters=4 seen_sha256=1a766a8e4f8c8225c0f0bfcfd9def627e6d9b93fec0a08b14989b018330c6594
2026-12-03 08:08:58 UTC  CROP  X01 X01_c01.jpg scan_box=332,201,428,257 size=700x408 on=G01
2026-12-03 08:08:58 UTC  CROP  X02 X02_c01.jpg scan_box=1271,699,1357,752 size=700x431 on=G03
2026-12-03 08:10:09 UTC  APPLY  places=4 changed=3 page_sha256=bd5a5432a4e77d9cd021692bdd42e4bf03ab93e9e65e8d37259cbdc766b446fd answers_sha256=33a36492f73f6fe14cbda84f6783fe4ba3e05470c1987ab7767f12cfce7cfb14 unknown_commands=0
2026-12-03 08:10:10 UTC  DONE  all conditions hold
2026-12-03 08:28:30 UTC  DONE  all conditions hold
```
