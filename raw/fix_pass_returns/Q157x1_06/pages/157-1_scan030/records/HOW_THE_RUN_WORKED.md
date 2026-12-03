# How the run worked: Q157x1_06_157-1_030

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_06_157-1_030

Page: cote 157-1, scan 30. Written by tools/done.py from out/progress.log, 2026-12-03 18:37:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:25:13 UTC  PLACES  places=6 pictures=5 his=0 placed_by_map=15
2026-12-03 18:26:36 UTC  CROP  P03 P03_c01.jpg scan_box=928,571,1079,641 size=700x325
2026-12-03 18:26:36 UTC  CROP  P04 P04_c01.jpg scan_box=226,691,768,769 size=700x101
2026-12-03 18:26:37 UTC  CROP  P07 P07_c01.jpg scan_box=1206,798,1384,876 size=700x307
2026-12-03 18:26:37 UTC  CROP  P09 P09_c01.jpg scan_box=338,895,550,1074 size=700x591
2026-12-03 18:26:38 UTC  CROP  P09 P09_c02.jpg scan_box=911,885,1109,1026 size=700x498
2026-12-03 18:26:38 UTC  CROP  P14 P14_c01.jpg scan_box=1011,2160,1093,2231 size=700x606
2026-12-03 18:26:38 UTC  CROP  P17 P17_c01.jpg scan_box=1034,1450,1657,1651 size=700x226 on=page
2026-12-03 18:26:39 UTC  CROP  P17 P17_c02.jpg scan_box=1030,1518,1178,1631 size=700x534 on=page
2026-12-03 18:27:51 UTC  CROP  P17 P17_c03.jpg scan_box=1433,1490,1657,1599 size=700x341 on=page
2026-12-03 18:28:28 UTC  READINGS  places=6 letters=6 seen_sha256=c30bc591fe2dbbf90d927003b250f0e622478244b322e18e006f3762beb775c9
2026-12-03 18:31:29 UTC  APPLY  places=6 changed=5 page_sha256=c784ee004400dd90124569bdd5a03e2942b7596d9b1bb1add5931046831e575f answers_sha256=bd56edeb0c90b2d3042520e868041982e3907536349ab9a759b60c3b8114995f unknown_commands=0
2026-12-03 18:31:30 UTC  DONE  all conditions hold
2026-12-03 18:37:44 UTC  DONE  all conditions hold
```
