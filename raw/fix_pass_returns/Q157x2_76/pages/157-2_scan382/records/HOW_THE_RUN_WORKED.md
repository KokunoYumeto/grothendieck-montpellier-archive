# How the run worked: Q157x2_76_157-2_382

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_76_157-2_382

Page: cote 157-2, scan 382. Written by tools/done.py from out/progress.log, 2026-12-03 18:40:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:28:15 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=16
2026-12-03 18:30:10 UTC  CROP  P01 P01_c01.jpg scan_box=573,172,969,253 size=700x143
2026-12-03 18:30:10 UTC  CROP  P01 P01_c02.jpg scan_box=281,178,367,243 size=700x529
2026-12-03 18:30:10 UTC  CROP  P05 P05_c01.jpg scan_box=246,929,791,1032 size=700x132
2026-12-03 18:30:10 UTC  CROP  P07 P07_c01.jpg scan_box=389,1154,561,1251 size=700x395
2026-12-03 18:30:11 UTC  CROP  P09 P09_c01.jpg scan_box=838,1290,1022,1381 size=700x346
2026-12-03 18:30:11 UTC  CROP  P11 P11_c01.jpg scan_box=765,1443,1061,1571 size=700x303
2026-12-03 18:30:11 UTC  CROP  P11 P11_c02.jpg scan_box=1436,1442,1658,1573 size=700x413
2026-12-03 18:30:11 UTC  CROP  P13 P13_c01.jpg scan_box=1345,1639,1429,1757 size=498x700
2026-12-03 18:30:11 UTC  CROP  P14 P14_c01.jpg scan_box=708,1820,1199,1941 size=700x173
2026-12-03 18:30:11 UTC  CROP  P15 P15_c01.jpg scan_box=767,2025,1010,2098 size=700x210
2026-12-03 18:30:12 UTC  CROP  P17 P17_c01.jpg scan_box=30,1229,268,1565 size=496x700 on=G03
2026-12-03 18:30:12 UTC  CROP  P17 P17_c02.jpg scan_box=15,1500,312,1847 size=599x700 on=G03
2026-12-03 18:32:00 UTC  CROP  X01 X01_c01.jpg scan_box=1214,261,1400,339 size=700x294 on=G01
2026-12-03 18:32:00 UTC  CROP  X02 X02_c01.jpg scan_box=918,1218,1046,1307 size=700x487 on=G02
2026-12-03 18:32:01 UTC  CROP  X03 X03_c01.jpg scan_box=632,683,909,837 size=700x389 on=G02
2026-12-03 18:32:01 UTC  CROP  X04 X04_c01.jpg scan_box=891,444,971,503 size=700x516 on=G01
2026-12-03 18:35:25 UTC  READINGS  places=9 letters=9 seen_sha256=321f370c928746e5e558682efcf0ecd0cbe95e123e75bf02f578ca1cc5159c8c
2026-12-03 18:39:38 UTC  APPLY  places=9 changed=11 page_sha256=eb73006f01661dab839152da2fb2bed7d12f905449689f75bac33e43febf2c78 answers_sha256=ca1d1819926ec70d4b6ef3b8435f18c458212a3801ce567a3bc761fabf62d404 unknown_commands=0
2026-12-03 18:39:38 UTC  DONE  all conditions hold
2026-12-03 18:40:06 UTC  DONE  all conditions hold
```
