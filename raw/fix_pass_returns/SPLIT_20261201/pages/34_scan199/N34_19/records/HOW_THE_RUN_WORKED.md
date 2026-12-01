# How the run worked: N34_19_34_199

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_19_34_199

Page: cote 34, scan 199. Written by tools/done.py from out/progress.log, 2026-12-01 18:26:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 5 |
| open | 1 |

| decided by | places |
|---|---|
| PAGE | 3 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 17:48:44 UTC  PLACES  places=7 pictures=3 his=0 placed_by_map=12
2026-12-01 17:49:18 UTC  CROP  P04 P04_c01.jpg scan_box=595,353,712,433 size=700x479
2026-12-01 17:49:18 UTC  CROP  P07 P07_c01.jpg scan_box=1035,542,1300,648 size=700x280
2026-12-01 17:49:18 UTC  CROP  P08 P08_c01.jpg scan_box=521,671,677,749 size=700x350
2026-12-01 17:49:19 UTC  CROP  P08 P08_c02.jpg scan_box=651,666,766,761 size=700x578
2026-12-01 17:49:19 UTC  CROP  P16 P16_c01.jpg scan_box=1249,1274,1432,1335 size=700x233
2026-12-01 17:49:19 UTC  CROP  P16 P16_c02.jpg scan_box=319,1385,763,1510 size=700x197
2026-12-01 17:49:20 UTC  CROP  P19 P19_c01.jpg scan_box=764,1509,876,1591 size=700x512
2026-12-01 17:49:21 UTC  CROP  P23 P23_c01.jpg scan_box=985,1682,1174,1781 size=700x367
2026-12-01 17:49:21 UTC  CROP  P23 P23_c02.jpg scan_box=1298,1668,1471,1770 size=700x413
2026-12-01 17:49:22 UTC  CROP  P26 P26_c01.jpg scan_box=926,1860,1027,1972 size=631x700
2026-12-01 17:50:02 UTC  READINGS  places=7 letters=10 seen_sha256=70389345611be20ea0dc441a8f19766e557568ef81718b463f8a1eab37c793bc
2026-12-01 17:50:40 UTC  CROP  P19 P19_c02.jpg scan_box=797,1526,861,1578 size=700x569
2026-12-01 17:51:16 UTC  APPLY  places=7 changed=6 page_sha256=243f7378cba2b4dfc33dade6f045dbd0e3c91937f9eb163ab3c6b93d65a209fc answers_sha256=972eb1ca237ce312ab7cac36777287b1ad59193e7176c7bcff6bfd08cd76585e unknown_commands=0
2026-12-01 17:51:17 UTC  DONE  all conditions hold
2026-12-01 18:26:44 UTC  DONE  all conditions hold
```
