# How the run worked: Q64_21_64_058

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_21_64_058

Page: cote 64, scan 58. Written by tools/done.py from out/progress.log, 2026-12-03 15:10:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 3 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:06:27 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=18
2026-12-03 15:07:12 UTC  CROP  P01 P01_c01.jpg scan_box=1358,24,1665,145 size=700x276
2026-12-03 15:07:12 UTC  CROP  P06 P06_c01.jpg scan_box=1132,374,1335,456 size=700x283
2026-12-03 15:07:12 UTC  CROP  P07 P07_c01.jpg scan_box=654,506,922,586 size=700x209
2026-12-03 15:07:12 UTC  CROP  P08 P08_c01.jpg scan_box=754,504,927,583 size=700x320
2026-12-03 15:07:13 UTC  CROP  P09 P09_c01.jpg scan_box=585,663,698,768 size=700x650
2026-12-03 15:07:13 UTC  CROP  P09 P09_c02.jpg scan_box=718,660,900,749 size=700x342
2026-12-03 15:07:13 UTC  CROP  P13 P13_c01.jpg scan_box=418,1444,488,1514 size=700x700
2026-12-03 15:07:13 UTC  CROP  P14 P14_c01.jpg scan_box=485,1487,784,1759 size=700x637
2026-12-03 15:07:13 UTC  CROP  P16 P16_c01.jpg scan_box=567,1954,785,2047 size=700x299
2026-12-03 15:07:13 UTC  CROP  P16 P16_c02.jpg scan_box=1165,1897,1398,1983 size=700x258
2026-12-03 15:07:14 UTC  CROP  X01 X01_c01.jpg scan_box=626,1799,706,1882 size=675x700 on=G04
2026-12-03 15:07:56 UTC  CROP  P01 P01_c02.jpg scan_box=1496,80,1641,140 size=700x290
2026-12-03 15:07:56 UTC  CROP  P07 P07_c02.jpg scan_box=291,569,379,624 size=700x438
2026-12-03 15:07:57 UTC  CROP  P18 P18_c01.jpg scan_box=1528,2009,1629,2085 size=700x527 on=G04
2026-12-03 15:08:31 UTC  READINGS  places=9 letters=18 seen_sha256=ffd280c8468b6f1c42eb17da10c6136da758fb6c9bd7c625fec0408c5211dce4
2026-12-03 15:10:53 UTC  APPLY  places=9 changed=6 page_sha256=2286bf6f1f8637ac0a7a39e82e3f4925d4dea379280964e09d5025ce45db0fe3 answers_sha256=a28c1131af9e5141c63e2e4c65493d219b973863326609b21e9c91b0f25b4c33 unknown_commands=0
2026-12-03 15:10:54 UTC  DONE  all conditions hold
```
