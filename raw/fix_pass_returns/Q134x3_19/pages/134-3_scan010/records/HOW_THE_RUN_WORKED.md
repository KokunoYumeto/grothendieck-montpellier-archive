# How the run worked: Q134x3_19_134-3_010

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x3_19_134-3_010

Page: cote 134-3, scan 10. Written by tools/done.py from out/progress.log, 2026-12-03 15:30:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 11 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 10 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| changed, without a close-up | 1 |
| kept, on a close-up | 2 |

Changed without a close-up: X02 (none (G06 x1.00)).

## The log

```
2026-12-03 15:19:39 UTC  PLACES  places=16 pictures=7 his=0 placed_by_map=27
2026-12-03 15:21:04 UTC  CROP  P02 P02_c01.jpg scan_box=249,349,316,414 size=700x679
2026-12-03 15:21:04 UTC  CROP  P03 P03_c01.jpg scan_box=1502,564,1567,626 size=700x668
2026-12-03 15:21:04 UTC  CROP  P04 P04_c01.jpg scan_box=733,727,805,781 size=700x525
2026-12-03 15:21:05 UTC  CROP  P06 P06_c01.jpg scan_box=868,764,960,838 size=700x563
2026-12-03 15:21:05 UTC  CROP  P08 P08_c01.jpg scan_box=922,867,1109,927 size=700x225
2026-12-03 15:21:05 UTC  CROP  P09 P09_c01.jpg scan_box=219,1014,286,1090 size=617x700
2026-12-03 15:21:05 UTC  CROP  P10 P10_c01.jpg scan_box=642,1020,752,1084 size=700x407
2026-12-03 15:21:06 UTC  CROP  P11 P11_c01.jpg scan_box=897,1125,1098,1189 size=700x223
2026-12-03 15:21:06 UTC  CROP  P12 P12_c01.jpg scan_box=179,1155,603,1241 size=700x142
2026-12-03 15:21:06 UTC  CROP  P13 P13_c01.jpg scan_box=243,1343,320,1393 size=700x455
2026-12-03 15:21:06 UTC  CROP  P14 P14_c01.jpg scan_box=421,1382,617,1451 size=700x246
2026-12-03 15:21:06 UTC  CROP  P17 P17_c01.jpg scan_box=1361,1443,1464,1504 size=700x415
2026-12-03 15:21:07 UTC  CROP  P23 P23_c01.jpg scan_box=305,1757,394,1830 size=700x574
2026-12-03 15:21:07 UTC  CROP  P26 P26_c01.jpg scan_box=1417,1754,1520,1822 size=700x462
2026-12-03 15:21:07 UTC  CROP  P27 P27_c01.jpg scan_box=994,1861,1104,1924 size=700x401
2026-12-03 15:21:08 UTC  CROP  P29 P29_c01.jpg scan_box=42,760,192,855 size=700x443 on=G04
2026-12-03 15:23:36 UTC  READINGS  places=16 letters=16 seen_sha256=44c900e1ef71395eaf43af578319e32199a86a6d236ba89ac9909e506cf29f20
2026-12-03 15:26:19 UTC  CROP  P11 P11_c02.jpg scan_box=675,1127,911,1177 size=700x148
2026-12-03 15:26:19 UTC  CROP  X01 X01_c01.jpg scan_box=770,809,926,859 size=700x224 on=G04
2026-12-03 15:30:17 UTC  APPLY  places=16 changed=16 page_sha256=b3535113a71b8e57eab771d825c49b7f7852176042bd1cb3d95ca52b8a933359 answers_sha256=f90299420eddc03d6a99067fce7c5df746323a77e550c2bc8b735b578a7b51a8 unknown_commands=0
2026-12-03 15:30:18 UTC  DONE  all conditions hold
```
