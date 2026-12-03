# How the run worked: Q157x5_72_157-5_360

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_72_157-5_360

Page: cote 157-5, scan 360. Written by tools/done.py from out/progress.log, 2026-12-03 18:15:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:11:20 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=17
2026-12-03 18:12:16 UTC  CROP  P02 P02_c01.jpg scan_box=382,200,539,316 size=700x517
2026-12-03 18:12:16 UTC  CROP  P04 P04_c01.jpg scan_box=1343,190,1434,255 size=700x500
2026-12-03 18:12:16 UTC  CROP  P08 P08_c01.jpg scan_box=1477,398,1676,488 size=700x317
2026-12-03 18:12:16 UTC  CROP  P09 P09_c01.jpg scan_box=246,564,796,724 size=700x204
2026-12-03 18:12:16 UTC  CROP  P10 P10_c01.jpg scan_box=586,845,745,940 size=700x418
2026-12-03 18:12:16 UTC  CROP  P11 P11_c01.jpg scan_box=378,1059,612,1158 size=700x296
2026-12-03 18:12:16 UTC  CROP  P13 P13_c01.jpg scan_box=1147,1740,1493,1867 size=700x257
2026-12-03 18:12:17 UTC  CROP  P14 P14_c01.jpg scan_box=1334,1855,1627,1950 size=700x227
2026-12-03 18:12:17 UTC  CROP  P17 P17_c01.jpg scan_box=665,2210,944,2283 size=700x183
2026-12-03 18:13:26 UTC  READINGS  places=9 letters=9 seen_sha256=3401e220f2e05c299e5993fe40f23dc69a63937c9ef1363cb0f9ff223db2cecf
2026-12-03 18:15:12 UTC  APPLY  places=9 changed=4 page_sha256=1731d64f19e37fc8c5474e508472766d8d1e408cb1e95e5b3bb744522ef315ab answers_sha256=d20dbe34109f5e77871a08d29a7bef12cd52edaec71ad1de889bfdbf60dd3f5a unknown_commands=0
2026-12-03 18:15:12 UTC  DONE  all conditions hold
```
