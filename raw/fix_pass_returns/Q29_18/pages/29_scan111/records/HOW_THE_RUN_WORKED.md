# How the run worked: Q29_18_29_111

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_18_29_111

Page: cote 29, scan 111. Written by tools/done.py from out/progress.log, 2026-12-03 15:57:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 4 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PLAIN | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 4 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:50:30 UTC  PLACES  places=10 pictures=3 his=4 placed_by_map=2
2026-12-03 15:52:04 UTC  CROP  P01 P01_c01.jpg scan_box=271,89,620,271 size=700x365
2026-12-03 15:52:04 UTC  CROP  P02 P02_c01.jpg scan_box=604,328,786,414 size=700x331 on=G01
2026-12-03 15:52:05 UTC  CROP  P02 P02_c02.jpg scan_box=887,422,1012,619 size=444x700 on=G02
2026-12-03 15:52:05 UTC  CROP  P03 P03_c01.jpg scan_box=1083,883,1388,1065 size=700x418 on=G02
2026-12-03 15:52:06 UTC  CROP  P04 P04_c01.jpg scan_box=267,1142,442,1274 size=700x528 on=G02
2026-12-03 15:52:07 UTC  CROP  P05 P05_c01.jpg scan_box=605,1142,770,1290 size=700x628 on=G02
2026-12-03 15:52:07 UTC  CROP  P06 P06_c01.jpg scan_box=618,1153,757,1287 size=700x675 on=G02
2026-12-03 15:52:08 UTC  CROP  P07 P07_c01.jpg scan_box=878,1173,1129,1249 size=700x212 on=G02
2026-12-03 15:52:09 UTC  CROP  P08 P08_c01.jpg scan_box=425,1285,915,1504 size=700x313 on=G02
2026-12-03 15:52:10 UTC  CROP  P09 P09_c01.jpg scan_box=993,1417,1404,1771 size=700x603 on=page.jpg
2026-12-03 15:52:11 UTC  CROP  P09 P09_c02.jpg scan_box=1099,1713,1674,1942 size=700x279 on=page.jpg
2026-12-03 15:52:11 UTC  CROP  P10 P10_c01.jpg scan_box=1434,1709,1678,1934 size=700x645 on=page.jpg
2026-12-03 15:53:29 UTC  READINGS  places=10 letters=20 seen_sha256=e26360f2aeae1501b03b5a96afbb6f6cde77533847f1db1da11f447bfbb17b8c
2026-12-03 15:57:23 UTC  APPLY  places=10 changed=5 page_sha256=f532d38181513238f4014dbb1b456a98071f1754bc1d3b7899596ff1c2e81e6b answers_sha256=b81174cbcb7c7f885e6d19d431c54851ba2ea17e56eb98d0511b8138e5f87a92 unknown_commands=0
2026-12-03 15:57:24 UTC  DONE  all conditions hold
```
