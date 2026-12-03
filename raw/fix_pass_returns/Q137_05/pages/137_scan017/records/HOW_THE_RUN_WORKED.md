# How the run worked: Q137_05_137_017

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q137_05_137_017

Page: cote 137, scan 17. Written by tools/done.py from out/progress.log, 2026-12-03 11:53:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 29 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 33 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

29 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 7 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 6 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 20 |
| low | 5 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 15 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:46:18 UTC  PLACES  places=29 pictures=5 his=0 placed_by_map=33
2026-12-03 11:47:46 UTC  CROP  P02 P02_c01.jpg scan_box=1231,60,1358,147 size=700x480
2026-12-03 11:47:46 UTC  CROP  P04 P04_c01.jpg scan_box=356,123,522,204 size=700x342
2026-12-03 11:47:46 UTC  CROP  P05 P05_c01.jpg scan_box=569,127,655,201 size=700x602
2026-12-03 11:47:46 UTC  CROP  P06 P06_c01.jpg scan_box=807,116,966,205 size=700x392
2026-12-03 11:47:46 UTC  CROP  P07 P07_c01.jpg scan_box=484,279,615,379 size=700x534
2026-12-03 11:47:46 UTC  CROP  P08 P08_c01.jpg scan_box=769,314,856,381 size=700x539
2026-12-03 11:47:47 UTC  CROP  P09 P09_c01.jpg scan_box=840,284,941,371 size=700x603
2026-12-03 11:47:47 UTC  CROP  P11 P11_c01.jpg scan_box=776,378,878,441 size=700x432
2026-12-03 11:47:47 UTC  CROP  P12 P12_c01.jpg scan_box=890,368,1103,439 size=700x233
2026-12-03 11:47:47 UTC  CROP  P13 P13_c01.jpg scan_box=1136,348,1405,447 size=700x258
2026-12-03 11:47:47 UTC  CROP  P14 P14_c01.jpg scan_box=405,467,466,539 size=593x700
2026-12-03 11:47:47 UTC  CROP  P15 P15_c01.jpg scan_box=676,454,838,529 size=700x324
2026-12-03 11:47:48 UTC  CROP  P16 P16_c01.jpg scan_box=978,441,1196,510 size=700x222
2026-12-03 11:47:48 UTC  CROP  P18 P18_c01.jpg scan_box=881,537,1115,626 size=700x266
2026-12-03 11:47:48 UTC  CROP  P19 P19_c01.jpg scan_box=994,557,1243,626 size=700x194
2026-12-03 11:47:48 UTC  CROP  P20 P20_c01.jpg scan_box=1130,625,1405,692 size=700x171
2026-12-03 11:47:48 UTC  CROP  P21 P21_c01.jpg scan_box=484,778,1040,857 size=700x99
2026-12-03 11:47:48 UTC  CROP  P21 P21_c02.jpg scan_box=657,866,1192,956 size=700x118
2026-12-03 11:47:49 UTC  CROP  P22 P22_c01.jpg scan_box=554,965,628,1023 size=700x549
2026-12-03 11:47:49 UTC  CROP  P23 P23_c01.jpg scan_box=639,966,707,1014 size=700x494
2026-12-03 11:47:49 UTC  CROP  P24 P24_c01.jpg scan_box=713,952,826,1013 size=700x378
2026-12-03 11:47:49 UTC  CROP  P25 P25_c01.jpg scan_box=828,948,1027,1018 size=700x246
2026-12-03 11:47:49 UTC  CROP  P26 P26_c01.jpg scan_box=1027,943,1440,1014 size=700x120
2026-12-03 11:47:49 UTC  CROP  P27 P27_c01.jpg scan_box=414,1035,703,1125 size=700x218
2026-12-03 11:47:49 UTC  CROP  P28 P28_c01.jpg scan_box=827,1345,1026,1418 size=700x257
2026-12-03 11:47:50 UTC  CROP  P29 P29_c01.jpg scan_box=551,1503,787,1614 size=700x329
2026-12-03 11:47:50 UTC  CROP  P30 P30_c01.jpg scan_box=312,1776,553,1866 size=700x261
2026-12-03 11:47:50 UTC  CROP  P31 P31_c01.jpg scan_box=346,1815,1201,1931 size=700x95
2026-12-03 11:47:50 UTC  CROP  P32 P32_c01.jpg scan_box=636,1898,965,2004 size=700x226
2026-12-03 11:47:50 UTC  CROP  P33 P33_c01.jpg scan_box=700,2000,951,2120 size=700x335
2026-12-03 11:49:02 UTC  CROP  P22 P22_c02.jpg scan_box=491,956,568,1026 size=700x636
2026-12-03 11:49:02 UTC  CROP  P25 P25_c02.jpg scan_box=774,947,874,1022 size=700x525
2026-12-03 11:49:02 UTC  CROP  P31 P31_c02.jpg scan_box=344,1851,675,1932 size=700x171
2026-12-03 11:50:01 UTC  READINGS  places=29 letters=58 seen_sha256=7b0853f260a297a2e9794d5a126ac1f349db8f17cfba1bdb0d68dca41f0e8c0c
2026-12-03 11:53:41 UTC  APPLY  places=29 changed=14 page_sha256=821c56dff10431b614a6f3189d97e9802911755ea599fddaf34353d61fc8bc78 answers_sha256=e6bb3a31fdbbb8ded46757d1dc01041afd931c440166f880ae81563d721ab084 unknown_commands=0
2026-12-03 11:53:41 UTC  DONE  all conditions hold
```
