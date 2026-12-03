# How the run worked: Q135_01_135_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q135_01_135_003

Page: cote 135, scan 3. Written by tools/done.py from out/progress.log, 2026-12-03 08:14:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 1 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 6 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:09:16 UTC  PLACES  places=12 pictures=6 his=0 placed_by_map=16
2026-12-03 08:10:10 UTC  CROP  P01 P01_c01.jpg scan_box=1141,209,1388,291 size=700x232
2026-12-03 08:10:11 UTC  CROP  P02 P02_c01.jpg scan_box=1314,452,1610,508 size=700x132
2026-12-03 08:10:11 UTC  CROP  P03 P03_c01.jpg scan_box=508,499,714,553 size=700x183
2026-12-03 08:10:11 UTC  CROP  P04 P04_c01.jpg scan_box=1244,504,1494,573 size=700x193
2026-12-03 08:10:11 UTC  CROP  P05 P05_c01.jpg scan_box=219,721,685,800 size=700x119
2026-12-03 08:10:11 UTC  CROP  P06 P06_c01.jpg scan_box=362,806,582,883 size=700x245
2026-12-03 08:10:11 UTC  CROP  P07 P07_c01.jpg scan_box=1190,853,1497,977 size=700x283
2026-12-03 08:10:12 UTC  CROP  P07 P07_c02.jpg scan_box=381,1045,633,1136 size=700x253
2026-12-03 08:10:12 UTC  CROP  P08 P08_c01.jpg scan_box=1401,1140,1636,1233 size=700x277
2026-12-03 08:10:12 UTC  CROP  P09 P09_c01.jpg scan_box=682,1222,893,1300 size=700x259
2026-12-03 08:10:12 UTC  CROP  P10 P10_c01.jpg scan_box=1186,1316,1648,1459 size=700x217
2026-12-03 08:10:12 UTC  CROP  P11 P11_c01.jpg scan_box=1317,1475,1596,1543 size=700x171
2026-12-03 08:10:12 UTC  CROP  P12 P12_c01.jpg scan_box=299,1647,449,1714 size=700x313
2026-12-03 08:10:12 UTC  CROP  P15 P15_c01.jpg scan_box=844,1986,1019,2101 size=700x460
2026-12-03 08:11:55 UTC  READINGS  places=12 letters=24 seen_sha256=bab408d5ea80a3dc3345edb29a39ae5bb44025671c742a928c7d55bbfe6f7c31
2026-12-03 08:13:16 UTC  CROP  P12 P12_c02.jpg scan_box=1411,1565,1662,1641 size=700x212
2026-12-03 08:14:14 UTC  APPLY  places=12 changed=4 page_sha256=0d18d80e9882fe82e0aa5bc9af7094f58ae55d0629d0c70f394cbe76b00ed6d6 answers_sha256=95176dc8feb8287b465ec78282c45e928d6f4487d8708170bdfbc9fa51483211 unknown_commands=0
2026-12-03 08:14:14 UTC  DONE  all conditions hold
```
