# How the run worked: R78_03_78_106

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run R78_03_78_106

Page: cote 78, scan 106. Written by tools/done.py from out/progress.log, 2026-12-01 18:11:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PLAIN | 1 |
| SKELETON | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 4 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 18:00:45 UTC  PLACES  places=8 pictures=3 his=0 placed_by_map=8
2026-12-01 18:01:12 UTC  CROP  P04 P04_c01.jpg scan_box=309,339,984,450 size=700x115
2026-12-01 18:01:12 UTC  CROP  P04 P04_c02.jpg scan_box=225,375,503,519 size=700x363
2026-12-01 18:01:13 UTC  CROP  P06 P06_c01.jpg scan_box=1249,392,1589,563 size=700x352
2026-12-01 18:01:13 UTC  CROP  P07 P07_c01.jpg scan_box=880,572,1197,706 size=700x296
2026-12-01 18:01:13 UTC  CROP  P07 P07_c02.jpg scan_box=259,539,839,743 size=700x246
2026-12-01 18:01:13 UTC  CROP  P10 P10_c01.jpg scan_box=256,1029,572,1134 size=700x233
2026-12-01 18:01:13 UTC  CROP  P15 P15_c01.jpg scan_box=1058,1007,1354,1126 size=700x281
2026-12-01 18:01:14 UTC  CROP  P20 P20_c01.jpg scan_box=864,1177,1090,1324 size=700x455
2026-12-01 18:01:14 UTC  CROP  P27 P27_c01.jpg scan_box=815,1386,992,1483 size=700x384
2026-12-01 18:01:14 UTC  CROP  P38 P38_c01.jpg scan_box=1250,2219,1635,2331 size=700x204
2026-12-01 18:01:48 UTC  READINGS  places=8 letters=16 seen_sha256=a274bf0844ea7574f33ced5cce038d3502790cec226f381765b1919200382d07
2026-12-01 18:03:14 UTC  APPLY  places=8 changed=4 page_sha256=510dcbdf1c88f2a536ac90cc5d3953adbb54837ded2589c6acd0293b8923dc4b answers_sha256=9071dc4ca68041828042ba4ff2fefc09000236568792e155b5fdf9fc75f37c2c unknown_commands=0
2026-12-01 18:03:14 UTC  DONE  all conditions hold
2026-12-01 18:11:07 UTC  DONE  all conditions hold
```
