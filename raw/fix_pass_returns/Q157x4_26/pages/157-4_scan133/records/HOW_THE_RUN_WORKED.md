# How the run worked: Q157x4_26_157-4_133

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_26_157-4_133

Page: cote 157-4, scan 133. Written by tools/done.py from out/progress.log, 2026-12-03 16:22:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:11:09 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=27
2026-12-03 16:12:28 UTC  CROP  P01 P01_c01.jpg scan_box=636,88,692,151 size=622x700
2026-12-03 16:12:28 UTC  CROP  P02 P02_c01.jpg scan_box=1023,75,1151,150 size=700x410
2026-12-03 16:12:29 UTC  CROP  P05 P05_c01.jpg scan_box=904,237,1171,328 size=700x239
2026-12-03 16:12:29 UTC  CROP  P07 P07_c01.jpg scan_box=833,428,947,538 size=700x675
2026-12-03 16:12:29 UTC  CROP  P09 P09_c01.jpg scan_box=345,595,461,661 size=700x398
2026-12-03 16:12:29 UTC  CROP  P10 P10_c01.jpg scan_box=1210,541,1293,612 size=700x599
2026-12-03 16:12:30 UTC  CROP  P11 P11_c01.jpg scan_box=597,644,1061,832 size=700x284
2026-12-03 16:12:30 UTC  CROP  P21 P21_c01.jpg scan_box=632,1387,725,1461 size=700x557
2026-12-03 16:12:30 UTC  CROP  P23 P23_c01.jpg scan_box=1410,1303,1660,1410 size=700x300 on=G03
2026-12-03 16:12:30 UTC  CROP  P25 P25_c01.jpg scan_box=787,1910,1040,1976 size=700x183
2026-12-03 16:12:30 UTC  CROP  P25 P25_c02.jpg scan_box=887,2007,1214,2078 size=700x152
2026-12-03 16:12:31 UTC  CROP  X01 X01_c01.jpg scan_box=1430,1245,1611,1310 size=700x251 on=G03
2026-12-03 16:12:31 UTC  CROP  X02 X02_c01.jpg scan_box=675,1712,931,1782 size=700x191 on=G04
2026-12-03 16:12:31 UTC  CROP  X03 X03_c01.jpg scan_box=481,2224,640,2281 size=700x251 on=G05
2026-12-03 16:15:03 UTC  READINGS  places=10 letters=10 seen_sha256=baf9be1add65ee8551473ed4c43da603fe422f171fe65aef84f85956260114b1
2026-12-03 16:21:57 UTC  APPLY  places=10 changed=12 page_sha256=ebcf7083dc4f3b91a1a722e272222ca02841e885fc3c9c320cde92337ad72368 answers_sha256=c9e9ace2443230a42e8cb09c330ba158d5b38d5f7f0cb02646250712db73ec8c unknown_commands=0
2026-12-03 16:21:57 UTC  DONE  all conditions hold
2026-12-03 16:22:33 UTC  DONE  all conditions hold
```
