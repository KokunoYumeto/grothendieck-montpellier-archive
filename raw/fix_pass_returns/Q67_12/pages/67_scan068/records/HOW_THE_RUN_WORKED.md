# How the run worked: Q67_12_67_068

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q67_12_67_068

Page: cote 67, scan 68. Written by tools/done.py from out/progress.log, 2026-12-02 12:49:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 11 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 7 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:25:45 UTC  PLACES  places=17 pictures=4 his=0 placed_by_map=25
2026-12-02 12:26:39 UTC  CROP  P02 P02_c01.jpg scan_box=355,235,441,280 size=700x366
2026-12-02 12:26:39 UTC  CROP  P03 P03_c01.jpg scan_box=1055,361,1194,473 size=700x564
2026-12-02 12:26:40 UTC  CROP  P04 P04_c01.jpg scan_box=1419,410,1658,497 size=700x255
2026-12-02 12:26:40 UTC  CROP  P07 P07_c01.jpg scan_box=1314,612,1638,754 size=700x307
2026-12-02 12:26:40 UTC  CROP  P08 P08_c01.jpg scan_box=1493,748,1646,857 size=700x499
2026-12-02 12:26:40 UTC  CROP  P09 P09_c01.jpg scan_box=224,882,403,969 size=700x340
2026-12-02 12:26:41 UTC  CROP  P10 P10_c01.jpg scan_box=225,822,693,887 size=700x97
2026-12-02 12:26:41 UTC  CROP  P11 P11_c01.jpg scan_box=228,976,503,1067 size=700x232
2026-12-02 12:26:41 UTC  CROP  P12 P12_c01.jpg scan_box=564,962,984,1054 size=700x153
2026-12-02 12:26:41 UTC  CROP  P14 P14_c01.jpg scan_box=188,1284,1349,1407 size=700x74
2026-12-02 12:26:42 UTC  CROP  P15 P15_c01.jpg scan_box=1270,1352,1541,1444 size=700x238
2026-12-02 12:26:42 UTC  CROP  P17 P17_c01.jpg scan_box=780,1410,1043,1530 size=700x319
2026-12-02 12:26:42 UTC  CROP  P20 P20_c01.jpg scan_box=575,1654,677,1741 size=700x597
2026-12-02 12:26:42 UTC  CROP  P21 P21_c01.jpg scan_box=813,1951,1121,2059 size=700x245
2026-12-02 12:26:43 UTC  CROP  P22 P22_c01.jpg scan_box=260,2102,537,2205 size=700x260
2026-12-02 12:26:43 UTC  CROP  P23 P23_c01.jpg scan_box=675,2095,778,2152 size=700x387
2026-12-02 12:26:43 UTC  CROP  X01 X01_c01.jpg scan_box=918,2251,1112,2320 size=700x249 on=G04
2026-12-02 12:28:35 UTC  CROP  P10 P10_c02.jpg scan_box=506,818,689,884 size=700x252
2026-12-02 12:28:36 UTC  CROP  P14 P14_c02.jpg scan_box=750,1280,1355,1383 size=700x119
2026-12-02 12:28:57 UTC  READINGS  places=17 letters=33 seen_sha256=cb2d39b46af1cfac85b5b4b7f80460e31ae03ca687e7a6d4f54e0e23d8114b23
2026-12-02 12:32:22 UTC  APPLY  places=17 changed=9 page_sha256=5cde1d7306dbfbd3a359351b2208ab8a899428231a74d9522a7ea0809efa7a7e answers_sha256=09226ca6df2852b62eee314104241caf0995adadcfbd0c2ea44966a937899404 unknown_commands=0
2026-12-02 12:32:22 UTC  DONE  all conditions hold
2026-12-02 12:49:18 UTC  DONE  all conditions hold
```
