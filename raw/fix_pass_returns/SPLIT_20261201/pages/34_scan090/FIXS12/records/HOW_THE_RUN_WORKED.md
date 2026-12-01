# How the run worked: FIXS12_34_090

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run FIXS12_34_090

Page: cote 34, scan 90. Written by tools/done.py from out/progress.log, 2026-12-01 15:21:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 28 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 8 |
| crops refused (the page's crops used up) | 0 |

## Places

28 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 4 |
| PLAIN | 2 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 17 |
| low | 4 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:27:14 UTC  PLACES  places=28 pictures=5 his=0 placed_by_map=27
2026-12-01 10:28:08 UTC  CROP  P01 P01_c01.jpg scan_box=893,72,1201,129 size=700x130
2026-12-01 10:28:08 UTC  CROP  P02 P02_c01.jpg scan_box=422,210,494,278 size=700x661
2026-12-01 10:28:09 UTC  CROP  P03 P03_c01.jpg scan_box=660,219,790,292 size=700x393
2026-12-01 10:28:09 UTC  CROP  P05 P05_c01.jpg scan_box=1098,185,1384,268 size=700x203
2026-12-01 10:28:09 UTC  CROP  P06 P06_c01.jpg scan_box=251,318,575,395 size=700x166
2026-12-01 10:28:09 UTC  CROP  P07 P07_c01.jpg scan_box=927,351,1020,427 size=700x572
2026-12-01 10:28:09 UTC  CROP  P08 P08_c01.jpg scan_box=1169,372,1227,437 size=625x700
2026-12-01 10:28:10 UTC  CROP  P09 P09_c01.jpg scan_box=252,616,424,671 size=700x224
2026-12-01 10:28:10 UTC  CROP  P10 P10_c01.jpg scan_box=838,557,928,627 size=700x544
2026-12-01 10:28:10 UTC  CROP  P12 P12_c01.jpg scan_box=1045,640,1129,722 size=700x683
2026-12-01 10:28:10 UTC  CROP  P13 P13_c01.jpg scan_box=1162,651,1224,722 size=611x700
2026-12-01 10:28:11 UTC  CROP  P13 P13_c02.jpg scan_box=1221,659,1266,733 size=426x700
2026-12-01 10:28:11 UTC  CROP  P14 P14_c01.jpg scan_box=260,787,835,902 size=700x140
2026-12-01 10:28:11 UTC  CROP  P16 P16_c01.jpg scan_box=285,1065,706,1126 size=700x101
2026-12-01 10:28:11 UTC  CROP  P17 P17_c01.jpg scan_box=1049,1181,1660,1272 size=700x104
2026-12-01 10:28:11 UTC  CROP  P20 P20_c01.jpg scan_box=467,1417,560,1535 size=552x700
2026-12-01 10:28:12 UTC  CROP  P20 P20_c02.jpg scan_box=550,1416,924,1525 size=700x204
2026-12-01 10:28:12 UTC  CROP  P20 P20_c03.jpg scan_box=984,1398,1068,1499 size=582x700
2026-12-01 10:28:12 UTC  CROP  P22 P22_c01.jpg scan_box=719,1584,818,1682 size=700x693
2026-12-01 10:28:12 UTC  CROP  P22 P22_c02.jpg scan_box=994,1553,1319,1701 size=700x319
2026-12-01 10:28:13 UTC  CROP  P22 P22_c03.jpg scan_box=880,1573,978,1699 size=544x700
2026-12-01 10:28:13 UTC  CROP  P23 P23_c01.jpg scan_box=465,1739,535,1813 size=662x700
2026-12-01 10:28:13 UTC  CROP  P24 P24_c01.jpg scan_box=1225,1717,1282,1767 size=700x614
2026-12-01 10:28:14 UTC  CROP  P25 P25_c01.jpg scan_box=1436,1704,1529,1773 size=700x519
2026-12-01 10:28:14 UTC  CROP  P26 P26_c01.jpg scan_box=760,1887,832,1956 size=700x671
2026-12-01 10:28:14 UTC  CROP  P26 P26_c02.jpg scan_box=982,1866,1087,1952 size=700x573
2026-12-01 10:28:14 UTC  CROP  P26 P26_c03.jpg scan_box=1283,1858,1374,1955 size=657x700
2026-12-01 10:28:15 UTC  CROP  P27 P27_c01.jpg scan_box=751,1986,849,2080 size=700x671
2026-12-01 10:28:15 UTC  CROP  P27 P27_c02.jpg scan_box=1122,1990,1259,2080 size=700x460
2026-12-01 10:28:15 UTC  CROP  P27 P27_c03.jpg scan_box=1282,1989,1525,2082 size=700x268
2026-12-01 10:28:15 UTC  CROP  P28 P28_c01.jpg scan_box=15,2038,138,2150 size=700x637
2026-12-01 10:29:00 UTC  READINGS  places=28 letters=47 seen_sha256=c424a4e1ffe19ab8fc224069fa5ca4b2dd2160a0ad600ca40a28f1cba7eb72ff
2026-12-01 10:29:24 UTC  CROP  P03 P03_c02.jpg scan_box=665,118,793,282 size=546x700
2026-12-01 10:29:24 UTC  CROP  P06 P06_c02.jpg scan_box=287,308,582,374 size=700x157
2026-12-01 10:29:25 UTC  CROP  P14 P14_c02.jpg scan_box=580,790,831,879 size=700x248
2026-12-01 10:29:25 UTC  CROP  P15 P15_c01.jpg scan_box=583,934,897,1009 size=700x167
2026-12-01 10:29:25 UTC  CROP  P16 P16_c02.jpg scan_box=285,1065,848,1129 size=700x80
2026-12-01 10:29:26 UTC  CROP  P18 P18_c01.jpg scan_box=1048,1197,1661,1314 size=700x134
2026-12-01 10:29:26 UTC  CROP  P26 P26_c04.jpg scan_box=308,1903,456,1985 size=700x388
2026-12-01 10:29:26 UTC  CROP  P27 P27_c04.jpg scan_box=308,2007,430,2081 size=700x425
2026-12-01 10:30:49 UTC  APPLY  places=28 changed=9 page_sha256=551f36034f92edba98cc453ed919498563edcb1589cc244a885d084c520bf419 answers_sha256=dc41f49bce5c6af5286dd90aaaa66114b2eef204c7e4edd6b8d880b858741f1d unknown_commands=0
2026-12-01 10:30:49 UTC  DONE  all conditions hold
2026-12-01 15:21:58 UTC  DONE  all conditions hold
```
