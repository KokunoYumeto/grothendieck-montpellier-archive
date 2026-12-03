# How the run worked: Q157x3_02_157-3_010

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_02_157-3_010

Page: cote 157-3, scan 10. Written by tools/done.py from out/progress.log, 2026-12-03 19:01:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:48:17 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=14
2026-12-03 18:49:42 UTC  CROP  P02 P02_c01.jpg scan_box=228,264,418,348 size=700x309
2026-12-03 18:49:42 UTC  CROP  P04 P04_c01.jpg scan_box=700,642,918,712 size=700x225
2026-12-03 18:49:42 UTC  CROP  P04 P04_c02.jpg scan_box=1037,612,1291,678 size=700x182
2026-12-03 18:49:42 UTC  CROP  P05 P05_c01.jpg scan_box=1063,663,1312,774 size=700x312
2026-12-03 18:49:42 UTC  CROP  P06 P06_c01.jpg scan_box=518,865,649,957 size=700x492
2026-12-03 18:49:43 UTC  CROP  P07 P07_c01.jpg scan_box=772,950,861,1022 size=700x566
2026-12-03 18:49:43 UTC  CROP  P08 P08_c01.jpg scan_box=982,1044,1388,1158 size=700x197
2026-12-03 18:49:43 UTC  CROP  P09 P09_c01.jpg scan_box=1088,1294,1462,1437 size=700x268
2026-12-03 18:49:43 UTC  CROP  P09 P09_c02.jpg scan_box=1109,1431,1507,1553 size=700x215
2026-12-03 18:49:43 UTC  CROP  P10 P10_c01.jpg scan_box=1119,1542,1293,1656 size=700x459
2026-12-03 18:49:43 UTC  CROP  P12 P12_c01.jpg scan_box=463,1799,625,1897 size=700x423
2026-12-03 18:49:44 UTC  CROP  P14 P14_c01.jpg scan_box=1188,1944,1606,2050 size=700x178
2026-12-03 18:49:44 UTC  CROP  P14 P14_c02.jpg scan_box=1230,2061,1655,2175 size=700x188
2026-12-03 18:50:41 UTC  CROP  X01 X01_c01.jpg scan_box=11,1434,349,1911 size=496x700 on=G03
2026-12-03 18:51:03 UTC  READINGS  places=10 letters=10 seen_sha256=ef7c5985d33526f88399eceb9bab6ddef30477a8c69197948b3ba7c01166eab6
2026-12-03 18:56:03 UTC  APPLY  places=10 changed=6 page_sha256=c4801991ad61875927798027afbdd65a4be243e71e69022e07b9dcd7e6adf5f3 answers_sha256=149c325a2384aef000fbe76f7dc4342ee4eaecda98004415002a8b7e6486c659 unknown_commands=0
2026-12-03 18:56:03 UTC  DONE  all conditions hold
2026-12-03 19:01:40 UTC  APPLY  places=10 changed=6 page_sha256=c4801991ad61875927798027afbdd65a4be243e71e69022e07b9dcd7e6adf5f3 answers_sha256=a54ddc2c8bfdc67734e810f19601c90712432137bad30c51f663948f4080d089 unknown_commands=0
2026-12-03 19:01:40 UTC  DONE  all conditions hold
2026-12-03 19:01:53 UTC  DONE  all conditions hold
```
