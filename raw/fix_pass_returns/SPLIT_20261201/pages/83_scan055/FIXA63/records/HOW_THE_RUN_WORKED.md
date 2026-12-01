# How the run worked: FIXA63_83_055

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA63_83_055

Page: cote 83, scan 55. Written by tools/done.py from out/progress.log, 2026-12-01 15:42:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 10 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SKELETON | 2 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 11 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:09:40 UTC  PLACES  places=22 pictures=6 his=0 placed_by_map=20
2026-12-01 15:10:18 UTC  CROP  P04 P04_c01.jpg scan_box=475,242,565,305 size=700x490
2026-12-01 15:10:18 UTC  CROP  P06 P06_c01.jpg scan_box=942,441,1152,518 size=700x257
2026-12-01 15:10:19 UTC  CROP  P07 P07_c01.jpg scan_box=1098,584,1266,653 size=700x288
2026-12-01 15:10:19 UTC  CROP  P08 P08_c01.jpg scan_box=1529,654,1658,739 size=700x461 on=G02
2026-12-01 15:10:19 UTC  CROP  P09 P09_c01.jpg scan_box=908,719,1305,776 size=700x101
2026-12-01 15:10:19 UTC  CROP  P10 P10_c01.jpg scan_box=1247,753,1371,803 size=700x282
2026-12-01 15:10:19 UTC  CROP  P11 P11_c01.jpg scan_box=1479,750,1601,806 size=700x321
2026-12-01 15:10:19 UTC  CROP  P12 P12_c01.jpg scan_box=276,807,617,859 size=700x107
2026-12-01 15:10:19 UTC  CROP  P14 P14_c01.jpg scan_box=722,912,929,968 size=700x189
2026-12-01 15:10:19 UTC  CROP  P17 P17_c01.jpg scan_box=1408,1074,1607,1147 size=700x257
2026-12-01 15:10:19 UTC  CROP  P18 P18_c01.jpg scan_box=378,1233,450,1287 size=700x525
2026-12-01 15:10:19 UTC  CROP  P20 P20_c01.jpg scan_box=1120,1309,1269,1383 size=700x348
2026-12-01 15:10:19 UTC  CROP  P21 P21_c01.jpg scan_box=1366,1296,1527,1381 size=700x370
2026-12-01 15:10:20 UTC  CROP  P26 P26_c01.jpg scan_box=302,1695,1361,1874 size=700x118
2026-12-01 15:10:20 UTC  CROP  P27 P27_c01.jpg scan_box=641,1755,1075,1834 size=700x127
2026-12-01 15:10:20 UTC  CROP  P27 P27_c02.jpg scan_box=648,1844,1104,1920 size=700x117
2026-12-01 15:10:20 UTC  CROP  P29 P29_c01.jpg scan_box=599,2022,1049,2089 size=700x104
2026-12-01 15:10:20 UTC  CROP  P29 P29_c02.jpg scan_box=1117,1999,1638,2075 size=700x102
2026-12-01 15:10:20 UTC  CROP  P30 P30_c01.jpg scan_box=19,1582,319,1843 size=700x609
2026-12-01 15:10:20 UTC  CROP  P31 P31_c01.jpg scan_box=1388,2016,1673,2256 size=700x589 on=G05
2026-12-01 15:11:00 UTC  READINGS  places=22 letters=42 seen_sha256=3ce2d2a5c328d63b2cc02abe5c5a856f72ee9926debbcfad35ea47c4b52f71c1
2026-12-01 15:11:13 UTC  CROP  P06 P06_c02.jpg scan_box=227,437,935,527 size=700x89
2026-12-01 15:11:13 UTC  CROP  P06 P06_c03.jpg scan_box=1164,442,1532,518 size=700x145
2026-12-01 15:11:13 UTC  CROP  P15 P15_c01.jpg scan_box=869,913,1334,979 size=700x99
2026-12-01 15:11:13 UTC  CROP  P17 P17_c02.jpg scan_box=272,1237,449,1294 size=700x225
2026-12-01 15:11:13 UTC  CROP  P25 P25_c01.jpg scan_box=703,1651,798,1705 size=700x398
2026-12-01 15:11:13 UTC  CROP  P26 P26_c02.jpg scan_box=240,1802,644,1879 size=700x133
2026-12-01 15:11:13 UTC  CROP  P27 P27_c03.jpg scan_box=641,1753,725,1829 size=700x633
2026-12-01 15:11:13 UTC  CROP  P27 P27_c04.jpg scan_box=988,1761,1081,1827 size=700x497
2026-12-01 15:11:14 UTC  CROP  P29 P29_c03.jpg scan_box=610,2048,688,2085 size=700x332
2026-12-01 15:11:14 UTC  CROP  P31 P31_c02.jpg scan_box=1239,1755,1667,1943 size=700x307 on=G04
2026-12-01 15:12:23 UTC  APPLY  places=22 changed=13 page_sha256=23b1f3f63d7a8e33e3e2136a6409e25870596f77b89722d2923050507a0c2212 answers_sha256=6761d8c0b9b06c0709cf3440e75da92407704544ec0c5276d2db7885bb93c642 unknown_commands=0
2026-12-01 15:12:44 UTC  DONE  all conditions hold
2026-12-01 15:42:48 UTC  DONE  all conditions hold
```
