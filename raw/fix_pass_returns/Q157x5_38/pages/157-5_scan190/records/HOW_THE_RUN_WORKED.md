# How the run worked: Q157x5_38_157-5_190

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_38_157-5_190

Page: cote 157-5, scan 190. Written by tools/done.py from out/progress.log, 2026-12-03 15:44:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:39:14 UTC  PLACES  places=11 pictures=3 his=0 placed_by_map=21
2026-12-03 15:40:05 UTC  CROP  P01 P01_c01.jpg scan_box=354,172,719,272 size=700x192
2026-12-03 15:40:06 UTC  CROP  P01 P01_c02.jpg scan_box=1087,386,1498,501 size=700x196
2026-12-03 15:40:07 UTC  CROP  P01 P01_c03.jpg scan_box=1483,136,1682,286 size=700x528
2026-12-03 15:40:08 UTC  CROP  P02 P02_c01.jpg scan_box=247,310,359,407 size=700x606
2026-12-03 15:40:08 UTC  CROP  P04 P04_c01.jpg scan_box=1133,1059,1583,1170 size=700x173
2026-12-03 15:40:09 UTC  CROP  P06 P06_c01.jpg scan_box=1226,1166,1415,1261 size=700x352
2026-12-03 15:40:10 UTC  CROP  P07 P07_c01.jpg scan_box=273,1293,423,1429 size=700x635
2026-12-03 15:40:11 UTC  CROP  P08 P08_c01.jpg scan_box=1372,1329,1496,1402 size=700x412
2026-12-03 15:40:11 UTC  CROP  P09 P09_c01.jpg scan_box=429,1482,892,1578 size=700x145
2026-12-03 15:40:12 UTC  CROP  P12 P12_c01.jpg scan_box=527,1541,638,1631 size=700x568
2026-12-03 15:40:13 UTC  CROP  P13 P13_c01.jpg scan_box=1204,1433,1379,1553 size=700x480
2026-12-03 15:40:13 UTC  CROP  P14 P14_c01.jpg scan_box=1368,1652,1657,1748 size=700x233 on=G03
2026-12-03 15:40:14 UTC  CROP  P20 P20_c01.jpg scan_box=1251,2157,1375,2250 size=700x525
2026-12-03 15:41:29 UTC  READINGS  places=11 letters=11 seen_sha256=585bfa466bdfc4650209b436ed5232e20f18f751a876b6a32ab64c3e674ce723
2026-12-03 15:44:59 UTC  APPLY  places=11 changed=6 page_sha256=37aecd66a2b6931e6df006fce092f278b3710381728cf733420076d567327b87 answers_sha256=a13aa9486fd19d1c198c88401e1455590bc8255330801f0865975e14e6a215d9 unknown_commands=0
2026-12-03 15:44:59 UTC  DONE  all conditions hold
```
