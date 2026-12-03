# How the run worked: Q157x2_51_157-2_256

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_51_157-2_256

Page: cote 157-2, scan 256. Written by tools/done.py from out/progress.log, 2026-12-03 16:04:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| mine | 14 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 8 |
| SKELETON | 5 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:36:03 UTC  PLACES  places=18 pictures=4 his=0 placed_by_map=27
2026-12-03 15:37:05 UTC  CROP  P02 P02_c01.jpg scan_box=352,378,488,449 size=700x365
2026-12-03 15:37:05 UTC  CROP  P03 P03_c01.jpg scan_box=603,365,932,433 size=700x145
2026-12-03 15:37:06 UTC  CROP  P04 P04_c01.jpg scan_box=984,354,1206,427 size=700x230
2026-12-03 15:37:06 UTC  CROP  P05 P05_c01.jpg scan_box=794,496,1114,574 size=700x171
2026-12-03 15:37:06 UTC  CROP  P06 P06_c01.jpg scan_box=377,610,566,684 size=700x274
2026-12-03 15:37:07 UTC  CROP  P08 P08_c01.jpg scan_box=862,584,985,646 size=700x353
2026-12-03 15:37:07 UTC  CROP  P09 P09_c01.jpg scan_box=1127,570,1218,652 size=700x631
2026-12-03 15:37:07 UTC  CROP  P10 P10_c01.jpg scan_box=1261,624,1432,703 size=700x323
2026-12-03 15:37:08 UTC  CROP  P13 P13_c01.jpg scan_box=1452,673,1578,754 size=700x450
2026-12-03 15:37:08 UTC  CROP  P14 P14_c01.jpg scan_box=978,837,1264,932 size=700x233
2026-12-03 15:37:09 UTC  CROP  P15 P15_c01.jpg scan_box=720,1009,994,1111 size=700x261
2026-12-03 15:37:09 UTC  CROP  P16 P16_c01.jpg scan_box=459,1199,581,1296 size=700x557
2026-12-03 15:37:10 UTC  CROP  P16 P16_c02.jpg scan_box=849,1133,1279,1228 size=700x155
2026-12-03 15:37:10 UTC  CROP  P17 P17_c01.jpg scan_box=1303,1203,1622,1300 size=700x213
2026-12-03 15:37:11 UTC  CROP  P19 P19_c01.jpg scan_box=794,1387,1059,1476 size=700x235
2026-12-03 15:37:12 UTC  CROP  P21 P21_c01.jpg scan_box=662,1521,974,1636 size=700x258
2026-12-03 15:37:12 UTC  CROP  P23 P23_c01.jpg scan_box=1294,1739,1556,1827 size=700x235
2026-12-03 15:37:13 UTC  CROP  P25 P25_c01.jpg scan_box=679,1893,773,1953 size=700x447
2026-12-03 15:37:13 UTC  CROP  P27 P27_c01.jpg scan_box=405,2048,1028,2134 size=700x97
2026-12-03 15:38:35 UTC  READINGS  places=18 letters=18 seen_sha256=0282cde1c26562e42744fd5929f06e3c5d7d27933100369a23a6d31004dae71c
2026-12-03 15:39:56 UTC  CROP  P03 P03_c02.jpg scan_box=730,371,796,420 size=700x520
2026-12-03 15:39:57 UTC  CROP  P17 P17_c02.jpg scan_box=1034,1215,1409,1319 size=700x194
2026-12-03 15:39:57 UTC  CROP  P23 P23_c02.jpg scan_box=1427,1742,1539,1826 size=700x525
2026-12-03 15:41:46 UTC  APPLY  places=18 changed=17 page_sha256=872a72941387000ecddeacd6bf35336bd7760188d5eca14c6bfe8d2eb2bf672e answers_sha256=1bcb93ea5890f665ec880269136bdc2daab42463976a28f497ecfbbfcc37fa47 unknown_commands=0
2026-12-03 15:41:46 UTC  DONE  all conditions hold
2026-12-03 15:51:48 UTC  APPLY  places=18 changed=17 page_sha256=872a72941387000ecddeacd6bf35336bd7760188d5eca14c6bfe8d2eb2bf672e answers_sha256=55671ed55164dab96219fffa8655cb79bbbe18903c5b1ed943dcd91e8bd7ce3b unknown_commands=0
2026-12-03 15:51:48 UTC  DONE  all conditions hold
2026-12-03 16:04:17 UTC  DONE  all conditions hold
```
