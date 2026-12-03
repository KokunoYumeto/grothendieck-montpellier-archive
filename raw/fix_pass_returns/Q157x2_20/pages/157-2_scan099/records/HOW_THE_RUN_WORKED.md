# How the run worked: Q157x2_20_157-2_099

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_20_157-2_099

Page: cote 157-2, scan 99. Written by tools/done.py from out/progress.log, 2026-12-03 15:32:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| mine | 13 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SKELETON | 7 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 13 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:22:48 UTC  PLACES  places=22 pictures=7 his=0 placed_by_map=30
2026-12-03 15:24:35 UTC  CROP  P01 P01_c01.jpg scan_box=367,164,616,239 size=700x211
2026-12-03 15:24:36 UTC  CROP  P01 P01_c02.jpg scan_box=661,160,1075,236 size=700x129
2026-12-03 15:24:36 UTC  CROP  P03 P03_c01.jpg scan_box=1428,230,1584,289 size=700x265
2026-12-03 15:24:37 UTC  CROP  P05 P05_c01.jpg scan_box=752,388,1326,452 size=700x78
2026-12-03 15:24:38 UTC  CROP  P06 P06_c01.jpg scan_box=800,462,1026,534 size=700x223 on=G02
2026-12-03 15:24:38 UTC  CROP  P09 P09_c01.jpg scan_box=1459,736,1581,795 size=700x339
2026-12-03 15:24:39 UTC  CROP  P11 P11_c01.jpg scan_box=1247,955,1483,1005 size=700x148
2026-12-03 15:24:39 UTC  CROP  P13 P13_c01.jpg scan_box=512,1083,812,1172 size=700x208
2026-12-03 15:24:40 UTC  CROP  P14 P14_c01.jpg scan_box=1320,1113,1483,1191 size=700x335
2026-12-03 15:24:40 UTC  CROP  P15 P15_c01.jpg scan_box=1313,1290,1504,1347 size=700x209
2026-12-03 15:24:41 UTC  CROP  P17 P17_c01.jpg scan_box=204,1576,516,1700 size=700x278
2026-12-03 15:24:42 UTC  CROP  P19 P19_c01.jpg scan_box=840,1647,961,1730 size=700x480
2026-12-03 15:24:42 UTC  CROP  P20 P20_c01.jpg scan_box=1200,1650,1303,1705 size=700x374
2026-12-03 15:24:43 UTC  CROP  P21 P21_c01.jpg scan_box=1374,1618,1565,1689 size=700x260
2026-12-03 15:24:44 UTC  CROP  P22 P22_c01.jpg scan_box=705,1739,914,1812 size=700x244
2026-12-03 15:24:44 UTC  CROP  P23 P23_c01.jpg scan_box=1490,1803,1622,1870 size=700x355
2026-12-03 15:24:45 UTC  CROP  P24 P24_c01.jpg scan_box=949,1923,1045,1985 size=700x452 on=G05
2026-12-03 15:24:46 UTC  CROP  P26 P26_c01.jpg scan_box=1180,2054,1398,2124 size=700x225
2026-12-03 15:24:46 UTC  CROP  P27 P27_c01.jpg scan_box=285,2277,575,2342 size=700x157
2026-12-03 15:24:47 UTC  CROP  P29 P29_c01.jpg scan_box=451,2221,1205,2338 size=700x109
2026-12-03 15:24:47 UTC  CROP  P31 P31_c01.jpg scan_box=27,266,186,449 size=608x700 on=G01
2026-12-03 15:24:48 UTC  CROP  P32 P32_c01.jpg scan_box=39,620,429,957 size=700x605 on=M01
2026-12-03 15:24:49 UTC  CROP  P33 P33_c01.jpg scan_box=20,1853,448,2350 size=603x700 on=page.jpg
2026-12-03 15:24:50 UTC  CROP  P33 P33_c02.jpg scan_box=276,1697,736,2162 size=692x700 on=page.jpg
2026-12-03 15:26:33 UTC  CROP  P29 P29_c02.jpg scan_box=815,2221,1198,2276 size=700x101
2026-12-03 15:27:56 UTC  READINGS  places=22 letters=22 seen_sha256=e13801115d180fe76c462befaab22be49f656571a6ac5ce2d0492e2d69ef3587
2026-12-03 15:30:32 UTC  CROP  X01 X01_c01.jpg scan_box=747,2260,858,2341 size=700x511 on=G05
2026-12-03 15:32:36 UTC  APPLY  places=22 changed=15 page_sha256=2014be7555995390e46a52550fe8f313b831a782193879d745fcdb0bf74b41d7 answers_sha256=7c629d2cd844dcc28e6023e7fc27e24ada382d35169176e0b82a290ae0e8b77b unknown_commands=0
2026-12-03 15:32:36 UTC  DONE  all conditions hold
```
