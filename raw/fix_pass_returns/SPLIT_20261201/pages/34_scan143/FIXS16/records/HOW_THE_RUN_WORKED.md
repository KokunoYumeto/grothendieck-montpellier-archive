# How the run worked: FIXS16_34_143

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run FIXS16_34_143

Page: cote 34, scan 143. Written by tools/done.py from out/progress.log, 2026-12-01 15:26:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 5 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 4 |
| PLAIN | 1 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 11 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:20:50 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=14
2026-12-01 15:21:22 UTC  CROP  P02 P02_c01.jpg scan_box=1297,137,1406,196 size=700x379
2026-12-01 15:21:23 UTC  CROP  P06 P06_c01.jpg scan_box=1161,486,1265,561 size=700x505
2026-12-01 15:21:25 UTC  CROP  P07 P07_c01.jpg scan_box=514,575,678,658 size=700x354
2026-12-01 15:21:26 UTC  CROP  P08 P08_c01.jpg scan_box=792,557,1018,678 size=700x375
2026-12-01 15:21:27 UTC  CROP  P09 P09_c01.jpg scan_box=271,691,371,774 size=700x581
2026-12-01 15:21:27 UTC  CROP  P10 P10_c01.jpg scan_box=1495,687,1594,761 size=700x523
2026-12-01 15:21:28 UTC  CROP  P11 P11_c01.jpg scan_box=279,875,512,968 size=700x279
2026-12-01 15:21:29 UTC  CROP  P12 P12_c01.jpg scan_box=899,872,1273,949 size=700x144
2026-12-01 15:21:31 UTC  CROP  P14 P14_c01.jpg scan_box=1030,981,1146,1042 size=700x368
2026-12-01 15:21:32 UTC  CROP  P15 P15_c01.jpg scan_box=1141,973,1258,1036 size=700x377
2026-12-01 15:21:35 UTC  CROP  P18 P18_c01.jpg scan_box=1161,1072,1336,1153 size=700x324
2026-12-01 15:21:36 UTC  CROP  P19 P19_c01.jpg scan_box=791,1150,1064,1231 size=700x208
2026-12-01 15:21:37 UTC  CROP  P22 P22_c01.jpg scan_box=494,1509,851,1599 size=700x176
2026-12-01 15:21:38 UTC  CROP  P23 P23_c01.jpg scan_box=1278,1575,1567,1658 size=700x201
2026-12-01 15:22:08 UTC  READINGS  places=14 letters=23 seen_sha256=c866b4a577e3c2d06000107de8e9bbecacfbe729003a4260c80a77dd1db94875
2026-12-01 15:22:29 UTC  CROP  P02 P02_c02.jpg scan_box=260,146,354,214 size=700x506
2026-12-01 15:22:30 UTC  CROP  P02 P02_c03.jpg scan_box=1489,1507,1601,1568 size=700x381 on=G04
2026-12-01 15:22:30 UTC  CROP  P10 P10_c02.jpg scan_box=1109,778,1208,850 size=700x509
2026-12-01 15:22:45 UTC  CROP  P18 P18_c02.jpg scan_box=1263,1068,1433,1137 size=700x284
2026-12-01 15:23:19 UTC  APPLY  places=14 changed=5 page_sha256=75a110bd255ff4861e291d86240cdbe44b763428badf03cd58ba988c9071099f answers_sha256=06e34f7337b7935ff868afc3374f5dbd1e70a93197b07902cf7dd716f5e141ee unknown_commands=0
2026-12-01 15:23:21 UTC  DONE  all conditions hold
2026-12-01 15:23:51 UTC  DONE  all conditions hold
2026-12-01 15:25:56 UTC  READINGS  places=14 letters=23 seen_sha256=adea2fba9bb604e99a0a07af34fbb5482d950be88eacee57d368aa97b755bf44
2026-12-01 15:25:56 UTC  APPLY  places=14 changed=5 page_sha256=75a110bd255ff4861e291d86240cdbe44b763428badf03cd58ba988c9071099f answers_sha256=06e34f7337b7935ff868afc3374f5dbd1e70a93197b07902cf7dd716f5e141ee unknown_commands=0
2026-12-01 15:26:11 UTC  DONE  all conditions hold
```
