# How the run worked: Q157x3_33_157-3_163

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_33_157-3_163

Page: cote 157-3, scan 163. Written by tools/done.py from out/progress.log, 2026-12-03 15:31:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| mine | 11 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| PLAIN | 1 |
| SKELETON | 5 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 11 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| changed, without a close-up | 2 |
| kept, on a close-up | 2 |

Changed without a close-up: P01 (none (G01 x1.00)), P04 (none (G02 x0.74)).

## The log

```
2026-12-03 15:26:32 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=33
2026-12-03 15:27:56 UTC  CROP  P02 P02_c01.jpg scan_box=956,227,1254,340 size=700x265
2026-12-03 15:27:57 UTC  CROP  P03 P03_c01.jpg scan_box=936,347,1327,446 size=700x177
2026-12-03 15:27:57 UTC  CROP  P05 P05_c01.jpg scan_box=399,480,473,574 size=551x700
2026-12-03 15:27:57 UTC  CROP  P06 P06_c01.jpg scan_box=533,469,847,558 size=700x198
2026-12-03 15:27:57 UTC  CROP  P09 P09_c01.jpg scan_box=1330,713,1436,791 size=700x515
2026-12-03 15:27:58 UTC  CROP  P12 P12_c01.jpg scan_box=1210,751,1657,848 size=700x152 on=G02
2026-12-03 15:27:58 UTC  CROP  P14 P14_c01.jpg scan_box=441,968,810,1059 size=700x173
2026-12-03 15:27:58 UTC  CROP  P17 P17_c01.jpg scan_box=617,1207,837,1313 size=700x337 on=G04
2026-12-03 15:27:58 UTC  CROP  P17 P17_c02.jpg scan_box=862,1174,1141,1308 size=700x336 on=G04
2026-12-03 15:27:59 UTC  CROP  P17 P17_c03.jpg scan_box=1303,1171,1612,1284 size=700x256 on=G04
2026-12-03 15:27:59 UTC  CROP  P23 P23_c01.jpg scan_box=391,1754,489,1840 size=700x614
2026-12-03 15:27:59 UTC  CROP  P25 P25_c01.jpg scan_box=558,1923,718,2007 size=700x368
2026-12-03 15:27:59 UTC  CROP  P26 P26_c01.jpg scan_box=1210,1891,1461,1974 size=700x231
2026-12-03 15:28:00 UTC  CROP  P28 P28_c01.jpg scan_box=1062,1970,1244,2088 size=700x454
2026-12-03 15:28:00 UTC  CROP  P32 P32_c01.jpg scan_box=381,2266,557,2342 size=700x302
2026-12-03 15:29:49 UTC  READINGS  places=15 letters=15 seen_sha256=e28b2de21f07b668c3a35eb009a478464285515439cf4924f4ec6e0812fb715e
2026-12-03 15:30:42 UTC  CROP  X01 X01_c01.jpg scan_box=1169,1489,1387,1566 size=700x247 on=G04
2026-12-03 15:30:42 UTC  CROP  X02 X02_c01.jpg scan_box=288,2217,482,2275 size=700x209 on=G05
2026-12-03 15:31:31 UTC  APPLY  places=15 changed=15 page_sha256=83b8c30fc8f51870024e5d2c3e056ee735f4dec8fdcf47cd0cd7a91157f6456c answers_sha256=46efa494f5a040cc2879db2124c8e0a1552ee92b9e23607a4bef13217e6f92a2 unknown_commands=0
2026-12-03 15:31:31 UTC  DONE  all conditions hold
```
