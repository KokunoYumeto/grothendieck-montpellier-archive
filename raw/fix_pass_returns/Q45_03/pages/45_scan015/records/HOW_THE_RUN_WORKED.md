# How the run worked: Q45_03_45_015

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q45_03_45_015

Page: cote 45, scan 15. Written by tools/done.py from out/progress.log, 2026-12-03 15:05:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 3 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 9 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 9 |
| low | 5 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 10 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:00:53 UTC  PLACES  places=19 pictures=4 his=0 placed_by_map=19
2026-12-03 15:01:50 UTC  CROP  P01 P01_c01.jpg scan_box=1355,132,1474,208 size=700x447
2026-12-03 15:01:51 UTC  CROP  P02 P02_c01.jpg scan_box=1462,133,1673,222 size=700x295
2026-12-03 15:01:51 UTC  CROP  P03 P03_c01.jpg scan_box=546,203,836,283 size=700x193
2026-12-03 15:01:51 UTC  CROP  P04 P04_c01.jpg scan_box=1521,305,1674,392 size=700x398
2026-12-03 15:01:51 UTC  CROP  P05 P05_c01.jpg scan_box=1303,447,1498,528 size=700x291
2026-12-03 15:01:52 UTC  CROP  P06 P06_c01.jpg scan_box=705,540,975,628 size=700x228
2026-12-03 15:01:52 UTC  CROP  P07 P07_c01.jpg scan_box=1437,763,1648,848 size=700x282
2026-12-03 15:01:52 UTC  CROP  P08 P08_c01.jpg scan_box=918,846,1147,921 size=700x229
2026-12-03 15:01:52 UTC  CROP  P09 P09_c01.jpg scan_box=765,1119,1242,1213 size=700x138
2026-12-03 15:01:53 UTC  CROP  P10 P10_c01.jpg scan_box=1041,1188,1134,1283 size=685x700
2026-12-03 15:01:53 UTC  CROP  P11 P11_c01.jpg scan_box=1227,1171,1370,1260 size=700x436
2026-12-03 15:01:53 UTC  CROP  P12 P12_c01.jpg scan_box=1275,1276,1467,1349 size=700x266
2026-12-03 15:01:53 UTC  CROP  P14 P14_c01.jpg scan_box=343,1464,595,1553 size=700x247
2026-12-03 15:01:53 UTC  CROP  P15 P15_c01.jpg scan_box=530,1551,732,1669 size=700x409
2026-12-03 15:01:54 UTC  CROP  P16 P16_c01.jpg scan_box=1335,1544,1653,1633 size=700x196
2026-12-03 15:01:54 UTC  CROP  P17 P17_c01.jpg scan_box=941,1664,1104,1751 size=700x374
2026-12-03 15:01:54 UTC  CROP  P18 P18_c01.jpg scan_box=1230,1654,1361,1731 size=700x411
2026-12-03 15:01:54 UTC  CROP  P19 P19_c01.jpg scan_box=1214,1745,1601,1852 size=700x194
2026-12-03 15:03:08 UTC  READINGS  places=19 letters=37 seen_sha256=4a8ea431258d0fd373b127423614fb5074bcbbf144b7841a1bd435743073c4cf
2026-12-03 15:04:16 UTC  CROP  X01 X01_c01.jpg scan_box=497,853,610,929 size=700x471 on=G02
2026-12-03 15:04:17 UTC  CROP  X02 X02_c01.jpg scan_box=1216,1038,1459,1108 size=700x202 on=G02
2026-12-03 15:05:59 UTC  APPLY  places=19 changed=9 page_sha256=825c0d0f13163fad7f7899b777ed79be1251d6026af08564bbbb8067eb116b3b answers_sha256=c2014f1c0a0f6e2f6b5b8e47f821f4d6aa37df2b72f5aa124449cf25eac65417 unknown_commands=0
2026-12-03 15:05:59 UTC  DONE  all conditions hold
```
