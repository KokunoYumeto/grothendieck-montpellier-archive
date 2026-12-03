# How the run worked: Q157x2_51_157-2_255

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_51_157-2_255

Page: cote 157-2, scan 255. Written by tools/done.py from out/progress.log, 2026-12-03 16:04:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 2 |
| SENSE | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |
| low | 6 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:31:03 UTC  PLACES  places=11 pictures=7 his=0 placed_by_map=26
2026-12-03 15:32:01 UTC  CROP  P01 P01_c01.jpg scan_box=567,288,812,406 size=700x337
2026-12-03 15:32:01 UTC  CROP  P01 P01_c02.jpg scan_box=1171,291,1513,397 size=700x217
2026-12-03 15:32:02 UTC  CROP  P03 P03_c01.jpg scan_box=456,581,694,661 size=700x235
2026-12-03 15:32:02 UTC  CROP  P05 P05_c01.jpg scan_box=1004,659,1138,707 size=700x251
2026-12-03 15:32:02 UTC  CROP  P07 P07_c01.jpg scan_box=399,770,561,847 size=700x333
2026-12-03 15:32:02 UTC  CROP  P13 P13_c01.jpg scan_box=738,1435,1192,1559 size=700x191
2026-12-03 15:32:03 UTC  CROP  P13 P13_c02.jpg scan_box=1367,1386,1656,1509 size=700x298
2026-12-03 15:32:03 UTC  CROP  P14 P14_c01.jpg scan_box=452,1570,990,1694 size=700x161
2026-12-03 15:32:03 UTC  CROP  P15 P15_c01.jpg scan_box=601,1719,834,1808 size=700x267
2026-12-03 15:32:03 UTC  CROP  P16 P16_c01.jpg scan_box=275,1847,383,1939 size=700x596
2026-12-03 15:32:03 UTC  CROP  P19 P19_c01.jpg scan_box=748,1886,956,1971 size=700x286
2026-12-03 15:32:04 UTC  CROP  P23 P23_c01.jpg scan_box=677,2075,872,2152 size=700x276
2026-12-03 15:32:04 UTC  CROP  P27 P27_c01.jpg scan_box=27,1290,246,1515 size=681x700
2026-12-03 15:32:04 UTC  CROP  P27 P27_c02.jpg scan_box=144,1314,373,1561 size=649x700
2026-12-03 15:33:15 UTC  READINGS  places=11 letters=11 seen_sha256=1a38825837f1e522113b55a55055f6abb43a902b851fc69e7204d9c4d4d01ddc
2026-12-03 15:34:45 UTC  CROP  P27 P27_c03.jpg scan_box=370,1299,426,1363 size=612x700 on=page.jpg
2026-12-03 15:34:45 UTC  CROP  X01 X01_c01.jpg scan_box=48,2043,105,2087 size=700x540 on=M02
2026-12-03 15:34:45 UTC  CROP  X02 X02_c01.jpg scan_box=285,2272,357,2316 size=700x428 on=G05
2026-12-03 15:36:01 UTC  APPLY  places=11 changed=8 page_sha256=a9ada86f7b443aa3f7e5be86c42b514b5b2522ac0db2c8f9b6270582674e1581 answers_sha256=8e895e01b4d18fbf944b4fd1218aa67f6dc068706255347d302848ce1500905e unknown_commands=0
2026-12-03 15:36:01 UTC  DONE  all conditions hold
2026-12-03 15:51:48 UTC  APPLY  places=11 changed=8 page_sha256=c0248fa2da468aac14948c93edfde21a5ded526a53bf6447126fdfc63c517b8a answers_sha256=601c7b2783573598735942e397c7303a290720b7cdc9d74b2b8304dbd7e2cb87 unknown_commands=0
2026-12-03 15:51:48 UTC  DONE  all conditions hold
2026-12-03 16:04:17 UTC  DONE  all conditions hold
```
