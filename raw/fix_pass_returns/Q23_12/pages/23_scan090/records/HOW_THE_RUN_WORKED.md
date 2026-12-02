# How the run worked: Q23_12_23_090

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q23_12_23_090

Page: cote 23, scan 90. Written by tools/done.py from out/progress.log, 2026-12-02 12:08:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 2 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 9 |
| low | 5 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:53:32 UTC  PLACES  places=19 pictures=4 his=0 placed_by_map=21
2026-12-02 11:55:52 UTC  CROP  P01 P01_c01.jpg scan_box=447,49,620,121 size=700x291
2026-12-02 11:55:52 UTC  CROP  P02 P02_c01.jpg scan_box=451,140,822,324 size=700x347
2026-12-02 11:55:53 UTC  CROP  P02 P02_c02.jpg scan_box=1142,140,1454,252 size=700x251
2026-12-02 11:55:53 UTC  CROP  P03 P03_c01.jpg scan_box=538,343,1017,422 size=700x115
2026-12-02 11:55:53 UTC  CROP  P05 P05_c01.jpg scan_box=949,462,1233,539 size=700x190
2026-12-02 11:55:53 UTC  CROP  P06 P06_c01.jpg scan_box=559,609,887,737 size=700x273
2026-12-02 11:55:53 UTC  CROP  P07 P07_c01.jpg scan_box=491,766,811,980 size=700x468
2026-12-02 11:55:53 UTC  CROP  P08 P08_c01.jpg scan_box=574,1084,969,1244 size=700x284
2026-12-02 11:55:54 UTC  CROP  P09 P09_c01.jpg scan_box=471,1254,1099,1354 size=700x111
2026-12-02 11:55:54 UTC  CROP  P10 P10_c01.jpg scan_box=571,1359,1137,1519 size=700x198
2026-12-02 11:55:54 UTC  CROP  P11 P11_c01.jpg scan_box=405,1653,607,1773 size=700x416
2026-12-02 11:55:54 UTC  CROP  P13 P13_c01.jpg scan_box=1241,1630,1401,1719 size=700x389
2026-12-02 11:55:55 UTC  CROP  P17 P17_c01.jpg scan_box=1242,1790,1628,1937 size=700x267 on=G04
2026-12-02 11:55:55 UTC  CROP  P18 P18_c01.jpg scan_box=167,1754,470,2045 size=700x672 on=G04
2026-12-02 11:55:55 UTC  CROP  P19 P19_c01.jpg scan_box=571,1911,945,2027 size=700x217
2026-12-02 11:55:55 UTC  CROP  P20 P20_c01.jpg scan_box=495,2011,963,2117 size=700x159
2026-12-02 11:55:55 UTC  CROP  P20 P20_c02.jpg scan_box=1035,1972,1579,2082 size=700x142
2026-12-02 11:55:55 UTC  CROP  P20 P20_c03.jpg scan_box=1030,2079,1593,2178 size=700x123
2026-12-02 11:55:56 UTC  CROP  P21 P21_c01.jpg scan_box=942,1668,1535,1949 size=700x332
2026-12-02 11:57:18 UTC  CROP  P21 P21_c02.jpg scan_box=1296,909,1660,1345 size=584x700 on=G03
2026-12-02 11:57:18 UTC  CROP  P23 P23_c01.jpg scan_box=659,435,890,969 size=303x700 on=G02
2026-12-02 11:57:18 UTC  CROP  P24 P24_c01.jpg scan_box=911,436,1162,966 size=332x700 on=G02
2026-12-02 11:57:19 UTC  CROP  P25 P25_c01.jpg scan_box=1329,19,1684,423 size=615x700 on=G01
2026-12-02 11:59:15 UTC  READINGS  places=19 letters=34 seen_sha256=f45504fb1c13ebf158eb3f346f4008eb10901c51b9e584a05b0f257fc5f018a8
2026-12-02 12:00:52 UTC  CROP  P20 P20_c04.jpg scan_box=1438,2084,1557,2162 size=700x459
2026-12-02 12:00:52 UTC  CROP  P24 P24_c02.jpg scan_box=1033,1720,1289,2033 size=573x700 on=G04
2026-12-02 12:00:52 UTC  CROP  P25 P25_c02.jpg scan_box=1571,0,1772,705 size=200x700 on=page.jpg
2026-12-02 12:03:04 UTC  CROP  X01 X01_c01.jpg scan_box=805,517,1344,613 size=700x125 on=G02
2026-12-02 12:05:05 UTC  APPLY  places=19 changed=9 page_sha256=89deeffb3b95a82d0a69d226856d3a76696c70c8446812093b77e7823ec9b3c3 answers_sha256=04a2d3c7ee6a358ac9106abab9df9a0f5b191d3aceaaef9e8d9efa1c8714185c unknown_commands=0
2026-12-02 12:05:05 UTC  DONE  all conditions hold
2026-12-02 12:08:11 UTC  DONE  all conditions hold
```
