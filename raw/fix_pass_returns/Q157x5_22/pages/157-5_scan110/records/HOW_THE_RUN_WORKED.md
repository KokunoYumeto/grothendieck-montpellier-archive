# How the run worked: Q157x5_22_157-5_110

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_22_157-5_110

Page: cote 157-5, scan 110. Written by tools/done.py from out/progress.log, 2026-12-03 16:29:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:01:24 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=17
2026-12-03 16:03:00 UTC  CROP  P03 P03_c01.jpg scan_box=1300,196,1602,307 size=700x257
2026-12-03 16:03:00 UTC  CROP  P05 P05_c01.jpg scan_box=1107,302,1272,409 size=700x454
2026-12-03 16:03:00 UTC  CROP  P06 P06_c01.jpg scan_box=275,582,375,664 size=700x574
2026-12-03 16:03:00 UTC  CROP  P08 P08_c01.jpg scan_box=691,1026,919,1140 size=700x350
2026-12-03 16:03:00 UTC  CROP  P12 P12_c01.jpg scan_box=416,1380,624,1508 size=700x431
2026-12-03 16:03:01 UTC  CROP  P13 P13_c01.jpg scan_box=1364,1478,1600,1583 size=700x311
2026-12-03 16:03:01 UTC  CROP  P14 P14_c01.jpg scan_box=227,1630,953,1807 size=700x171
2026-12-03 16:03:01 UTC  CROP  P15 P15_c01.jpg scan_box=1390,1784,1594,1887 size=700x353
2026-12-03 16:03:01 UTC  CROP  P16 P16_c01.jpg scan_box=1130,1882,1276,1995 size=700x542
2026-12-03 16:03:01 UTC  CROP  P17 P17_c01.jpg scan_box=648,2060,748,2138 size=700x546
2026-12-03 16:03:01 UTC  CROP  P18 P18_c01.jpg scan_box=24,1589,413,2077 size=558x700 on=G04
2026-12-03 16:03:02 UTC  CROP  P18 P18_c02.jpg scan_box=291,1370,678,1725 size=700x642 on=G04
2026-12-03 16:03:02 UTC  CROP  X01 X01_c01.jpg scan_box=982,1859,1089,1930 size=700x464 on=G04
2026-12-03 16:04:59 UTC  READINGS  places=11 letters=11 seen_sha256=3e1ba8c5f5f917c90e794af2b87ae9d355791de34c133d934def5a203116416a
2026-12-03 16:08:58 UTC  APPLY  places=11 changed=7 page_sha256=a3088ca757978c87891688b0039514c5db8bb57024cbecb00a06da419a761ba0 answers_sha256=382e17a5255426c5d3279d20e8dda3a0b86ae2507e4bca6f220fcf97de3e1144 unknown_commands=0
2026-12-03 16:08:58 UTC  DONE  all conditions hold
2026-12-03 16:29:51 UTC  DONE  all conditions hold
```
