# How the run worked: N34_04_34_059

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_04_34_059

Page: cote 34, scan 59. Written by tools/done.py from out/progress.log, 2026-12-01 18:05:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 17:54:58 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=13
2026-12-01 17:55:25 UTC  CROP  P02 P02_c01.jpg scan_box=285,336,502,423 size=700x281
2026-12-01 17:55:25 UTC  CROP  P06 P06_c01.jpg scan_box=1287,414,1530,505 size=700x262
2026-12-01 17:55:25 UTC  CROP  P09 P09_c01.jpg scan_box=1187,650,1316,740 size=700x488
2026-12-01 17:55:25 UTC  CROP  P14 P14_c01.jpg scan_box=351,1328,682,1399 size=700x150
2026-12-01 17:55:26 UTC  CROP  P19 P19_c01.jpg scan_box=338,1586,804,1687 size=700x152
2026-12-01 17:55:26 UTC  CROP  P26 P26_c01.jpg scan_box=334,1905,391,1984 size=505x700
2026-12-01 17:55:26 UTC  CROP  P30 P30_c01.jpg scan_box=1492,2013,1581,2073 size=700x472
2026-12-01 17:56:04 UTC  CROP  P26 P26_c02.jpg scan_box=341,1913,430,1985 size=700x566
2026-12-01 17:56:04 UTC  CROP  P14 P14_c02.jpg scan_box=515,1320,681,1398 size=700x329
2026-12-01 17:56:05 UTC  READINGS  places=7 letters=13 seen_sha256=5b307eac7c9a1371e737284379635e5b4ed925078c318ff43887063757f7d3d6
2026-12-01 17:57:04 UTC  APPLY  places=7 changed=4 page_sha256=b783c3c2b77a091494f33ab6694117d617be84a1b1ca6addad644e8bba05e4df answers_sha256=8c90407fd6792ffddee63008b9f43c429bc82e8dacf1fba3ef9fcf63515e7ed9 unknown_commands=0
2026-12-01 17:57:04 UTC  DONE  all conditions hold
2026-12-01 18:05:40 UTC  DONE  all conditions hold
```
