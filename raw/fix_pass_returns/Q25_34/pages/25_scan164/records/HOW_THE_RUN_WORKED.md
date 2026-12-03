# How the run worked: Q25_34_25_164

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q25_34_25_164

Page: cote 25, scan 164. Written by tools/done.py from out/progress.log, 2026-12-03 15:20:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| mine | 20 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 12 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 17 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 24 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:13:02 UTC  PLACES  places=21 pictures=7 his=0 placed_by_map=37
2026-12-03 15:14:31 UTC  CROP  P01 P01_c01.jpg scan_box=896,147,1057,202 size=700x239
2026-12-03 15:14:31 UTC  CROP  P02 P02_c01.jpg scan_box=648,219,710,291 size=603x700
2026-12-03 15:14:32 UTC  CROP  P04 P04_c01.jpg scan_box=1243,367,1389,427 size=700x288
2026-12-03 15:14:32 UTC  CROP  P05 P05_c01.jpg scan_box=1424,356,1647,402 size=700x144 on=G01
2026-12-03 15:14:32 UTC  CROP  P06 P06_c01.jpg scan_box=801,419,1057,478 size=700x161
2026-12-03 15:14:32 UTC  CROP  P07 P07_c01.jpg scan_box=176,443,622,495 size=700x82
2026-12-03 15:14:32 UTC  CROP  P08 P08_c01.jpg scan_box=647,441,916,495 size=700x141
2026-12-03 15:14:33 UTC  CROP  P09 P09_c01.jpg scan_box=1317,435,1554,491 size=700x165
2026-12-03 15:14:33 UTC  CROP  P12 P12_c01.jpg scan_box=862,695,1000,772 size=700x391
2026-12-03 15:14:33 UTC  CROP  P15 P15_c01.jpg scan_box=276,846,403,913 size=700x369
2026-12-03 15:14:33 UTC  CROP  P16 P16_c01.jpg scan_box=708,823,805,871 size=700x346
2026-12-03 15:14:34 UTC  CROP  P18 P18_c01.jpg scan_box=1488,1042,1664,1103 size=700x243
2026-12-03 15:14:34 UTC  CROP  P20 P20_c01.jpg scan_box=190,1120,250,1194 size=568x700
2026-12-03 15:14:34 UTC  CROP  P21 P21_c01.jpg scan_box=185,1270,293,1336 size=700x428
2026-12-03 15:14:34 UTC  CROP  P26 P26_c01.jpg scan_box=865,1465,1111,1538 size=700x208
2026-12-03 15:14:35 UTC  CROP  P28 P28_c01.jpg scan_box=1157,1461,1274,1538 size=700x461
2026-12-03 15:14:35 UTC  CROP  P28 P28_c02.jpg scan_box=1246,1463,1387,1545 size=700x407
2026-12-03 15:14:35 UTC  CROP  P29 P29_c01.jpg scan_box=1344,1533,1627,1603 size=700x173
2026-12-03 15:14:36 UTC  CROP  P31 P31_c01.jpg scan_box=1265,1601,1422,1678 size=700x343
2026-12-03 15:14:36 UTC  CROP  P33 P33_c01.jpg scan_box=1023,1846,1130,1904 size=700x379
2026-12-03 15:14:36 UTC  CROP  P36 P36_c01.jpg scan_box=900,1988,979,2051 size=700x558
2026-12-03 15:14:37 UTC  CROP  P37 P37_c01.jpg scan_box=1434,1989,1634,2056 size=700x234
2026-12-03 15:16:01 UTC  READINGS  places=21 letters=21 seen_sha256=eeda64362c13c5bf9ade16aa63ba2f535c0962a6a98ea68610a0cb086868d014
2026-12-03 15:18:02 UTC  CROP  X01 X01_c01.jpg scan_box=535,142,697,212 size=700x302 on=G01
2026-12-03 15:18:02 UTC  CROP  X03 X03_c01.jpg scan_box=1220,1987,1335,2055 size=700x414 on=G07
2026-12-03 15:19:02 UTC  CROP  X04 X04_c01.jpg scan_box=1442,1991,1521,2050 size=700x523 on=G07
2026-12-03 15:20:08 UTC  APPLY  places=21 changed=24 page_sha256=dfa9a172298f74f6e3c679bf92e07afc8c486c7738c70ea8a699d15a969b53b0 answers_sha256=b7645f408c4ea7517f95550a12d689c374df5fb5faf574f2ccaf66aa12c77f13 unknown_commands=1
2026-12-03 15:20:08 UTC  DONE  all conditions hold
```
