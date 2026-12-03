# How the run worked: Q29_16_29_096

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_16_29_096

Page: cote 29, scan 96. Written by tools/done.py from out/progress.log, 2026-12-03 20:55:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 17 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 7 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 6 |
| SENSE | 4 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 13 |
| low | 4 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:37:11 UTC  PLACES  places=25 pictures=4 his=17 placed_by_map=28
2026-12-03 20:38:42 UTC  CROP  P01 P01_c01.jpg scan_box=955,62,1282,144 size=700x176
2026-12-03 20:38:42 UTC  CROP  P02 P02_c01.jpg scan_box=413,237,640,321 size=700x259
2026-12-03 20:38:42 UTC  CROP  P04 P04_c01.jpg scan_box=468,320,747,404 size=700x211
2026-12-03 20:38:42 UTC  CROP  P05 P05_c01.jpg scan_box=751,320,1062,401 size=700x182
2026-12-03 20:38:43 UTC  CROP  P06 P06_c01.jpg scan_box=1078,305,1278,393 size=700x308
2026-12-03 20:38:43 UTC  CROP  P07 P07_c01.jpg scan_box=1240,327,1478,403 size=700x224
2026-12-03 20:38:43 UTC  CROP  P08 P08_c01.jpg scan_box=860,400,977,477 size=700x461
2026-12-03 20:38:43 UTC  CROP  P09 P09_c01.jpg scan_box=33,629,505,828 size=700x295
2026-12-03 20:38:43 UTC  CROP  P09 P09_c02.jpg scan_box=520,630,1414,761 size=700x103
2026-12-03 20:38:43 UTC  CROP  P10 P10_c01.jpg scan_box=309,855,734,1008 size=700x252
2026-12-03 20:38:43 UTC  CROP  P11 P11_c01.jpg scan_box=1342,818,1686,961 size=700x291
2026-12-03 20:38:43 UTC  CROP  P12 P12_c01.jpg scan_box=648,960,924,1059 size=700x251
2026-12-03 20:38:43 UTC  CROP  P14 P14_c01.jpg scan_box=1002,1039,1651,1169 size=700x140
2026-12-03 20:38:44 UTC  CROP  P16 P16_c01.jpg scan_box=466,1429,585,1535 size=700x624
2026-12-03 20:38:56 UTC  CROP  P09 P09_c03.jpg scan_box=865,634,1413,762 size=700x164
2026-12-03 20:38:56 UTC  CROP  P19 P19_c01.jpg scan_box=1048,1473,1528,1617 size=700x210
2026-12-03 20:38:56 UTC  CROP  P20 P20_c01.jpg scan_box=427,1637,888,1774 size=700x208
2026-12-03 20:38:56 UTC  CROP  P21 P21_c01.jpg scan_box=1132,1617,1426,1736 size=700x283
2026-12-03 20:38:56 UTC  CROP  P22 P22_c01.jpg scan_box=1195,1719,1620,1808 size=700x147
2026-12-03 20:38:56 UTC  CROP  P23 P23_c01.jpg scan_box=766,1836,890,1916 size=700x452
2026-12-03 20:38:56 UTC  CROP  P24 P24_c01.jpg scan_box=1279,1799,1620,1900 size=700x207
2026-12-03 20:38:56 UTC  CROP  P25 P25_c01.jpg scan_box=358,1893,672,2026 size=700x296
2026-12-03 20:38:57 UTC  CROP  P26 P26_c01.jpg scan_box=667,1901,1005,2016 size=700x238
2026-12-03 20:38:57 UTC  CROP  P27 P27_c01.jpg scan_box=692,1997,1086,2101 size=700x185
2026-12-03 20:38:57 UTC  CROP  P28 P28_c01.jpg scan_box=1183,1984,1396,2091 size=700x352
2026-12-03 20:38:57 UTC  CROP  P29 P29_c01.jpg scan_box=268,7,1135,111 size=700x84
2026-12-03 20:38:57 UTC  CROP  P30 P30_c01.jpg scan_box=1323,432,1703,636 size=700x376
2026-12-03 20:39:06 UTC  CROP  P29 P29_c02.jpg scan_box=786,11,1224,107 size=700x153
2026-12-03 20:39:29 UTC  READINGS  places=25 letters=44 seen_sha256=854cceaab30065069798410975e947aea25e3776cd04de58a2c40cd1983651cb
2026-12-03 20:40:31 UTC  APPLY  places=25 changed=13 page_sha256=8fdfd3e05cc684f9f992893cb8c34d5d3decbf51af6e0ec0d485eb0a24244224 answers_sha256=2570b50c7f13fa0aecd8df4a3380493841bd3ef68eda28080fbb4c41b6e9d5d9 unknown_commands=0
2026-12-03 20:40:31 UTC  DONE  all conditions hold
2026-12-03 20:55:56 UTC  DONE  all conditions hold
```
