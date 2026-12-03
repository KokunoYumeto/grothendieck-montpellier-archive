# How the run worked: Q157x3_62_157-3_307

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_62_157-3_307

Page: cote 157-3, scan 307. Written by tools/done.py from out/progress.log, 2026-12-03 15:58:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:53:57 UTC  PLACES  places=5 pictures=4 his=0 placed_by_map=13
2026-12-03 15:55:25 UTC  CROP  P01 P01_c01.jpg scan_box=1026,73,1153,162 size=700x491
2026-12-03 15:55:25 UTC  CROP  P04 P04_c01.jpg scan_box=1391,645,1560,744 size=700x410
2026-12-03 15:55:25 UTC  CROP  P05 P05_c01.jpg scan_box=620,1004,777,1118 size=700x508
2026-12-03 15:55:26 UTC  CROP  P05 P05_c02.jpg scan_box=1118,954,1207,1030 size=700x598
2026-12-03 15:55:26 UTC  CROP  P09 P09_c01.jpg scan_box=896,1661,1021,1746 size=700x476
2026-12-03 15:55:26 UTC  CROP  P13 P13_c01.jpg scan_box=595,1996,710,2067 size=700x432
2026-12-03 15:56:33 UTC  READINGS  places=5 letters=5 seen_sha256=20d6493ac8067920d4a5794a2836ce2a07350700cc87f80a9ff3ec67fb229995
2026-12-03 15:57:43 UTC  CROP  P06 P06_c01.jpg scan_box=1237,1064,1663,1167 size=700x169
2026-12-03 15:57:43 UTC  CROP  P08 P08_c01.jpg scan_box=888,1554,1094,1661 size=700x364
2026-12-03 15:58:56 UTC  APPLY  places=5 changed=3 page_sha256=07dcf7981b1a1534e3ece06b365ec5852da16bea028ecda35406b35583e66e31 answers_sha256=bb78b0b6bb9bf1a97868f442060c68c77f859c220a9946b5f897b907e7fab361 unknown_commands=0
2026-12-03 15:58:57 UTC  DONE  all conditions hold
```
