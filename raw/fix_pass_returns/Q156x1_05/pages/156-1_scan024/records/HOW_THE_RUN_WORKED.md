# How the run worked: Q156x1_05_156-1_024

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x1_05_156-1_024

Page: cote 156-1, scan 24. Written by tools/done.py from out/progress.log, 2026-12-03 19:39:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 7 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 14 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 19:33:20 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=23
2026-12-03 19:35:09 UTC  CROP  P01 P01_c01.jpg scan_box=486,109,648,198 size=700x385
2026-12-03 19:35:09 UTC  CROP  P02 P02_c01.jpg scan_box=926,359,1305,464 size=700x194
2026-12-03 19:35:09 UTC  CROP  P02 P02_c02.jpg scan_box=1213,278,1580,372 size=700x179
2026-12-03 19:35:09 UTC  CROP  P03 P03_c01.jpg scan_box=1354,369,1486,455 size=700x456
2026-12-03 19:35:10 UTC  CROP  P04 P04_c01.jpg scan_box=365,609,417,684 size=485x700
2026-12-03 19:35:10 UTC  CROP  P04 P04_c02.jpg scan_box=637,1803,683,1864 size=528x700 on=G04
2026-12-03 19:35:10 UTC  CROP  P06 P06_c01.jpg scan_box=872,798,1106,904 size=700x317
2026-12-03 19:35:10 UTC  CROP  P07 P07_c01.jpg scan_box=1123,887,1463,1048 size=700x331
2026-12-03 19:35:10 UTC  CROP  P08 P08_c01.jpg scan_box=247,1078,472,1189 size=700x345
2026-12-03 19:35:10 UTC  CROP  P09 P09_c01.jpg scan_box=736,1196,792,1257 size=643x700
2026-12-03 19:35:10 UTC  CROP  P10 P10_c01.jpg scan_box=627,1580,866,1660 size=700x234
2026-12-03 19:35:11 UTC  CROP  P11 P11_c01.jpg scan_box=1343,1541,1528,1622 size=700x306
2026-12-03 19:35:11 UTC  CROP  P12 P12_c01.jpg scan_box=893,1792,1010,1858 size=700x395
2026-12-03 19:35:11 UTC  CROP  P14 P14_c01.jpg scan_box=1025,1858,1439,1996 size=700x233 on=G05
2026-12-03 19:35:11 UTC  CROP  P15 P15_c01.jpg scan_box=532,2018,655,2091 size=700x415
2026-12-03 19:35:11 UTC  CROP  P16 P16_c01.jpg scan_box=958,2001,1034,2070 size=700x636
2026-12-03 19:35:11 UTC  CROP  P18 P18_c01.jpg scan_box=1468,2075,1556,2147 size=700x573
2026-12-03 19:35:12 UTC  CROP  P20 P20_c01.jpg scan_box=894,2136,1136,2212 size=700x220
2026-12-03 19:35:12 UTC  CROP  P21 P21_c01.jpg scan_box=903,2169,1461,2238 size=700x87
2026-12-03 19:35:12 UTC  CROP  P22 P22_c01.jpg scan_box=1468,2153,1552,2227 size=700x617
2026-12-03 19:35:12 UTC  CROP  P23 P23_c01.jpg scan_box=1221,2227,1468,2302 size=700x213
2026-12-03 19:36:47 UTC  READINGS  places=19 letters=36 seen_sha256=63867afe7b14fd9a6a99d9b154fb3348fe7e27e6c7fe822abe06e34865043203
2026-12-03 19:38:14 UTC  CROP  X01 X01_c01.jpg scan_box=1340,293,1435,368 size=700x553 on=G02
2026-12-03 19:38:14 UTC  CROP  X02 X02_c01.jpg scan_box=672,1042,924,1175 size=700x369 on=G03
2026-12-03 19:38:14 UTC  CROP  X03 X03_c01.jpg scan_box=1388,1739,1615,1865 size=700x389 on=G04
2026-12-03 19:39:45 UTC  APPLY  places=19 changed=13 page_sha256=288d003aa76bf99600697d7611d1d14ae86a534af23c69e57e233cb4b0003701 answers_sha256=bcb40bd4b8175e9ebcef09e6f8c30d9fb711aaaa790e331dfc45eab78fd300de unknown_commands=0
2026-12-03 19:39:45 UTC  DONE  all conditions hold
```
