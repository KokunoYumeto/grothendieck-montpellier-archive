# How the run worked: Q157x4_09_157-4_046

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_09_157-4_046

Page: cote 157-4, scan 46. Written by tools/done.py from out/progress.log, 2026-12-03 16:43:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:22:09 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=17
2026-12-03 16:23:28 UTC  CROP  P01 P01_c01.jpg scan_box=438,136,682,240 size=700x298
2026-12-03 16:23:28 UTC  CROP  P03 P03_c01.jpg scan_box=1006,324,1123,419 size=700x568
2026-12-03 16:23:28 UTC  CROP  P04 P04_c01.jpg scan_box=785,417,897,517 size=700x625
2026-12-03 16:23:28 UTC  CROP  P05 P05_c01.jpg scan_box=280,525,432,622 size=700x447
2026-12-03 16:23:28 UTC  CROP  P05 P05_c02.jpg scan_box=509,506,1020,620 size=700x156
2026-12-03 16:23:28 UTC  CROP  P07 P07_c01.jpg scan_box=490,606,609,708 size=700x600
2026-12-03 16:23:29 UTC  CROP  P10 P10_c01.jpg scan_box=1533,944,1663,1061 size=700x630
2026-12-03 16:23:29 UTC  CROP  P11 P11_c01.jpg scan_box=620,1347,867,1468 size=700x343
2026-12-03 16:23:29 UTC  CROP  P12 P12_c01.jpg scan_box=429,1440,809,1556 size=700x214
2026-12-03 16:23:30 UTC  CROP  P13 P13_c01.jpg scan_box=1285,1414,1643,1515 size=700x197
2026-12-03 16:23:30 UTC  CROP  P14 P14_c01.jpg scan_box=1454,1468,1590,1573 size=700x540
2026-12-03 16:23:30 UTC  CROP  P15 P15_c01.jpg scan_box=655,1695,1041,1833 size=700x250
2026-12-03 16:23:30 UTC  CROP  P16 P16_c01.jpg scan_box=1091,1680,1323,1802 size=700x368
2026-12-03 16:23:30 UTC  CROP  P17 P17_c01.jpg scan_box=1068,2166,1288,2281 size=700x366
2026-12-03 16:25:50 UTC  CROP  P14 P14_c02.jpg scan_box=293,1669,535,1784 size=700x333
2026-12-03 16:26:52 UTC  READINGS  places=13 letters=13 seen_sha256=2f231767ad499176fc1b8ffaabcc41607050f8c46c879cff7c2a58cd114e3c7e
2026-12-03 16:27:42 UTC  CROP  X01 X01_c01.jpg scan_box=539,321,713,432 size=700x447 on=G01
2026-12-03 16:32:52 UTC  APPLY  places=13 changed=10 page_sha256=3f9d95957fc0db1e43c8e2a2a6ec37f9f6866bc93e55f0e9e468118ef11a8595 answers_sha256=f4094fd2070dd0314f1857088f93d246c9c476fab77ac2974b8b7d28ae361a5d unknown_commands=0
2026-12-03 16:32:52 UTC  DONE  all conditions hold
2026-12-03 16:43:09 UTC  DONE  all conditions hold
```
