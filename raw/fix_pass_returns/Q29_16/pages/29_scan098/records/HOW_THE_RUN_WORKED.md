# How the run worked: Q29_16_29_098

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_16_29_098

Page: cote 29, scan 98. Written by tools/done.py from out/progress.log, 2026-12-03 20:55:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 14 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:40:34 UTC  PLACES  places=18 pictures=4 his=14 placed_by_map=27
2026-12-03 20:40:53 UTC  CROP  P01 P01_c01.jpg scan_box=334,27,730,153 size=700x223
2026-12-03 20:40:53 UTC  CROP  P04 P04_c01.jpg scan_box=257,138,720,285 size=700x222
2026-12-03 20:40:53 UTC  CROP  P05 P05_c01.jpg scan_box=753,180,1202,276 size=700x150
2026-12-03 20:40:53 UTC  CROP  P07 P07_c01.jpg scan_box=462,289,677,394 size=700x342
2026-12-03 20:40:53 UTC  CROP  P08 P08_c01.jpg scan_box=1497,391,1673,503 size=700x445
2026-12-03 20:40:53 UTC  CROP  P08 P08_c02.jpg scan_box=1377,352,1681,441 size=700x205 on=page.jpg
2026-12-03 20:40:54 UTC  CROP  P09 P09_c01.jpg scan_box=304,640,672,762 size=700x232
2026-12-03 20:40:54 UTC  CROP  P09 P09_c02.jpg scan_box=931,525,1623,658 size=700x135
2026-12-03 20:40:54 UTC  CROP  P12 P12_c01.jpg scan_box=334,759,490,882 size=700x552
2026-12-03 20:40:54 UTC  CROP  P13 P13_c01.jpg scan_box=536,755,922,882 size=700x230
2026-12-03 20:40:54 UTC  CROP  P13 P13_c02.jpg scan_box=920,763,1428,877 size=700x157
2026-12-03 20:40:54 UTC  CROP  P14 P14_c01.jpg scan_box=339,883,706,986 size=700x196
2026-12-03 20:41:04 UTC  CROP  P17 P17_c01.jpg scan_box=354,1096,742,1196 size=700x180
2026-12-03 20:41:04 UTC  CROP  P18 P18_c01.jpg scan_box=454,1171,845,1295 size=700x222
2026-12-03 20:41:04 UTC  CROP  P19 P19_c01.jpg scan_box=1081,1192,1483,1310 size=700x205
2026-12-03 20:41:04 UTC  CROP  P20 P20_c01.jpg scan_box=1462,1195,1655,1285 size=700x326
2026-12-03 20:41:04 UTC  CROP  P21 P21_c01.jpg scan_box=1310,1301,1410,1389 size=700x616
2026-12-03 20:41:05 UTC  CROP  P22 P22_c01.jpg scan_box=367,1431,590,1549 size=700x370
2026-12-03 20:41:05 UTC  CROP  P23 P23_c01.jpg scan_box=1420,1384,1678,1484 size=700x271
2026-12-03 20:41:05 UTC  CROP  P26 P26_c01.jpg scan_box=1187,1767,1381,1892 size=700x451
2026-12-03 20:41:05 UTC  CROP  P28 P28_c01.jpg scan_box=161,1292,303,1485 size=515x700
2026-12-03 20:41:11 UTC  CROP  P30 P30_c01.jpg scan_box=372,1914,568,2052 size=700x493
2026-12-03 20:41:26 UTC  READINGS  places=18 letters=35 seen_sha256=732be3967a436c357e2223fa98842e41fe298c55596bf1892698a7908ceb84b0
2026-12-03 20:42:01 UTC  APPLY  places=18 changed=8 page_sha256=e4b24a544d5870542884ef0ec09ffc274a3e1cc03051b5044d244e7ebc603e74 answers_sha256=161d058abed02981f00e10aa42e2cd3b53a1d952739b835072cdcf7f2e0916c2 unknown_commands=0
2026-12-03 20:42:01 UTC  DONE  all conditions hold
2026-12-03 20:55:56 UTC  DONE  all conditions hold
```
