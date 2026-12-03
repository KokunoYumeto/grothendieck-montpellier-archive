# How the run worked: Q157x1_09_157-1_045

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_09_157-1_045

Page: cote 157-1, scan 45. Written by tools/done.py from out/progress.log, 2026-12-03 20:35:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:27:24 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=18
2026-12-03 20:28:03 UTC  CROP  P01 P01_c01.jpg scan_box=226,106,410,174 size=700x259
2026-12-03 20:28:03 UTC  CROP  P03 P03_c01.jpg scan_box=1133,355,1480,445 size=700x182
2026-12-03 20:28:03 UTC  CROP  P04 P04_c01.jpg scan_box=1053,456,1356,520 size=700x148
2026-12-03 20:28:04 UTC  CROP  P05 P05_c01.jpg scan_box=1168,538,1379,605 size=700x222
2026-12-03 20:28:04 UTC  CROP  P05 P05_c02.jpg scan_box=218,717,318,776 size=700x413
2026-12-03 20:28:05 UTC  CROP  P08 P08_c01.jpg scan_box=1208,1030,1287,1096 size=700x585
2026-12-03 20:28:05 UTC  CROP  P10 P10_c01.jpg scan_box=867,1147,1047,1225 size=700x303
2026-12-03 20:28:05 UTC  CROP  P11 P11_c01.jpg scan_box=452,1324,729,1396 size=700x182
2026-12-03 20:28:06 UTC  CROP  P12 P12_c01.jpg scan_box=645,1373,905,1533 size=700x431
2026-12-03 20:28:06 UTC  CROP  P12 P12_c02.jpg scan_box=717,1425,1018,1595 size=700x395
2026-12-03 20:28:07 UTC  CROP  P13 P13_c01.jpg scan_box=428,1632,696,1757 size=700x326
2026-12-03 20:28:07 UTC  CROP  P13 P13_c02.jpg scan_box=754,1608,952,1742 size=700x474
2026-12-03 20:28:07 UTC  CROP  P14 P14_c01.jpg scan_box=1107,1587,1320,1692 size=700x345
2026-12-03 20:29:28 UTC  READINGS  places=10 letters=10 seen_sha256=728407754292738d713b4065527cba494fe0ccf8bb0be2798695a94da0e84384
2026-12-03 20:30:57 UTC  APPLY  places=10 changed=8 page_sha256=fc5a217e00c72421af4639b3e565e3556aaade0ee3143e627609952dff515bc0 answers_sha256=31d4cd47d958d0ff0ffdec5839f89ad27769f63180892eb88f79990ba1e7db1f unknown_commands=0
2026-12-03 20:30:57 UTC  DONE  all conditions hold
2026-12-03 20:34:19 UTC  APPLY  places=10 changed=8 page_sha256=fc5a217e00c72421af4639b3e565e3556aaade0ee3143e627609952dff515bc0 answers_sha256=4ea5be81102a4fdfddd8d216ed4884ad4762d63411624576d036f62f8374d91d unknown_commands=0
2026-12-03 20:34:20 UTC  DONE  all conditions hold
2026-12-03 20:35:21 UTC  DONE  all conditions hold
```
