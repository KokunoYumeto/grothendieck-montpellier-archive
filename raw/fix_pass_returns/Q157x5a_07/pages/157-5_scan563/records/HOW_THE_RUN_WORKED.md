# How the run worked: Q157x5a_07_157-5_563

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_07_157-5_563

Page: cote 157-5, scan 563. Written by tools/done.py from out/progress.log, 2026-12-03 17:42:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| PAGE | 3 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:13:07 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=13
2026-12-03 17:14:18 UTC  CROP  P01 P01_c01.jpg scan_box=482,222,601,299 size=700x453
2026-12-03 17:14:18 UTC  CROP  P03 P03_c01.jpg scan_box=590,696,750,826 size=700x569
2026-12-03 17:14:18 UTC  CROP  P03 P03_c02.jpg scan_box=1148,648,1396,748 size=700x282
2026-12-03 17:14:18 UTC  CROP  P05 P05_c01.jpg scan_box=337,1147,674,1252 size=700x218
2026-12-03 17:14:18 UTC  CROP  P09 P09_c01.jpg scan_box=1407,1726,1639,1813 size=700x262 on=G04
2026-12-03 17:14:18 UTC  CROP  P10 P10_c01.jpg scan_box=442,1863,573,1970 size=700x572
2026-12-03 17:14:19 UTC  CROP  P13 P13_c01.jpg scan_box=878,2194,971,2283 size=700x670
2026-12-03 17:14:19 UTC  CROP  P14 P14_c01.jpg scan_box=23,1932,567,2306 size=700x481 on=G04
2026-12-03 17:15:10 UTC  CROP  P14 P14_c02.jpg scan_box=250,1830,609,2176 size=700x675 on=G04
2026-12-03 17:16:35 UTC  READINGS  places=7 letters=7 seen_sha256=4a345866e5de94bcba44f25de0f9ae7e901ef41aee05dd6b2f1d373b15cb1305
2026-12-03 17:18:01 UTC  CROP  X01 X01_c01.jpg scan_box=469,2277,709,2348 size=700x207 on=G04
2026-12-03 17:20:29 UTC  APPLY  places=7 changed=8 page_sha256=10979e28e3b45cd23077c30371c4c1f8c0024e08e327519071a68439ec1f2edf answers_sha256=8d17c9c6d7c5f4cb7bdb43ac0c97c16bed8690f330ccead2534888b59e72d3ee unknown_commands=0
2026-12-03 17:20:29 UTC  DONE  all conditions hold
2026-12-03 17:42:38 UTC  DONE  all conditions hold
```
