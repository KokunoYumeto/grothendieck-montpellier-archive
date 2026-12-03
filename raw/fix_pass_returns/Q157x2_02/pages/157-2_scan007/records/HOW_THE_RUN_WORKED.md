# How the run worked: Q157x2_02_157-2_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_02_157-2_007

Page: cote 157-2, scan 7. Written by tools/done.py from out/progress.log, 2026-12-03 17:02:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:58:01 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=13
2026-12-03 16:58:30 UTC  CROP  P01 P01_c01.jpg scan_box=1021,205,1126,283 size=700x520
2026-12-03 16:58:30 UTC  CROP  P02 P02_c01.jpg scan_box=741,685,865,909 size=388x700
2026-12-03 16:58:30 UTC  CROP  P02 P02_c02.jpg scan_box=875,651,1574,791 size=700x140
2026-12-03 16:58:31 UTC  CROP  P03 P03_c01.jpg scan_box=705,957,820,1051 size=700x572
2026-12-03 16:58:31 UTC  CROP  P04 P04_c01.jpg scan_box=352,1399,445,1499 size=651x700
2026-12-03 16:58:31 UTC  CROP  P06 P06_c01.jpg scan_box=1394,1628,1560,1724 size=700x405
2026-12-03 16:58:31 UTC  CROP  P07 P07_c01.jpg scan_box=1064,1722,1266,1802 size=700x277
2026-12-03 16:58:32 UTC  CROP  P10 P10_c01.jpg scan_box=637,2006,991,2128 size=700x241
2026-12-03 16:58:32 UTC  CROP  P11 P11_c01.jpg scan_box=488,2127,633,2230 size=700x497
2026-12-03 16:58:32 UTC  CROP  P12 P12_c01.jpg scan_box=231,2227,386,2333 size=700x479
2026-12-03 17:00:05 UTC  READINGS  places=9 letters=9 seen_sha256=85d27aced66f237653c125366044f6e15e79d1b81b7fdbfd11f74913cbd1d07e
2026-12-03 17:00:27 UTC  CROP  P02 P02_c03.jpg scan_box=1278,791,1390,866 size=700x469
2026-12-03 17:00:28 UTC  CROP  P12 P12_c02.jpg scan_box=1585,2131,1664,2224 size=595x700
2026-12-03 17:02:04 UTC  APPLY  places=9 changed=6 page_sha256=086fa5f570f549f44f8566529d2b04c4e77850581eb39554d6fe28f56107aefb answers_sha256=068b26c7dca0ee417758e73cdcfbf3527fd822292c09f2fbc72027941e0395f4 unknown_commands=0
2026-12-03 17:02:04 UTC  DONE  all conditions hold
2026-12-03 17:02:54 UTC  APPLY  places=9 changed=6 page_sha256=4cae834a88743ffab181c4384919b45fbcf9b0b8b7e3faf68d5276241758ccd4 answers_sha256=36234c0dd9789fac575a17b1a478588444180fe067a1cee9e53f7e779b9c5af3 unknown_commands=0
2026-12-03 17:02:54 UTC  DONE  all conditions hold
```
