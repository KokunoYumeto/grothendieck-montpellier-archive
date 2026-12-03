# How the run worked: Q157x5a_06_157-5_555

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_06_157-5_555

Page: cote 157-5, scan 555. Written by tools/done.py from out/progress.log, 2026-12-03 15:29:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 4 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:24:40 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=15
2026-12-03 15:25:44 UTC  CROP  P01 P01_c01.jpg scan_box=834,105,951,185 size=700x479
2026-12-03 15:25:44 UTC  CROP  P02 P02_c01.jpg scan_box=605,197,809,287 size=700x309
2026-12-03 15:25:45 UTC  CROP  P04 P04_c01.jpg scan_box=1380,1050,1535,1137 size=700x393
2026-12-03 15:25:45 UTC  CROP  P07 P07_c01.jpg scan_box=238,1794,488,1939 size=700x406 on=G03
2026-12-03 15:25:45 UTC  CROP  P08 P08_c01.jpg scan_box=1134,1695,1481,1850 size=700x313 on=G03
2026-12-03 15:25:46 UTC  CROP  P10 P10_c01.jpg scan_box=707,2038,941,2155 size=700x350 on=G03
2026-12-03 15:25:46 UTC  CROP  P15 P15_c01.jpg scan_box=1279,2239,1614,2321 size=700x171
2026-12-03 15:25:46 UTC  CROP  P16 P16_c01.jpg scan_box=25,1227,485,1684 size=700x695
2026-12-03 15:25:47 UTC  CROP  P17 P17_c01.jpg scan_box=15,1622,231,2209 size=258x700 on=page.jpg
2026-12-03 15:25:47 UTC  CROP  P18 P18_c01.jpg scan_box=11,2080,411,2352 size=700x476 on=page.jpg
2026-12-03 15:27:12 UTC  CROP  X01 X01_c01.jpg scan_box=1499,1219,1668,1342 size=700x509 on=G02
2026-12-03 15:27:43 UTC  READINGS  places=10 letters=10 seen_sha256=7aa224a1ca3bda36a8e1360a6b9dd25bd56592589281db6f52ea256e84e66ddf
2026-12-03 15:28:44 UTC  CROP  P04 P04_c02.jpg scan_box=190,1294,494,1411 size=700x269 on=M01
2026-12-03 15:29:54 UTC  APPLY  places=10 changed=7 page_sha256=e4e63a1a23909256e9a21f4103e97da7f93fc520c628e3ae9ec6d85f1489e7ec answers_sha256=56c8b1ab4506fc0431b209f564a6b911fe7ec0150e4b560ba0c5e4536846d8ef unknown_commands=0
2026-12-03 15:29:54 UTC  DONE  all conditions hold
```
