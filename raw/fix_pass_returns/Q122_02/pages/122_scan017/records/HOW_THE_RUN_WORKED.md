# How the run worked: Q122_02_122_017

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q122_02_122_017

Page: cote 122, scan 17. Written by tools/done.py from out/progress.log, 2026-12-02 13:02:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 2 |
| PLAIN | 1 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 5 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:26:09 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=10
2026-12-02 12:29:04 UTC  CROP  P01 P01_c01.jpg scan_box=357,119,476,228 size=700x641
2026-12-02 12:29:05 UTC  CROP  P01 P01_c02.jpg scan_box=491,107,556,212 size=433x700
2026-12-02 12:29:05 UTC  CROP  P02 P02_c01.jpg scan_box=1105,103,1240,258 size=610x700 on=page.jpg
2026-12-02 12:29:05 UTC  CROP  P03 P03_c01.jpg scan_box=1180,118,1343,317 size=573x700 on=page.jpg
2026-12-02 12:29:05 UTC  CROP  P04 P04_c01.jpg scan_box=145,385,224,474 size=621x700
2026-12-02 12:29:05 UTC  CROP  P04 P04_c02.jpg scan_box=244,386,363,459 size=700x429
2026-12-02 12:29:06 UTC  CROP  P04 P04_c03.jpg scan_box=355,297,672,465 size=700x371
2026-12-02 12:29:06 UTC  CROP  P05 P05_c01.jpg scan_box=455,449,837,837 size=689x700
2026-12-02 12:29:06 UTC  CROP  P05 P05_c02.jpg scan_box=739,503,1118,834 size=700x611
2026-12-02 12:29:06 UTC  CROP  P06 P06_c01.jpg scan_box=98,831,227,967 size=664x700
2026-12-02 12:29:06 UTC  CROP  P07 P07_c01.jpg scan_box=96,954,417,1185 size=700x504
2026-12-02 12:29:06 UTC  CROP  P08 P08_c01.jpg scan_box=469,992,890,1313 size=700x534 on=G02
2026-12-02 12:29:07 UTC  CROP  P08 P08_c02.jpg scan_box=817,972,1127,1292 size=678x700 on=G02
2026-12-02 12:29:07 UTC  CROP  P09 P09_c01.jpg scan_box=47,1283,299,1425 size=700x394 on=G03
2026-12-02 12:29:07 UTC  CROP  P09 P09_c02.jpg scan_box=305,1339,459,1409 size=700x318 on=G03
2026-12-02 12:29:07 UTC  CROP  P09 P09_c03.jpg scan_box=274,1516,575,1638 size=700x284 on=G03
2026-12-02 12:29:07 UTC  CROP  P10 P10_c01.jpg scan_box=599,1655,780,1742 size=700x336
2026-12-02 12:29:08 UTC  CROP  P10 P10_c02.jpg scan_box=472,1741,610,1815 size=700x375
2026-12-02 12:29:08 UTC  CROP  P11 P11_c01.jpg scan_box=1312,449,1632,558 size=700x238 on=G02
2026-12-02 12:29:08 UTC  CROP  P15 P15_c01.jpg scan_box=1286,1179,1676,1508 size=700x591 on=G03
2026-12-02 12:30:30 UTC  CROP  P17 P17_c01.jpg scan_box=1344,1722,1733,1862 size=700x252 on=G04
2026-12-02 12:30:30 UTC  CROP  P18 P18_c01.jpg scan_box=1319,1864,1714,1980 size=700x206 on=G04
2026-12-02 12:31:45 UTC  READINGS  places=14 letters=28 seen_sha256=5057b828f822060131dfc43e84351c03f1da34c5311f90e59f0e03663ba46468
2026-12-02 12:36:48 UTC  APPLY  places=14 changed=8 page_sha256=8dddc85af0e553078ffd4054a599f8782adb30aca5df4bc87ebe23ad5050e97c answers_sha256=cb44aaa58a5488c994b9bbb8164a6fd0c6f4fecab47d2d45b59b189107658661 unknown_commands=0
2026-12-02 12:36:48 UTC  DONE  all conditions hold
2026-12-02 13:02:05 UTC  DONE  all conditions hold
```
