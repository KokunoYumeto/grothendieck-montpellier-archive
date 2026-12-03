# How the run worked: Q157x5_21_157-5_105

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_21_157-5_105

Page: cote 157-5, scan 105. Written by tools/done.py from out/progress.log, 2026-12-03 20:14:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 7 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:09:13 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=18
2026-12-03 20:09:30 UTC  CROP  P06 P06_c01.jpg scan_box=216,1082,400,1189 size=700x407
2026-12-03 20:09:30 UTC  CROP  P07 P07_c01.jpg scan_box=455,1128,630,1251 size=700x492
2026-12-03 20:09:30 UTC  CROP  P07 P07_c02.jpg scan_box=636,1091,1098,1227 size=700x206
2026-12-03 20:09:30 UTC  CROP  P08 P08_c01.jpg scan_box=233,1358,373,1454 size=700x480
2026-12-03 20:09:31 UTC  CROP  P09 P09_c01.jpg scan_box=427,1290,572,1423 size=700x642
2026-12-03 20:09:31 UTC  CROP  P10 P10_c01.jpg scan_box=574,1288,744,1432 size=700x593
2026-12-03 20:09:31 UTC  CROP  P15 P15_c01.jpg scan_box=326,2109,575,2214 size=700x295
2026-12-03 20:09:31 UTC  CROP  P17 P17_c01.jpg scan_box=887,2156,1008,2248 size=700x532
2026-12-03 20:09:39 UTC  CROP  P06 P06_c02.jpg scan_box=266,2035,453,2113 size=700x292 on=G04
2026-12-03 20:09:39 UTC  CROP  P06 P06_c03.jpg scan_box=1308,861,1495,972 size=700x416
2026-12-03 20:09:50 UTC  READINGS  places=7 letters=7 seen_sha256=8e548ca4f4d55edf630858ac6f68f455b1279d9b6067fefbd4c1c998ddf1142e
2026-12-03 20:10:22 UTC  APPLY  places=7 changed=7 page_sha256=632bd2147ea29c7ad7f505f906fb55289be02998a0ebd30cc2bd53aadbbf4ce5 answers_sha256=fa5c495413324e12cb5c7aba952cb714f311037250342c43633f1c9058e1aa2c unknown_commands=0
2026-12-03 20:10:22 UTC  DONE  all conditions hold
2026-12-03 20:14:52 UTC  DONE  all conditions hold
```
