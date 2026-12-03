# How the run worked: Q157x4_55_157-4_278

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_55_157-4_278

Page: cote 157-4, scan 278. Written by tools/done.py from out/progress.log, 2026-12-03 16:13:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 10 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| changed, without a close-up | 1 |

Changed without a close-up: X03 (none (G03 x0.68)).

## The log

```
2026-12-03 15:58:36 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=23
2026-12-03 16:00:18 UTC  CROP  P03 P03_c01.jpg scan_box=1138,204,1250,311 size=700x669
2026-12-03 16:00:18 UTC  CROP  P04 P04_c01.jpg scan_box=723,302,843,389 size=700x508
2026-12-03 16:00:18 UTC  CROP  P06 P06_c01.jpg scan_box=611,579,742,642 size=700x337
2026-12-03 16:00:19 UTC  CROP  P07 P07_c01.jpg scan_box=835,643,1128,908 size=700x633
2026-12-03 16:00:19 UTC  CROP  P13 P13_c01.jpg scan_box=1559,1293,1659,1367 size=700x518
2026-12-03 16:00:19 UTC  CROP  P14 P14_c01.jpg scan_box=737,1404,1037,1465 size=700x142
2026-12-03 16:00:19 UTC  CROP  P15 P15_c01.jpg scan_box=1034,1401,1304,1489 size=700x228
2026-12-03 16:00:20 UTC  CROP  P17 P17_c01.jpg scan_box=422,1645,658,1735 size=700x267 on=G04
2026-12-03 16:00:20 UTC  CROP  P20 P20_c01.jpg scan_box=572,1907,674,1977 size=700x480
2026-12-03 16:00:20 UTC  CROP  P21 P21_c01.jpg scan_box=300,2018,571,2099 size=700x209
2026-12-03 16:00:20 UTC  CROP  P22 P22_c01.jpg scan_box=598,2150,717,2237 size=700x512
2026-12-03 16:00:20 UTC  CROP  P23 P23_c01.jpg scan_box=1211,2033,1547,2211 size=700x371
2026-12-03 16:00:21 UTC  CROP  P24 P24_c01.jpg scan_box=45,1528,332,1821 size=686x700
2026-12-03 16:00:21 UTC  CROP  P24 P24_c02.jpg scan_box=47,1744,322,2115 size=519x700
2026-12-03 16:00:21 UTC  CROP  P24 P24_c03.jpg scan_box=279,1467,532,1734 size=663x700
2026-12-03 16:00:21 UTC  CROP  X01 X01_c01.jpg scan_box=835,392,929,448 size=700x417 on=G01
2026-12-03 16:03:19 UTC  CROP  P15 P15_c02.jpg scan_box=434,1428,681,1561 size=700x377
2026-12-03 16:03:56 UTC  READINGS  places=13 letters=13 seen_sha256=de747b938618a55c0c4848a4b2705f92764e3c11a6148df9f7559841a3e098c2
2026-12-03 16:07:44 UTC  CROP  X02 X02_c01.jpg scan_box=304,1572,456,1665 size=700x428 on=M01
2026-12-03 16:09:07 UTC  APPLY  places=13 changed=16 page_sha256=c5a987d896a26ac09dd7cb958e4111b9a7bf9090ed0eae45a37f330ffc8c67ad answers_sha256=7514412a86adf5ff2504e602c56bbb6e32bfda8332dffa5615cf29c93852b804 unknown_commands=0
2026-12-03 16:09:07 UTC  DONE  all conditions hold
2026-12-03 16:13:51 UTC  DONE  all conditions hold
```
