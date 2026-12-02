# How the run worked: Q158_01_158_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q158_01_158_005

Page: cote 158, scan 5. Written by tools/done.py from out/progress.log, 2026-12-02 13:34:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:13:39 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=9
2026-12-02 13:15:01 UTC  CROP  P01 P01_c01.jpg scan_box=245,321,416,455 size=700x549
2026-12-02 13:15:01 UTC  CROP  P01 P01_c02.jpg scan_box=514,315,728,435 size=700x393
2026-12-02 13:15:02 UTC  CROP  P03 P03_c01.jpg scan_box=1455,367,1684,598 size=694x700
2026-12-02 13:15:02 UTC  CROP  P04 P04_c01.jpg scan_box=591,507,778,667 size=700x599
2026-12-02 13:15:02 UTC  CROP  P04 P04_c02.jpg scan_box=284,817,520,980 size=700x483
2026-12-02 13:15:03 UTC  CROP  P04 P04_c03.jpg scan_box=879,682,1013,782 size=700x522
2026-12-02 13:15:04 UTC  CROP  P05 P05_c01.jpg scan_box=651,1060,874,1160 size=700x314
2026-12-02 13:15:04 UTC  CROP  P05 P05_c02.jpg scan_box=1053,1106,1200,1223 size=700x557
2026-12-02 13:15:04 UTC  CROP  P06 P06_c01.jpg scan_box=986,1314,1398,1474 size=700x272 on=G03
2026-12-02 13:15:05 UTC  CROP  P07 P07_c01.jpg scan_box=334,1597,607,1760 size=700x418
2026-12-02 13:15:05 UTC  CROP  P07 P07_c02.jpg scan_box=362,1416,655,1574 size=700x377
2026-12-02 13:15:06 UTC  CROP  P08 P08_c01.jpg scan_box=405,2107,566,2246 size=700x604
2026-12-02 13:15:06 UTC  CROP  P09 P09_c01.jpg scan_box=1453,2019,1664,2265 size=600x700
2026-12-02 13:16:49 UTC  READINGS  places=9 letters=18 seen_sha256=36a32a129ede6568d0fc9561f84da94ccdadb90284fe9f6f8991c74c89fb1b9b
2026-12-02 13:18:08 UTC  CROP  P02 P02_c01.jpg scan_box=1198,274,1434,408 size=700x397
2026-12-02 13:19:17 UTC  APPLY  places=9 changed=7 page_sha256=009461ebf140fb188ba125042b6936fc4d621659d4ae3d1d5b13d28afdb681eb answers_sha256=23c039e83f8951798799b426ed065014fc20e744ea00f9e34f35c919da59e2ca unknown_commands=0
2026-12-02 13:19:17 UTC  DONE  all conditions hold
2026-12-02 13:34:40 UTC  DONE  all conditions hold
```
