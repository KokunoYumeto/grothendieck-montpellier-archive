# How the run worked: Q157x2_13_157-2_063

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_13_157-2_063

Page: cote 157-2, scan 63. Written by tools/done.py from out/progress.log, 2026-12-03 18:16:00 UTC.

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
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:11:59 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=16
2026-12-03 18:12:45 UTC  CROP  P03 P03_c01.jpg scan_box=731,486,1009,593 size=700x269
2026-12-03 18:12:45 UTC  CROP  P05 P05_c01.jpg scan_box=224,607,451,703 size=700x296
2026-12-03 18:12:46 UTC  CROP  P08 P08_c01.jpg scan_box=231,912,465,1030 size=700x353
2026-12-03 18:12:46 UTC  CROP  P09 P09_c01.jpg scan_box=422,1102,647,1234 size=700x411
2026-12-03 18:12:47 UTC  CROP  P09 P09_c02.jpg scan_box=1189,1076,1362,1191 size=700x465
2026-12-03 18:12:47 UTC  CROP  P15 P15_c01.jpg scan_box=1432,1818,1527,1893 size=700x553
2026-12-03 18:12:47 UTC  CROP  P18 P18_c01.jpg scan_box=533,2202,760,2290 size=700x271
2026-12-03 18:12:48 UTC  CROP  P19 P19_c01.jpg scan_box=4,753,291,1060 size=654x700 on=G02
2026-12-03 18:12:48 UTC  CROP  X01 X01_c01.jpg scan_box=1001,1237,1266,1331 size=700x248 on=G03
2026-12-03 18:13:32 UTC  READINGS  places=7 letters=7 seen_sha256=2a3579e9aa3101c55945487c2d241b9ee5a635a468b9b0a67dc59470b0e04d7b
2026-12-03 18:14:56 UTC  CROP  X02 X02_c01.jpg scan_box=490,826,576,886 size=700x488 on=G02
2026-12-03 18:15:59 UTC  APPLY  places=7 changed=6 page_sha256=9abb119e34c232f0e8113d1b0bd36694552d829fac299e63fe76c0acc92c98c5 answers_sha256=e39714b3377ba71e9cc278b6ae9f1300e357587ea8cc928dbfb48a81cd14fc26 unknown_commands=0
2026-12-03 18:16:00 UTC  DONE  all conditions hold
```
