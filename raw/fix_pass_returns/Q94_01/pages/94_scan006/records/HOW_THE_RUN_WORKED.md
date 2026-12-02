# How the run worked: Q94_01_94_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q94_01_94_006

Page: cote 94, scan 6. Written by tools/done.py from out/progress.log, 2026-12-02 12:06:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 1 |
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
| INK | 5 |
| PAGE | 2 |
| SKELETON | 3 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 10 |
| low | 4 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:37:32 UTC  PLACES  places=18 pictures=6 his=0 placed_by_map=31
2026-12-02 11:39:16 UTC  CROP  P01 P01_c01.jpg scan_box=1371,18,1675,122 size=700x239
2026-12-02 11:39:16 UTC  CROP  P02 P02_c01.jpg scan_box=1099,110,1594,189 size=700x112
2026-12-02 11:39:17 UTC  CROP  P03 P03_c01.jpg scan_box=1204,170,1400,237 size=700x239
2026-12-02 11:39:17 UTC  CROP  P06 P06_c01.jpg scan_box=867,304,1396,398 size=700x124
2026-12-02 11:39:17 UTC  CROP  P07 P07_c01.jpg scan_box=459,393,541,471 size=700x666
2026-12-02 11:39:17 UTC  CROP  P08 P08_c01.jpg scan_box=694,381,784,458 size=700x599
2026-12-02 11:39:18 UTC  CROP  P12 P12_c01.jpg scan_box=230,818,487,936 size=700x321
2026-12-02 11:39:18 UTC  CROP  P14 P14_c01.jpg scan_box=258,1119,695,1219 size=700x160 on=G04
2026-12-02 11:39:18 UTC  CROP  P15 P15_c01.jpg scan_box=429,1207,666,1276 size=700x204 on=G04
2026-12-02 11:39:19 UTC  CROP  P16 P16_c01.jpg scan_box=1320,1316,1421,1416 size=700x693
2026-12-02 11:39:19 UTC  CROP  P17 P17_c01.jpg scan_box=1070,1396,1248,1486 size=700x354
2026-12-02 11:39:19 UTC  CROP  P18 P18_c01.jpg scan_box=787,1452,1064,1537 size=700x215 on=G05
2026-12-02 11:39:19 UTC  CROP  P20 P20_c01.jpg scan_box=1455,1458,1661,1531 size=700x248 on=G05
2026-12-02 11:39:19 UTC  CROP  P22 P22_c01.jpg scan_box=952,1593,1059,1665 size=700x471 on=G05
2026-12-02 11:39:20 UTC  CROP  P23 P23_c01.jpg scan_box=1150,1593,1244,1686 size=700x693 on=G05
2026-12-02 11:39:20 UTC  CROP  P25 P25_c01.jpg scan_box=1436,870,1618,979 size=700x419 on=G03
2026-12-02 11:39:20 UTC  CROP  P25 P25_c02.jpg scan_box=683,1060,806,1141 size=700x461 on=G04
2026-12-02 11:39:20 UTC  CROP  P25 P25_c03.jpg scan_box=1421,1075,1490,1137 size=700x629 on=G04
2026-12-02 11:39:21 UTC  CROP  P26 P26_c01.jpg scan_box=1387,1876,1656,1949 size=700x190
2026-12-02 11:39:21 UTC  CROP  P31 P31_c01.jpg scan_box=1246,2028,1429,2101 size=700x279
2026-12-02 11:40:47 UTC  READINGS  places=18 letters=35 seen_sha256=779c3d048752abb768e979f974b74f155021b9b4a8c39bfb6bba7652ee646907
2026-12-02 11:42:14 UTC  CROP  X01 X01_c01.jpg scan_box=496,327,573,385 size=700x527 on=G01
2026-12-02 11:45:30 UTC  APPLY  places=18 changed=7 page_sha256=502824f6f57abe66dd96b58b6158ad4af86c4affe8370238fca7b0243f97c8c2 answers_sha256=e09716512084722601dda69348aaf8c6f3c752c58c0bd6260e34aae545d060bd unknown_commands=0
2026-12-02 11:45:30 UTC  DONE  all conditions hold
2026-12-02 12:03:14 UTC  DONE  all conditions hold
2026-12-02 12:06:59 UTC  DONE  all conditions hold
```
