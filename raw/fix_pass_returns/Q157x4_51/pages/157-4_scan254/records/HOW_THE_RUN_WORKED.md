# How the run worked: Q157x4_51_157-4_254

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_51_157-4_254

Page: cote 157-4, scan 254. Written by tools/done.py from out/progress.log, 2026-12-03 15:28:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:19:23 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=31
2026-12-03 15:20:33 UTC  CROP  P01 P01_c01.jpg scan_box=715,22,803,89 size=700x533
2026-12-03 15:20:33 UTC  CROP  P03 P03_c01.jpg scan_box=556,184,719,277 size=700x399
2026-12-03 15:20:33 UTC  CROP  P03 P03_c02.jpg scan_box=695,242,820,312 size=700x392
2026-12-03 15:20:34 UTC  CROP  P03 P03_c03.jpg scan_box=1050,226,1223,312 size=700x348
2026-12-03 15:20:34 UTC  CROP  P05 P05_c01.jpg scan_box=1359,760,1528,851 size=700x377
2026-12-03 15:20:34 UTC  CROP  P09 P09_c01.jpg scan_box=1251,1060,1535,1157 size=700x239
2026-12-03 15:20:35 UTC  CROP  P15 P15_c01.jpg scan_box=881,1376,1233,1459 size=700x165
2026-12-03 15:20:35 UTC  CROP  P17 P17_c01.jpg scan_box=1423,1525,1507,1635 size=535x700 on=G03
2026-12-03 15:20:35 UTC  CROP  P27 P27_c01.jpg scan_box=1337,2027,1433,2075 size=700x350
2026-12-03 15:20:36 UTC  CROP  P28 P28_c01.jpg scan_box=233,2192,553,2272 size=700x175
2026-12-03 15:20:36 UTC  CROP  P30 P30_c01.jpg scan_box=235,2264,432,2331 size=700x238
2026-12-03 15:22:48 UTC  READINGS  places=9 letters=9 seen_sha256=032a9470ae56eee5eb42babe0863913b764c89d35e84052ffe45be4fdc32a040
2026-12-03 15:24:43 UTC  CROP  X01 X01_c01.jpg scan_box=721,1676,825,1741 size=700x438 on=G04
2026-12-03 15:24:44 UTC  CROP  X02 X02_c01.jpg scan_box=1453,2003,1540,2072 size=700x555 on=G04
2026-12-03 15:27:57 UTC  APPLY-STOPPED  out/extra.tsv, row 2: that stretch lies inside a place of out/places.tsv; decide it in its row there.
2026-12-03 15:28:37 UTC  APPLY  places=9 changed=7 page_sha256=e21aed2ee64de4ec68eb1575bebab36f011beed3f2f1fe6fa5ca6c79cc57f1e1 answers_sha256=0f91bbeb35c245c54b7f0013112807e00d0ad573fedef628e9c040b40ee661ff unknown_commands=0
2026-12-03 15:28:37 UTC  DONE  all conditions hold
```
