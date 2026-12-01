# How the run worked: FIXA118_69_034

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA118_69_034

Page: cote 69, scan 34. Written by tools/done.py from out/progress.log, 2026-12-01 11:50:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 12 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 11:02:24 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=0
2026-12-01 11:02:53 UTC  CROP  P01 P01_c01.jpg scan_box=458,11,734,128 size=700x297 on=page.jpg
2026-12-01 11:02:53 UTC  CROP  P02 P02_c01.jpg scan_box=1071,58,1402,128 size=700x148 on=page.jpg
2026-12-01 11:02:53 UTC  CROP  P04 P04_c01.jpg scan_box=948,304,993,346 size=700x653
2026-12-01 11:02:53 UTC  CROP  P06 P06_c01.jpg scan_box=1376,352,1486,462 size=700x700 on=page.jpg
2026-12-01 11:02:53 UTC  CROP  P09 P09_c01.jpg scan_box=803,513,970,586 size=700x306
2026-12-01 11:02:54 UTC  CROP  P10 P10_c01.jpg scan_box=1209,526,1346,590 size=700x327
2026-12-01 11:03:12 UTC  CROP  P08 P08_c01.jpg scan_box=640,434,1321,518 size=700x86
2026-12-01 11:03:12 UTC  CROP  P11 P11_c01.jpg scan_box=475,666,560,736 size=700x576 on=G03
2026-12-01 11:03:12 UTC  CROP  P12 P12_c01.jpg scan_box=324,747,400,815 size=700x626 on=G03
2026-12-01 11:03:12 UTC  CROP  P13 P13_c01.jpg scan_box=850,741,940,812 size=700x552 on=G03
2026-12-01 11:03:12 UTC  CROP  P14 P14_c01.jpg scan_box=803,811,1052,887 size=700x214 on=G03
2026-12-01 11:03:12 UTC  CROP  P14 P14_c02.jpg scan_box=1167,792,1439,909 size=700x301 on=page.jpg
2026-12-01 11:03:25 UTC  CROP  P15 P15_c01.jpg scan_box=855,949,1194,1117 size=700x347 on=G04
2026-12-01 11:03:25 UTC  CROP  P15 P15_c02.jpg scan_box=1205,940,1484,1021 size=700x203 on=G04
2026-12-01 11:03:25 UTC  CROP  P16 P16_c01.jpg scan_box=463,1189,901,1351 size=700x259 on=G05
2026-12-01 11:03:25 UTC  CROP  P16 P16_c02.jpg scan_box=1199,1195,1389,1312 size=700x431 on=G05
2026-12-01 11:03:25 UTC  CROP  P17 P17_c01.jpg scan_box=286,1342,455,1415 size=700x302 on=page.jpg
2026-12-01 11:03:25 UTC  CROP  P18 P18_c01.jpg scan_box=567,1408,1008,1496 size=700x140 on=G05
2026-12-01 11:03:40 UTC  CROP  P03 P03_c01.jpg scan_box=997,220,1399,293 size=700x127
2026-12-01 11:03:40 UTC  CROP  P05 P05_c01.jpg scan_box=1148,294,1321,349 size=700x223
2026-12-01 11:03:40 UTC  CROP  P07 P07_c01.jpg scan_box=442,454,604,517 size=700x272
2026-12-01 11:03:41 UTC  CROP  P14 P14_c03.jpg scan_box=1299,825,1409,887 size=700x395 on=page.jpg
2026-12-01 11:04:07 UTC  READINGS  places=18 letters=30 seen_sha256=052bf34dffa86a5768b05a79d250b90540ba2d61045187303ac962a40da2bd24
2026-12-01 11:04:28 UTC  CROP  P01 P01_c02.jpg scan_box=183,22,628,114 size=700x145 on=page.jpg
2026-12-01 11:04:28 UTC  CROP  P04 P04_c02.jpg scan_box=955,307,982,337 size=630x700
2026-12-01 11:04:28 UTC  CROP  P15 P15_c03.jpg scan_box=1061,1068,1194,1117 size=700x258 on=G04
2026-12-01 11:04:28 UTC  CROP  P16 P16_c03.jpg scan_box=776,1245,884,1362 size=646x700 on=G05
2026-12-01 11:05:11 UTC  APPLY  places=18 changed=8 page_sha256=aaa28deace2d7639f8a93ee29f0dba38cdf92d41003a3477f1aa206ec692a4a4 answers_sha256=7666ef35351fb850d979099f9b20637e8cefc0aa7ffa5cb135705db140c1e487 unknown_commands=0
2026-12-01 11:05:21 UTC  DONE  all conditions hold
2026-12-01 11:47:13 UTC  APPLY  places=18 changed=9 page_sha256=771617750a745ed88f04f6668f94829733c4de6faf1cba69a756d994e61e0489 answers_sha256=6190c78bd36b3d92bac2e7c90063a7fc967dd4511b52f85c4c341ea82f7a336a unknown_commands=0
2026-12-01 11:47:14 UTC  DONE  all conditions hold
2026-12-01 11:50:22 UTC  DONE  all conditions hold
```
