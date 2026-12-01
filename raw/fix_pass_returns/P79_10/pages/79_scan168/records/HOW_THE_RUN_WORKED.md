# How the run worked: P79_10_79_168

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_10_79_168

Page: cote 79, scan 168. Written by tools/done.py from out/progress.log, 2026-12-01 18:38:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SKELETON | 5 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 13 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 18:33:51 UTC  PLACES  places=18 pictures=6 his=0 placed_by_map=24
2026-12-01 18:34:59 UTC  CROP  P01 P01_c01.jpg scan_box=551,101,816,172 size=700x188
2026-12-01 18:35:00 UTC  CROP  P01 P01_c02.jpg scan_box=950,48,1290,168 size=700x247
2026-12-01 18:35:00 UTC  CROP  P04 P04_c01.jpg scan_box=451,377,537,441 size=700x521
2026-12-01 18:35:00 UTC  CROP  P05 P05_c01.jpg scan_box=610,437,804,518 size=700x292
2026-12-01 18:35:01 UTC  CROP  P05 P05_c02.jpg scan_box=888,420,1143,519 size=700x272
2026-12-01 18:35:01 UTC  CROP  P06 P06_c01.jpg scan_box=1490,631,1657,722 size=700x381
2026-12-01 18:35:01 UTC  CROP  P07 P07_c01.jpg scan_box=619,647,708,733 size=700x676
2026-12-01 18:35:02 UTC  CROP  P07 P07_c02.jpg scan_box=810,630,1322,731 size=700x138
2026-12-01 18:35:02 UTC  CROP  P09 P09_c01.jpg scan_box=487,944,604,1015 size=700x425
2026-12-01 18:35:02 UTC  CROP  P10 P10_c01.jpg scan_box=874,941,953,984 size=700x381
2026-12-01 18:35:03 UTC  CROP  P11 P11_c01.jpg scan_box=1455,900,1543,952 size=700x414
2026-12-01 18:35:03 UTC  CROP  P14 P14_c01.jpg scan_box=1487,990,1601,1041 size=700x313
2026-12-01 18:35:04 UTC  CROP  P15 P15_c01.jpg scan_box=1088,1047,1272,1130 size=700x316
2026-12-01 18:35:04 UTC  CROP  P16 P16_c01.jpg scan_box=469,1260,590,1330 size=700x405
2026-12-01 18:35:05 UTC  CROP  P16 P16_c02.jpg scan_box=1205,1221,1279,1283 size=700x586
2026-12-01 18:35:06 UTC  CROP  P16 P16_c03.jpg scan_box=472,1317,901,1404 size=700x142
2026-12-01 18:35:07 UTC  CROP  P16 P16_c04.jpg scan_box=1010,1368,1163,1446 size=700x357
2026-12-01 18:35:08 UTC  CROP  P17 P17_c01.jpg scan_box=527,1574,760,1663 size=700x267
2026-12-01 18:35:09 UTC  CROP  P18 P18_c01.jpg scan_box=1290,1537,1396,1607 size=700x462
2026-12-01 18:35:09 UTC  CROP  P19 P19_c01.jpg scan_box=1220,1700,1303,1756 size=700x472
2026-12-01 18:35:10 UTC  CROP  P21 P21_c01.jpg scan_box=562,1950,888,2237 size=700x616
2026-12-01 18:35:10 UTC  CROP  P23 P23_c01.jpg scan_box=1274,2190,1584,2265 size=700x169
2026-12-01 18:35:10 UTC  CROP  P24 P24_c01.jpg scan_box=1585,2190,1682,2266 size=700x548
2026-12-01 18:36:06 UTC  READINGS  places=18 letters=36 seen_sha256=15654fee6bfa76df8f239dbd9691c1b6c7a2754c917cc19999ba6dae6f92bc02
2026-12-01 18:37:02 UTC  CROP  P22 P22_c01.jpg scan_box=641,2230,1029,2316 size=700x155
2026-12-01 18:37:03 UTC  CROP  P17 P17_c02.jpg scan_box=1391,1635,1516,1707 size=700x403
2026-12-01 18:38:52 UTC  APPLY  places=18 changed=5 page_sha256=9f6eff9e1e82e6df265e67bb2fd8ce59d6531208e172ab88495b9edd850828e5 answers_sha256=57659354141f84995989f8d8f834de69f163ecb85360244ea50677c69bc4cc41 unknown_commands=0
2026-12-01 18:38:52 UTC  DONE  all conditions hold
```
