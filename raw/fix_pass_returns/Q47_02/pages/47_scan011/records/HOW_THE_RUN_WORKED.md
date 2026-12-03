# How the run worked: Q47_02_47_011

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q47_02_47_011

Page: cote 47, scan 11. Written by tools/done.py from out/progress.log, 2026-12-03 15:27:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 12 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:17:31 UTC  PLACES  places=18 pictures=4 his=0 placed_by_map=23
2026-12-03 15:18:43 UTC  CROP  P01 P01_c01.jpg scan_box=344,114,1107,198 size=700x77
2026-12-03 15:18:43 UTC  CROP  P02 P02_c01.jpg scan_box=956,208,1053,276 size=700x491
2026-12-03 15:18:43 UTC  CROP  P03 P03_c01.jpg scan_box=684,280,1174,389 size=700x156
2026-12-03 15:18:44 UTC  CROP  P03 P03_c02.jpg scan_box=1151,266,1503,371 size=700x209
2026-12-03 15:18:44 UTC  CROP  P04 P04_c01.jpg scan_box=373,438,1250,555 size=700x93
2026-12-03 15:18:44 UTC  CROP  P04 P04_c02.jpg scan_box=1309,428,1601,571 size=700x343
2026-12-03 15:18:44 UTC  CROP  P05 P05_c01.jpg scan_box=890,573,1239,684 size=700x223
2026-12-03 15:18:45 UTC  CROP  P06 P06_c01.jpg scan_box=1250,572,1657,672 size=700x172
2026-12-03 15:18:45 UTC  CROP  P07 P07_c01.jpg scan_box=426,788,639,877 size=700x292
2026-12-03 15:18:45 UTC  CROP  P08 P08_c01.jpg scan_box=1337,858,1471,960 size=700x533
2026-12-03 15:18:45 UTC  CROP  P09 P09_c01.jpg scan_box=921,967,1287,1052 size=700x163
2026-12-03 15:18:46 UTC  CROP  P10 P10_c01.jpg scan_box=234,1057,889,1171 size=700x122
2026-12-03 15:18:46 UTC  CROP  P12 P12_c01.jpg scan_box=692,1175,1065,1282 size=700x201
2026-12-03 15:18:46 UTC  CROP  P13 P13_c01.jpg scan_box=256,1301,541,1390 size=700x219
2026-12-03 15:18:46 UTC  CROP  P14 P14_c01.jpg scan_box=590,1308,860,1398 size=700x233
2026-12-03 15:18:46 UTC  CROP  P15 P15_c01.jpg scan_box=372,1383,800,1492 size=700x178
2026-12-03 15:18:47 UTC  CROP  P15 P15_c02.jpg scan_box=851,1368,1165,1467 size=700x221
2026-12-03 15:18:47 UTC  CROP  P16 P16_c01.jpg scan_box=472,1454,805,1599 size=700x305
2026-12-03 15:18:47 UTC  CROP  P16 P16_c02.jpg scan_box=802,1460,1182,1587 size=700x234
2026-12-03 15:18:48 UTC  CROP  P19 P19_c01.jpg scan_box=538,1986,1086,2074 size=700x112
2026-12-03 15:18:48 UTC  CROP  P22 P22_c01.jpg scan_box=1091,2100,1196,2133 size=700x220
2026-12-03 15:18:48 UTC  CROP  P22 P22_c02.jpg scan_box=1473,2019,1634,2120 size=700x439
2026-12-03 15:18:48 UTC  CROP  P24 P24_c01.jpg scan_box=15,438,306,722 size=700x683 on=G01
2026-12-03 15:20:44 UTC  CROP  P01 P01_c02.jpg scan_box=866,119,1110,204 size=700x244
2026-12-03 15:21:20 UTC  READINGS  places=18 letters=35 seen_sha256=e7b18567b977011526b2ce6395b5614d54cb76fcbb769af2ca6249820f5b9fe9
2026-12-03 15:24:19 UTC  APPLY  places=18 changed=11 page_sha256=814de7f77c728f01eba3ca509d7617634a841dc6457c16fc6b3c69a05157d46f answers_sha256=c41e9b731cac78e4d1d5b46ed409b0949cd2979fd4d567bf13bab3a3758bebf1 unknown_commands=0
2026-12-03 15:24:20 UTC  DONE  all conditions hold
2026-12-03 15:27:18 UTC  DONE  all conditions hold
```
