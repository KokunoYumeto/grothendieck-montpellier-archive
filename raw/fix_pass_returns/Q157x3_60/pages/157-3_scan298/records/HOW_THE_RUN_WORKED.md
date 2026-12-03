# How the run worked: Q157x3_60_157-3_298

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_60_157-3_298

Page: cote 157-3, scan 298. Written by tools/done.py from out/progress.log, 2026-12-03 17:08:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| low | 4 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:03:55 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=23
2026-12-03 17:04:46 UTC  CROP  P01 P01_c01.jpg scan_box=854,107,1037,186 size=700x302
2026-12-03 17:04:46 UTC  CROP  P04 P04_c01.jpg scan_box=1334,268,1492,362 size=700x416
2026-12-03 17:04:46 UTC  CROP  P05 P05_c01.jpg scan_box=347,400,462,475 size=700x457
2026-12-03 17:04:47 UTC  CROP  P06 P06_c01.jpg scan_box=439,512,484,572 size=525x700
2026-12-03 17:04:47 UTC  CROP  P08 P08_c01.jpg scan_box=379,703,668,776 size=700x177
2026-12-03 17:04:48 UTC  CROP  P11 P11_c01.jpg scan_box=727,873,1196,1043 size=700x254
2026-12-03 17:04:48 UTC  CROP  P13 P13_c01.jpg scan_box=857,1120,1159,1186 size=700x153
2026-12-03 17:04:48 UTC  CROP  P14 P14_c01.jpg scan_box=1512,1292,1653,1360 size=700x338
2026-12-03 17:04:49 UTC  CROP  P15 P15_c01.jpg scan_box=298,1589,1011,1722 size=700x131
2026-12-03 17:04:49 UTC  CROP  P16 P16_c01.jpg scan_box=1329,1531,1511,1609 size=700x300
2026-12-03 17:04:49 UTC  CROP  P22 P22_c01.jpg scan_box=756,1906,1067,1983 size=700x173 on=G04
2026-12-03 17:04:50 UTC  CROP  P23 P23_c01.jpg scan_box=789,2076,880,2141 size=700x500
2026-12-03 17:04:50 UTC  CROP  P24 P24_c01.jpg scan_box=893,2215,956,2277 size=700x689
2026-12-03 17:04:50 UTC  CROP  P25 P25_c01.jpg scan_box=1342,2207,1636,2280 size=700x174
2026-12-03 17:05:54 UTC  CROP  P16 P16_c02.jpg scan_box=1415,1479,1556,1605 size=700x626
2026-12-03 17:06:37 UTC  READINGS  places=14 letters=14 seen_sha256=cb86b4eb01c60246634d6c73bfcc7c3f39750e42ad7cf44ce988fdc5c4a20526
2026-12-03 17:07:14 UTC  CROP  P11 P11_c02.jpg scan_box=618,938,695,1006 size=700x618 on=G02
2026-12-03 17:08:44 UTC  APPLY  places=14 changed=10 page_sha256=a5ddc2fc63020560a60d57ee476b34a4d366fc92a6b08de5ded85e12327f6121 answers_sha256=5dd1ceb428a2a4ad4d89439785640769fbba933045baa0b72bf275fef4ee2d66 unknown_commands=0
2026-12-03 17:08:45 UTC  DONE  all conditions hold
```
