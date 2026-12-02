# How the run worked: Q56_06_56_014

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q56_06_56_014

Page: cote 56, scan 14. Written by tools/done.py from out/progress.log, 2026-12-02 12:59:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 14 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 5 |
| PLAIN | 2 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 20 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:40:14 UTC  PLACES  places=25 pictures=6 his=0 placed_by_map=28
2026-12-02 12:41:39 UTC  CROP  P01 P01_c01.jpg scan_box=1590,21,1660,84 size=700x630
2026-12-02 12:41:39 UTC  CROP  P02 P02_c01.jpg scan_box=535,153,696,240 size=700x378
2026-12-02 12:41:39 UTC  CROP  P03 P03_c01.jpg scan_box=1061,191,1432,257 size=700x125
2026-12-02 12:41:40 UTC  CROP  P05 P05_c01.jpg scan_box=975,470,1114,524 size=700x272
2026-12-02 12:41:40 UTC  CROP  P06 P06_c01.jpg scan_box=944,550,1167,609 size=700x185
2026-12-02 12:41:40 UTC  CROP  P08 P08_c01.jpg scan_box=254,628,489,699 size=700x211
2026-12-02 12:41:40 UTC  CROP  P09 P09_c01.jpg scan_box=1194,628,1273,692 size=700x567
2026-12-02 12:41:41 UTC  CROP  P10 P10_c01.jpg scan_box=1558,704,1674,759 size=700x332
2026-12-02 12:41:41 UTC  CROP  P11 P11_c01.jpg scan_box=759,761,824,836 size=607x700
2026-12-02 12:41:41 UTC  CROP  P12 P12_c01.jpg scan_box=896,761,966,836 size=653x700
2026-12-02 12:41:41 UTC  CROP  P13 P13_c01.jpg scan_box=812,829,948,887 size=700x299
2026-12-02 12:41:42 UTC  CROP  P14 P14_c01.jpg scan_box=996,831,1074,885 size=700x485
2026-12-02 12:41:42 UTC  CROP  P15 P15_c01.jpg scan_box=572,869,1069,927 size=700x82
2026-12-02 12:41:42 UTC  CROP  P15 P15_c02.jpg scan_box=1055,868,1446,922 size=700x97
2026-12-02 12:41:42 UTC  CROP  P16 P16_c01.jpg scan_box=1289,929,1545,1001 size=700x197
2026-12-02 12:41:43 UTC  CROP  P17 P17_c01.jpg scan_box=587,1308,888,1383 size=700x174
2026-12-02 12:41:43 UTC  CROP  P18 P18_c01.jpg scan_box=440,1448,604,1514 size=700x282
2026-12-02 12:41:44 UTC  CROP  P18 P18_c02.jpg scan_box=1213,1466,1293,1530 size=700x560
2026-12-02 12:41:44 UTC  CROP  P19 P19_c01.jpg scan_box=388,1517,467,1591 size=700x656
2026-12-02 12:41:44 UTC  CROP  P20 P20_c01.jpg scan_box=849,1656,925,1728 size=700x663
2026-12-02 12:41:44 UTC  CROP  P21 P21_c01.jpg scan_box=1001,1675,1138,1730 size=700x281
2026-12-02 12:41:45 UTC  CROP  P22 P22_c01.jpg scan_box=1482,1803,1548,1863 size=700x636
2026-12-02 12:41:45 UTC  CROP  P23 P23_c01.jpg scan_box=1566,1821,1665,1873 size=700x368
2026-12-02 12:41:45 UTC  CROP  P23 P23_c02.jpg scan_box=261,1865,534,1939 size=700x190
2026-12-02 12:41:45 UTC  CROP  P24 P24_c01.jpg scan_box=399,1893,602,1950 size=700x197
2026-12-02 12:41:46 UTC  CROP  P26 P26_c01.jpg scan_box=1230,1889,1414,1944 size=700x209
2026-12-02 12:41:46 UTC  CROP  P27 P27_c01.jpg scan_box=260,1950,419,2014 size=700x282
2026-12-02 12:41:46 UTC  CROP  P28 P28_c01.jpg scan_box=800,2009,885,2075 size=700x544
2026-12-02 12:44:31 UTC  READINGS  places=25 letters=47 seen_sha256=d79388ec45db93fa52fc59bf2a5e7ff47ceffbcbef59e4a1f39687fb870afbe1
2026-12-02 12:46:50 UTC  CROP  X02 X02_c01.jpg scan_box=258,397,642,453 size=700x102 on=G01
2026-12-02 12:46:51 UTC  CROP  X01 X01_c01.jpg scan_box=374,774,601,830 size=700x173 on=G02
2026-12-02 12:48:49 UTC  APPLY  places=25 changed=16 page_sha256=f6bab4931011dd58aae66402b1eb5af3992fa1fc5ee95ad10838a88fca0c9a43 answers_sha256=2e7756ae035adddf88f6d6928f1862f3c618b499d61b4f6d61e0ed26a91680cb unknown_commands=0
2026-12-02 12:48:50 UTC  DONE  all conditions hold
2026-12-02 12:52:05 UTC  APPLY  places=25 changed=16 page_sha256=f6bab4931011dd58aae66402b1eb5af3992fa1fc5ee95ad10838a88fca0c9a43 answers_sha256=9345b45029ebb9caad3b6154f3e0df226d1f9bf868ffd5cc12298551b96a0164 unknown_commands=0
2026-12-02 12:52:05 UTC  DONE  all conditions hold
2026-12-02 12:59:22 UTC  DONE  all conditions hold
```
