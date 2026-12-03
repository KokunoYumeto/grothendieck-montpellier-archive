# How the run worked: Q156x1_02_156-1_008

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x1_02_156-1_008

Page: cote 156-1, scan 8. Written by tools/done.py from out/progress.log, 2026-12-03 19:29:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 5 |
| SKELETON | 2 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 20 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 18 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 19:26:05 UTC  PLACES  places=24 pictures=5 his=0 placed_by_map=31
2026-12-03 19:26:42 UTC  CROP  P01 P01_c01.jpg scan_box=1024,54,1379,155 size=700x199
2026-12-03 19:26:42 UTC  CROP  P02 P02_c01.jpg scan_box=398,280,702,394 size=700x262
2026-12-03 19:26:42 UTC  CROP  P04 P04_c01.jpg scan_box=1303,434,1549,578 size=700x410
2026-12-03 19:26:43 UTC  CROP  P05 P05_c01.jpg scan_box=280,605,598,715 size=700x242
2026-12-03 19:26:43 UTC  CROP  P06 P06_c01.jpg scan_box=284,859,428,978 size=700x578
2026-12-03 19:26:43 UTC  CROP  P08 P08_c01.jpg scan_box=274,985,777,1108 size=700x171
2026-12-03 19:26:43 UTC  CROP  P09 P09_c01.jpg scan_box=559,1097,682,1200 size=700x586
2026-12-03 19:26:43 UTC  CROP  P10 P10_c01.jpg scan_box=915,1082,1068,1183 size=700x462
2026-12-03 19:26:43 UTC  CROP  P12 P12_c01.jpg scan_box=325,1337,813,1450 size=700x162
2026-12-03 19:26:43 UTC  CROP  P13 P13_c01.jpg scan_box=1312,1283,1442,1379 size=700x517
2026-12-03 19:26:44 UTC  CROP  P14 P14_c01.jpg scan_box=997,1441,1136,1520 size=700x398
2026-12-03 19:26:44 UTC  CROP  P17 P17_c01.jpg scan_box=345,1615,522,1751 size=700x538
2026-12-03 19:26:44 UTC  CROP  P18 P18_c01.jpg scan_box=971,1620,1279,1714 size=700x214
2026-12-03 19:26:44 UTC  CROP  P19 P19_c01.jpg scan_box=998,1642,1345,1761 size=700x240
2026-12-03 19:26:44 UTC  CROP  P20 P20_c01.jpg scan_box=1024,1708,1656,1808 size=700x111
2026-12-03 19:26:44 UTC  CROP  P21 P21_c01.jpg scan_box=625,1806,739,1883 size=700x473
2026-12-03 19:26:44 UTC  CROP  P23 P23_c01.jpg scan_box=1027,1851,1349,1974 size=700x267
2026-12-03 19:26:45 UTC  CROP  P24 P24_c01.jpg scan_box=1365,1872,1474,1953 size=700x520
2026-12-03 19:26:45 UTC  CROP  P25 P25_c01.jpg scan_box=1494,1844,1625,1936 size=700x492
2026-12-03 19:26:45 UTC  CROP  P26 P26_c01.jpg scan_box=537,1976,755,2085 size=700x350
2026-12-03 19:26:45 UTC  CROP  P27 P27_c01.jpg scan_box=1111,1962,1336,2056 size=700x292
2026-12-03 19:26:45 UTC  CROP  P29 P29_c01.jpg scan_box=1012,2150,1155,2225 size=700x367
2026-12-03 19:26:45 UTC  CROP  P30 P30_c01.jpg scan_box=675,2224,1031,2302 size=700x153
2026-12-03 19:26:45 UTC  CROP  P33 P33_c01.jpg scan_box=58,1773,343,2202 size=465x700 on=G05
2026-12-03 19:27:38 UTC  READINGS  places=24 letters=47 seen_sha256=b17996fe6273a5bb6cb6ce7cf0d49a602601e37c935a72a918b8708ff9b6d590
2026-12-03 19:28:01 UTC  CROP  P04 P04_c02.jpg scan_box=1209,484,1318,561 size=700x494
2026-12-03 19:28:01 UTC  CROP  X01 X01_c01.jpg scan_box=33,1083,387,1481 size=623x700 on=G02
2026-12-03 19:29:31 UTC  APPLY  places=24 changed=18 page_sha256=4a4cea8d10a1907eed234651581a0d4b9e9175756c6ebe2d20e25c36989e0a13 answers_sha256=5008e0e7d6eacee80e31d506dc1ece4981538f5b8656f76b36a23ae48ccf2f9f unknown_commands=0
2026-12-03 19:29:31 UTC  DONE  all conditions hold
```
