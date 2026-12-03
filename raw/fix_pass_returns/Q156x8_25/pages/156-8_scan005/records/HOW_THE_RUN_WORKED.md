# How the run worked: Q156x8_25_156-8_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_25_156-8_005

Page: cote 156-8, scan 5. Written by tools/done.py from out/progress.log, 2026-12-03 15:45:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 8 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 4 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:37:43 UTC  PLACES  places=11 pictures=8 his=0 placed_by_map=39
2026-12-03 15:39:11 UTC  CROP  P06 P06_c01.jpg scan_box=925,1980,1007,2025 size=700x384 on=G06
2026-12-03 15:39:11 UTC  CROP  P09 P09_c01.jpg scan_box=91,1981,358,2028 size=700x123 on=G06
2026-12-03 15:39:12 UTC  CROP  P10 P10_c01.jpg scan_box=436,1829,540,1883 size=700x363 on=G05
2026-12-03 15:39:12 UTC  CROP  P12 P12_c01.jpg scan_box=99,1788,209,1857 size=700x439 on=G05
2026-12-03 15:39:12 UTC  CROP  P16 P16_c01.jpg scan_box=1083,1569,1248,1624 size=700x233 on=G05
2026-12-03 15:39:13 UTC  CROP  P19 P19_c01.jpg scan_box=1271,1463,1494,1523 size=700x188 on=G04
2026-12-03 15:39:13 UTC  CROP  P21 P21_c01.jpg scan_box=239,1467,348,1524 size=700x366 on=G04
2026-12-03 15:39:13 UTC  CROP  P22 P22_c01.jpg scan_box=740,1298,1193,1360 size=700x96 on=G04
2026-12-03 15:39:14 UTC  CROP  P25 P25_c01.jpg scan_box=717,990,914,1059 size=700x245 on=G03
2026-12-03 15:39:14 UTC  CROP  P26 P26_c01.jpg scan_box=1117,939,1239,1011 size=700x413 on=G03
2026-12-03 15:39:14 UTC  CROP  P30 P30_c01.jpg scan_box=1325,683,1409,726 size=700x358 on=G02
2026-12-03 15:40:37 UTC  READINGS  places=11 letters=11 seen_sha256=602d9c28160e7143a09ee1b3c4ff3b6de4642d9ed57f45577e775bddedcc762d
2026-12-03 15:42:40 UTC  CROP  X01 X01_c01.jpg scan_box=594,480,922,532 size=700x111 on=G01
2026-12-03 15:44:39 UTC  APPLY  places=11 changed=5 page_sha256=37f3e2b47ede91d769c5fd5a1e2b9ab145be49e2d40867f05a2ebf00a64f0218 answers_sha256=85a165b641c09c345831cd50588c208b73eea4811227ccdf10d7443e50d0e672 unknown_commands=0
2026-12-03 15:44:39 UTC  DONE  all conditions hold
2026-12-03 15:45:10 UTC  DONE  all conditions hold
```
