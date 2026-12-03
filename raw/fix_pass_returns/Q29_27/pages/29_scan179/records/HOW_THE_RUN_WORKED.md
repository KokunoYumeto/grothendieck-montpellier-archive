# How the run worked: Q29_27_29_179

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_27_29_179

Page: cote 29, scan 179. Written by tools/done.py from out/progress.log, 2026-12-03 14:13:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 30 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

30 places listed.

| by choice | places |
|---|---|
| a letter | 20 |
| mine | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 7 |
| SKELETON | 7 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 26 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 16 |
| kept, without a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:06:00 UTC  PLACES  places=30 pictures=5 his=0 placed_by_map=40
2026-12-03 14:08:12 UTC  CROP  P01 P01_c01.jpg scan_box=503,125,563,179 size=700x630
2026-12-03 14:08:12 UTC  CROP  P04 P04_c01.jpg scan_box=845,248,1122,315 size=700x169
2026-12-03 14:08:12 UTC  CROP  P06 P06_c01.jpg scan_box=1125,341,1593,414 size=700x109
2026-12-03 14:08:13 UTC  CROP  P08 P08_c01.jpg scan_box=1244,488,1580,545 size=700x119
2026-12-03 14:08:13 UTC  CROP  P10 P10_c01.jpg scan_box=710,705,967,770 size=700x177
2026-12-03 14:08:13 UTC  CROP  P11 P11_c01.jpg scan_box=290,812,452,866 size=700x233
2026-12-03 14:08:13 UTC  CROP  P13 P13_c01.jpg scan_box=1444,865,1572,932 size=700x366
2026-12-03 14:08:13 UTC  CROP  P14 P14_c01.jpg scan_box=1164,811,1609,878 size=700x105
2026-12-03 14:08:14 UTC  CROP  P17 P17_c01.jpg scan_box=1529,943,1671,1021 size=700x385
2026-12-03 14:08:14 UTC  CROP  P20 P20_c01.jpg scan_box=695,1221,970,1325 size=700x265
2026-12-03 14:08:14 UTC  CROP  P21 P21_c01.jpg scan_box=1143,1235,1222,1300 size=700x576
2026-12-03 14:08:14 UTC  CROP  P22 P22_c01.jpg scan_box=322,1351,513,1423 size=700x264
2026-12-03 14:08:14 UTC  CROP  P24 P24_c01.jpg scan_box=864,1325,1554,1415 size=700x91
2026-12-03 14:08:14 UTC  CROP  P25 P25_c01.jpg scan_box=910,1418,998,1486 size=700x541
2026-12-03 14:08:15 UTC  CROP  P26 P26_c01.jpg scan_box=1387,1413,1620,1474 size=700x183
2026-12-03 14:08:15 UTC  CROP  P29 P29_c01.jpg scan_box=444,1696,518,1755 size=700x558
2026-12-03 14:08:15 UTC  CROP  P30 P30_c01.jpg scan_box=1121,1757,1382,1847 size=700x241
2026-12-03 14:08:15 UTC  CROP  P31 P31_c01.jpg scan_box=874,1845,1005,1918 size=700x390
2026-12-03 14:08:15 UTC  CROP  P33 P33_c01.jpg scan_box=805,1906,1040,2010 size=700x310
2026-12-03 14:08:15 UTC  CROP  P34 P34_c01.jpg scan_box=749,2019,826,2067 size=700x436
2026-12-03 14:08:16 UTC  CROP  P35 P35_c01.jpg scan_box=853,2001,922,2055 size=700x548
2026-12-03 14:08:16 UTC  CROP  P36 P36_c01.jpg scan_box=1036,1983,1363,2049 size=700x141
2026-12-03 14:08:16 UTC  CROP  P38 P38_c01.jpg scan_box=762,2059,913,2115 size=700x260
2026-12-03 14:08:16 UTC  CROP  P40 P40_c01.jpg scan_box=1517,2041,1644,2105 size=700x353
2026-12-03 14:09:12 UTC  READINGS  places=30 letters=60 seen_sha256=c25ad9d0941dd64a199763081f022d38c9f39f6ce0f4d7ef39aaa90df3918333
2026-12-03 14:10:46 UTC  CROP  P34 P34_c02.jpg scan_box=592,2003,834,2066 size=700x182
2026-12-03 14:10:46 UTC  CROP  X01 X01_c01.jpg scan_box=379,2079,570,2141 size=700x227 on=G05
2026-12-03 14:11:56 UTC  CROP  X02 X02_c01.jpg scan_box=1158,811,1603,936 size=700x197 on=G02
2026-12-03 14:13:42 UTC  APPLY  places=30 changed=10 page_sha256=0172b23ca29feb234264687c81b117ba4036b884590850fadead9bb17a824b4b answers_sha256=6f4e64d519859fec74b6f86df87331f342733e5f4d16d7c12216aebb47da6cfd unknown_commands=0
2026-12-03 14:13:42 UTC  DONE  all conditions hold
```
