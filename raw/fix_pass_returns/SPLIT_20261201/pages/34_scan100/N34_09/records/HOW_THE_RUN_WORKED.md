# How the run worked: N34_09_34_100

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_09_34_100

Page: cote 34, scan 100. Written by tools/done.py from out/progress.log, 2026-12-01 18:02:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 17:48:33 UTC  PLACES  places=7 pictures=3 his=0 placed_by_map=10
2026-12-01 17:48:57 UTC  CROP  P05 P05_c01.jpg scan_box=406,525,474,575 size=700x515
2026-12-01 17:48:59 UTC  CROP  P06 P06_c01.jpg scan_box=652,473,718,552 size=585x700
2026-12-01 17:49:01 UTC  CROP  P08 P08_c01.jpg scan_box=1196,488,1338,568 size=700x394
2026-12-01 17:49:03 UTC  CROP  P08 P08_c02.jpg scan_box=1349,511,1445,573 size=700x452
2026-12-01 17:49:04 UTC  CROP  P10 P10_c01.jpg scan_box=1582,598,1656,664 size=700x624
2026-12-01 17:49:05 UTC  CROP  P12 P12_c01.jpg scan_box=782,675,890,740 size=700x421
2026-12-01 17:49:06 UTC  CROP  P25 P25_c01.jpg scan_box=630,1352,1286,1476 size=700x132
2026-12-01 17:49:07 UTC  CROP  P38 P38_c01.jpg scan_box=1316,2024,1399,2080 size=700x472
2026-12-01 17:49:34 UTC  READINGS  places=7 letters=13 seen_sha256=1024decb23320e39fb490485826f60a791ce296944e0b35903dfa4e38fd7551b
2026-12-01 17:50:21 UTC  CROP  P25 P25_c02.jpg scan_box=634,1368,1017,1436 size=700x124
2026-12-01 17:51:25 UTC  APPLY  places=7 changed=4 page_sha256=d0f264d096abe78f69d9a112ade37def473893ca6715663fb96a390f1d2e0339 answers_sha256=7452ac096c86a9bd9086dfadc40d6526b0b6979dde83c487d3dfdae53d15048d unknown_commands=0
2026-12-01 17:51:25 UTC  DONE  all conditions hold
2026-12-01 18:01:01 UTC  READINGS  places=7 letters=13 seen_sha256=30b1377aeda151a6bd6d632daaa1c5f7148c9017d448e4d61316275093299fee
2026-12-01 18:01:02 UTC  APPLY  places=7 changed=4 page_sha256=5f95928143f69b4a6e041a9e454212ccaa91aefbc81c03dacd1c0a7c499ceb4a answers_sha256=e8d10807631093751133eedc67df4fef0fb1682573ecb89133a07d60f34e0637 unknown_commands=0
2026-12-01 18:01:02 UTC  DONE  all conditions hold
2026-12-01 18:02:30 UTC  DONE  all conditions hold
```
