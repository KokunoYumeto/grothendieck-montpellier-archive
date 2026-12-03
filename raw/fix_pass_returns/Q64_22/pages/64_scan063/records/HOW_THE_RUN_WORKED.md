# How the run worked: Q64_22_64_063

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_22_64_063

Page: cote 64, scan 63. Written by tools/done.py from out/progress.log, 2026-12-03 15:49:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 11 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 5 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:34:01 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=23
2026-12-03 15:35:23 UTC  CROP  P01 P01_c01.jpg scan_box=740,132,848,230 size=700x635
2026-12-03 15:35:23 UTC  CROP  P02 P02_c01.jpg scan_box=279,328,400,462 size=632x700
2026-12-03 15:35:24 UTC  CROP  P06 P06_c01.jpg scan_box=269,638,610,740 size=700x209
2026-12-03 15:35:25 UTC  CROP  P07 P07_c01.jpg scan_box=1535,624,1637,687 size=700x432
2026-12-03 15:35:25 UTC  CROP  P08 P08_c01.jpg scan_box=269,792,565,905 size=700x267
2026-12-03 15:35:26 UTC  CROP  P09 P09_c01.jpg scan_box=671,810,1148,940 size=700x191
2026-12-03 15:35:26 UTC  CROP  P10 P10_c01.jpg scan_box=361,1015,462,1107 size=700x638
2026-12-03 15:35:27 UTC  CROP  P12 P12_c01.jpg scan_box=1403,881,1634,985 size=700x315
2026-12-03 15:35:27 UTC  CROP  P14 P14_c01.jpg scan_box=273,1241,459,1360 size=700x448
2026-12-03 15:35:27 UTC  CROP  P17 P17_c01.jpg scan_box=853,1414,1143,1518 size=700x251
2026-12-03 15:35:28 UTC  CROP  P21 P21_c01.jpg scan_box=894,1747,1150,1840 size=700x254
2026-12-03 15:35:28 UTC  CROP  P22 P22_c01.jpg scan_box=669,1875,1065,1987 size=700x198
2026-12-03 15:35:29 UTC  CROP  P22 P22_c02.jpg scan_box=409,2018,902,2162 size=700x204
2026-12-03 15:35:29 UTC  CROP  P22 P22_c03.jpg scan_box=953,1920,1331,2076 size=700x289
2026-12-03 15:35:29 UTC  CROP  P22 P22_c04.jpg scan_box=848,2063,1647,2191 size=700x112
2026-12-03 15:35:30 UTC  CROP  P23 P23_c01.jpg scan_box=576,2225,1017,2328 size=700x163
2026-12-03 15:35:30 UTC  CROP  P23 P23_c02.jpg scan_box=1006,2210,1429,2297 size=700x144
2026-12-03 15:35:31 UTC  CROP  P24 P24_c01.jpg scan_box=1251,17,1640,264 size=700x444 on=G01
2026-12-03 15:35:31 UTC  CROP  P25 P25_c01.jpg scan_box=19,270,387,596 size=700x620
2026-12-03 15:35:32 UTC  CROP  P25 P25_c02.jpg scan_box=19,550,333,916 size=601x700
2026-12-03 15:35:32 UTC  CROP  P26 P26_c01.jpg scan_box=1339,578,1662,845 size=700x579 on=page.jpg
2026-12-03 15:37:42 UTC  CROP  P22 P22_c05.jpg scan_box=1019,2084,1153,2161 size=700x402
2026-12-03 15:38:17 UTC  READINGS  places=17 letters=33 seen_sha256=03db586458d34161e98a834076169aa8f2f94ac39e51329052fd6766bba84204
2026-12-03 15:42:15 UTC  APPLY  places=17 changed=11 page_sha256=bd119a128ba8d88b395eb758308111357ad02e152bc0b46740b538f01c5b760c answers_sha256=bbb6cb7ce6af61460208415a99987d7ab7a5c8d085d9db7005609c1346fef1b0 unknown_commands=0
2026-12-03 15:42:15 UTC  DONE  all conditions hold
2026-12-03 15:49:47 UTC  DONE  all conditions hold
```
