# How the run worked: Q93_03_93_152

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_03_93_152

Page: cote 93, scan 152. Written by tools/done.py from out/progress.log, 2026-12-02 12:57:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:45:44 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=13
2026-12-02 12:47:42 UTC  CROP  P02 P02_c01.jpg scan_box=1053,322,1185,405 size=700x440
2026-12-02 12:47:42 UTC  CROP  P03 P03_c01.jpg scan_box=330,391,709,517 size=700x233
2026-12-02 12:47:42 UTC  CROP  P05 P05_c01.jpg scan_box=356,579,825,658 size=700x118
2026-12-02 12:47:42 UTC  CROP  P06 P06_c01.jpg scan_box=370,762,500,845 size=700x447
2026-12-02 12:47:43 UTC  CROP  P06 P06_c02.jpg scan_box=667,740,795,842 size=700x558
2026-12-02 12:47:43 UTC  CROP  P08 P08_c01.jpg scan_box=680,1130,1190,1236 size=700x145
2026-12-02 12:47:43 UTC  CROP  P09 P09_c01.jpg scan_box=740,1299,1091,1432 size=700x265
2026-12-02 12:47:44 UTC  CROP  P09 P09_c02.jpg scan_box=1093,1287,1486,1440 size=700x273
2026-12-02 12:47:44 UTC  CROP  P10 P10_c01.jpg scan_box=690,1511,793,1619 size=668x700
2026-12-02 12:47:44 UTC  CROP  P11 P11_c01.jpg scan_box=667,1699,1246,1816 size=700x141
2026-12-02 12:47:44 UTC  CROP  P13 P13_c01.jpg scan_box=646,1956,905,2063 size=700x289
2026-12-02 12:47:45 UTC  CROP  P13 P13_c02.jpg scan_box=1122,1916,1497,2121 size=700x383
2026-12-02 12:47:45 UTC  CROP  P14 P14_c01.jpg scan_box=23,1150,379,1385 size=700x462
2026-12-02 12:47:45 UTC  CROP  P14 P14_c02.jpg scan_box=24,1313,364,1550 size=700x488
2026-12-02 12:47:46 UTC  CROP  P14 P14_c03.jpg scan_box=26,1561,373,1803 size=700x488
2026-12-02 12:49:01 UTC  CROP  P14 P14_c04.jpg scan_box=282,1299,356,1382 size=624x700
2026-12-02 12:49:30 UTC  READINGS  places=10 letters=20 seen_sha256=f93ee58df84fc31906ac13925fc7462f965b2cad01d7b8b0d4e15e4cafaaeb83
2026-12-02 12:51:57 UTC  CROP  X01 X01_c01.jpg scan_box=660,1849,791,1945 size=700x513 on=G04
2026-12-02 12:53:47 UTC  APPLY  places=10 changed=4 page_sha256=65870773a4426c5c91c6f36187e0dca7aa0c62a014346c93219b85df6cd8688f answers_sha256=172ce4ab0dd5468cc5a026b07ab3ff9c2b47d1c98466fa911459ab06634ff5e3 unknown_commands=0
2026-12-02 12:53:47 UTC  DONE  all conditions hold
2026-12-02 12:57:55 UTC  DONE  all conditions hold
```
