# How the run worked: Q157x5a_06_157-5_556

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_06_157-5_556

Page: cote 157-5, scan 556. Written by tools/done.py from out/progress.log, 2026-12-03 15:34:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:29:55 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=21
2026-12-03 15:30:45 UTC  CROP  P01 P01_c01.jpg scan_box=244,163,392,250 size=700x411
2026-12-03 15:30:46 UTC  CROP  P02 P02_c01.jpg scan_box=418,376,739,466 size=700x196
2026-12-03 15:30:46 UTC  CROP  P02 P02_c02.jpg scan_box=854,333,1265,427 size=700x160
2026-12-03 15:30:46 UTC  CROP  P04 P04_c01.jpg scan_box=1509,411,1646,522 size=700x567
2026-12-03 15:30:46 UTC  CROP  P06 P06_c01.jpg scan_box=447,1094,1053,1239 size=700x167
2026-12-03 15:30:47 UTC  CROP  P11 P11_c01.jpg scan_box=787,1412,1162,1534 size=700x228
2026-12-03 15:30:47 UTC  CROP  P14 P14_c01.jpg scan_box=1354,1480,1672,1602 size=700x269
2026-12-03 15:30:47 UTC  CROP  P15 P15_c01.jpg scan_box=1208,1692,1336,1781 size=700x487 on=G04
2026-12-03 15:30:48 UTC  CROP  P16 P16_c01.jpg scan_box=1324,1784,1452,1853 size=700x377
2026-12-03 15:30:48 UTC  CROP  P17 P17_c01.jpg scan_box=836,1884,1269,2009 size=700x202
2026-12-03 15:30:48 UTC  CROP  P19 P19_c01.jpg scan_box=432,2110,953,2259 size=700x200
2026-12-03 15:30:49 UTC  CROP  P20 P20_c01.jpg scan_box=1161,2084,1275,2176 size=700x565
2026-12-03 15:30:49 UTC  CROP  P21 P21_c01.jpg scan_box=1283,2192,1640,2276 size=700x165
2026-12-03 15:31:36 UTC  CROP  P14 P14_c02.jpg scan_box=1605,1503,1673,1594 size=523x700
2026-12-03 15:31:36 UTC  CROP  P19 P19_c02.jpg scan_box=640,2124,757,2220 size=700x574
2026-12-03 15:32:06 UTC  READINGS  places=12 letters=12 seen_sha256=63283a9d06189759026165131bb3a9c47ac2adb75143debd675ad84219230cdd
2026-12-03 15:33:31 UTC  CROP  P02 P02_c03.jpg scan_box=284,393,402,455 size=700x368
2026-12-03 15:33:32 UTC  CROP  X01 X01_c01.jpg scan_box=416,1441,780,1547 size=700x204 on=G03
2026-12-03 15:34:44 UTC  APPLY  places=12 changed=9 page_sha256=ca238d307e12d466c0fad5ec8c3fda8caa38233fd35a9de56ca6d2f83e5001b5 answers_sha256=edeb68ab104c168653cfa86118f065baac45c8db3d8adfe1db15f3a984f2b9a5 unknown_commands=0
2026-12-03 15:34:44 UTC  DONE  all conditions hold
```
