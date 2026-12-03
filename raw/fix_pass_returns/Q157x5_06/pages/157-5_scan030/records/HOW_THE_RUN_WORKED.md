# How the run worked: Q157x5_06_157-5_030

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_06_157-5_030

Page: cote 157-5, scan 30. Written by tools/done.py from out/progress.log, 2026-12-03 17:07:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| changed, without a close-up | 1 |

Changed without a close-up: P01 (none (G01 x1.00)).

## The log

```
2026-12-03 17:03:45 UTC  PLACES  places=5 pictures=5 his=0 placed_by_map=8
2026-12-03 17:04:17 UTC  CROP  P02 P02_c01.jpg scan_box=318,191,550,260 size=700x208
2026-12-03 17:04:17 UTC  CROP  P04 P04_c01.jpg scan_box=748,446,910,536 size=700x389
2026-12-03 17:04:18 UTC  CROP  P05 P05_c01.jpg scan_box=1427,964,1650,1029 size=700x204
2026-12-03 17:04:18 UTC  CROP  P06 P06_c01.jpg scan_box=461,1441,595,1518 size=700x402
2026-12-03 17:04:18 UTC  CROP  P06 P06_c02.jpg scan_box=722,1573,853,1649 size=700x406
2026-12-03 17:04:18 UTC  CROP  P06 P06_c03.jpg scan_box=1010,1719,1149,1781 size=700x312
2026-12-03 17:04:19 UTC  CROP  P06 P06_c04.jpg scan_box=897,1792,1397,1914 size=700x171
2026-12-03 17:05:19 UTC  READINGS  places=5 letters=5 seen_sha256=9fafc8a90f0e9681e7ff4194f139f3c6bacaabe739e0c8a0f43d24283a127de6
2026-12-03 17:07:04 UTC  APPLY  places=5 changed=5 page_sha256=28e3e04259c64c7891fa51e087149ba194aaa159f94b3ecf51837d75973eb02d answers_sha256=37920d5c60c65d79b3cedcfc6f9a4401d073944fcade5dd3205d955007263e20 unknown_commands=0
2026-12-03 17:07:04 UTC  DONE  all conditions hold
```
