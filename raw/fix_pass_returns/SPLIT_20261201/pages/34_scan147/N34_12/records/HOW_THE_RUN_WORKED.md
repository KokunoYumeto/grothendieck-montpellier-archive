# How the run worked: N34_12_34_147

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_12_34_147

Page: cote 34, scan 147. Written by tools/done.py from out/progress.log, 2026-12-01 18:10:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 18:01:41 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=16
2026-12-01 18:02:57 UTC  CROP  P02 P02_c01.jpg scan_box=1207,53,1311,131 size=700x525
2026-12-01 18:02:57 UTC  CROP  P03 P03_c01.jpg scan_box=1310,19,1598,127 size=700x262
2026-12-01 18:02:57 UTC  CROP  P08 P08_c01.jpg scan_box=1446,226,1556,313 size=700x554
2026-12-01 18:02:57 UTC  CROP  P10 P10_c01.jpg scan_box=919,478,1176,549 size=700x193
2026-12-01 18:02:58 UTC  CROP  P10 P10_c02.jpg scan_box=682,657,949,739 size=700x215
2026-12-01 18:02:58 UTC  CROP  P10 P10_c03.jpg scan_box=1078,559,1352,720 size=700x411
2026-12-01 18:02:58 UTC  CROP  P13 P13_c01.jpg scan_box=689,1034,875,1132 size=700x369
2026-12-01 18:02:58 UTC  CROP  P14 P14_c01.jpg scan_box=493,1148,1033,1217 size=700x89
2026-12-01 18:02:59 UTC  CROP  P15 P15_c01.jpg scan_box=690,1221,1015,1315 size=700x202
2026-12-01 18:02:59 UTC  CROP  P17 P17_c01.jpg scan_box=698,1410,937,1518 size=700x316
2026-12-01 18:02:59 UTC  CROP  P17 P17_c02.jpg scan_box=935,1418,1152,1507 size=700x287
2026-12-01 18:03:00 UTC  CROP  P17 P17_c03.jpg scan_box=1181,1413,1648,1564 size=700x226
2026-12-01 18:03:00 UTC  CROP  P20 P20_c01.jpg scan_box=577,1755,912,1813 size=700x121
2026-12-01 18:03:00 UTC  CROP  P25 P25_c01.jpg scan_box=682,2037,875,2101 size=700x232
2026-12-01 18:03:01 UTC  CROP  P25 P25_c02.jpg scan_box=878,2004,954,2090 size=619x700
2026-12-01 18:03:01 UTC  CROP  P25 P25_c03.jpg scan_box=955,2029,1194,2103 size=700x217
2026-12-01 18:03:01 UTC  CROP  P27 P27_c01.jpg scan_box=582,2085,713,2134 size=700x262
2026-12-01 18:03:02 UTC  CROP  P28 P28_c01.jpg scan_box=749,2096,994,2137 size=700x117
2026-12-01 18:04:04 UTC  CROP  P17 P17_c04.jpg scan_box=1487,1429,1568,1486 size=700x493
2026-12-01 18:04:35 UTC  READINGS  places=14 letters=27 seen_sha256=f2dc2da2503ecfee4e8afc11026d9f3566da85702845dac1a7060d4d2556aabc
2026-12-01 18:06:01 UTC  CROP  P25 P25_c04.jpg scan_box=1103,2023,1513,2099 size=700x130
2026-12-01 18:08:14 UTC  APPLY  places=14 changed=8 page_sha256=4004a58006f7db5794b8de7e78ff642d89d73921199de7066d18f90b94f79efd answers_sha256=7ab94960b3e4bb0e746ca8be156739db2608f1aec474b800a86fcdc800556bd8 unknown_commands=0
2026-12-01 18:08:14 UTC  DONE  all conditions hold
2026-12-01 18:09:40 UTC  READINGS  places=14 letters=27 seen_sha256=32c9b244712cde36c7279ff4c1c56f50111c43dd856ec45d7195db6302c7e981
2026-12-01 18:09:40 UTC  APPLY  places=14 changed=8 page_sha256=4004a58006f7db5794b8de7e78ff642d89d73921199de7066d18f90b94f79efd answers_sha256=7ab94960b3e4bb0e746ca8be156739db2608f1aec474b800a86fcdc800556bd8 unknown_commands=0
2026-12-01 18:09:41 UTC  DONE  all conditions hold
2026-12-01 18:10:09 UTC  DONE  all conditions hold
```
