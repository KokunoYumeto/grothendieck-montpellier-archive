# How the run worked: Q142s_07_142_051

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q142s_07_142_051

Page: cote 142, scan 51. Written by tools/done.py from out/progress.log, 2026-12-02 15:57:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 5 |
| open | 12 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 9 |
| low | 5 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 12 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:51:03 UTC  PLACES  places=22 pictures=6 his=0 placed_by_map=26
2026-12-02 15:52:02 UTC  CROP  P01 P01_c01.jpg scan_box=336,80,860,167 size=700x116
2026-12-02 15:52:02 UTC  CROP  P01 P01_c02.jpg scan_box=1065,67,1658,248 size=700x214
2026-12-02 15:52:02 UTC  CROP  P03 P03_c01.jpg scan_box=1092,389,1210,445 size=700x332
2026-12-02 15:52:02 UTC  CROP  P04 P04_c01.jpg scan_box=476,465,842,603 size=700x264
2026-12-02 15:52:02 UTC  CROP  P04 P04_c02.jpg scan_box=1049,503,1516,589 size=700x129
2026-12-02 15:52:02 UTC  CROP  P07 P07_c01.jpg scan_box=489,811,874,896 size=700x155 on=G02
2026-12-02 15:52:03 UTC  CROP  P07 P07_c02.jpg scan_box=875,795,1649,897 size=700x92 on=G02
2026-12-02 15:52:03 UTC  CROP  P08 P08_c01.jpg scan_box=537,1006,993,1132 size=700x193
2026-12-02 15:52:03 UTC  CROP  P08 P08_c02.jpg scan_box=1224,997,1635,1086 size=700x152
2026-12-02 15:52:03 UTC  CROP  P11 P11_c01.jpg scan_box=957,1204,1303,1300 size=700x194
2026-12-02 15:52:03 UTC  CROP  P12 P12_c01.jpg scan_box=575,1306,1001,1388 size=700x135
2026-12-02 15:52:03 UTC  CROP  P12 P12_c02.jpg scan_box=1362,1255,1652,1375 size=700x290
2026-12-02 15:52:03 UTC  CROP  P13 P13_c01.jpg scan_box=1071,1381,1652,1448 size=700x81
2026-12-02 15:52:04 UTC  CROP  P16 P16_c01.jpg scan_box=288,1610,375,1676 size=700x531
2026-12-02 15:52:04 UTC  CROP  P17 P17_c01.jpg scan_box=1032,1575,1241,1651 size=700x255
2026-12-02 15:52:04 UTC  CROP  P18 P18_c01.jpg scan_box=766,1640,1289,1748 size=700x145
2026-12-02 15:52:04 UTC  CROP  P20 P20_c01.jpg scan_box=495,1777,887,1863 size=700x154
2026-12-02 15:52:27 UTC  CROP  P22 P22_c01.jpg scan_box=778,2075,1118,2154 size=700x163
2026-12-02 15:52:27 UTC  CROP  P23 P23_c01.jpg scan_box=441,2238,625,2313 size=700x285
2026-12-02 15:52:27 UTC  CROP  P24 P24_c01.jpg scan_box=1142,2228,1256,2294 size=700x405
2026-12-02 15:52:28 UTC  CROP  P25 P25_c01.jpg scan_box=1418,2197,1501,2287 size=646x700
2026-12-02 15:52:28 UTC  CROP  P26 P26_c01.jpg scan_box=1482,2217,1657,2303 size=700x344
2026-12-02 15:52:28 UTC  CROP  P29 P29_c01.jpg scan_box=15,2217,419,2329 size=700x194 on=page.jpg
2026-12-02 15:52:28 UTC  CROP  P30 P30_c01.jpg scan_box=23,314,462,717 size=700x643 on=page.jpg
2026-12-02 15:52:28 UTC  CROP  P31 P31_c01.jpg scan_box=15,625,371,1027 size=620x700 on=page.jpg
2026-12-02 15:52:28 UTC  CROP  P32 P32_c01.jpg scan_box=1204,682,1628,781 size=700x163 on=G02
2026-12-02 15:52:28 UTC  CROP  P06 P06_c01.jpg scan_box=1411,585,1581,684 size=700x408 on=G02
2026-12-02 15:53:33 UTC  CROP  P29 P29_c02.jpg scan_box=433,0,1117,386 size=700x395 on=G01
2026-12-02 15:53:33 UTC  CROP  P30 P30_c02.jpg scan_box=8,649,435,868 size=700x359 on=G02
2026-12-02 15:54:30 UTC  READINGS  places=22 letters=28 seen_sha256=8c9d5af17f63df1a1b08181304aa0ac9a9b102f5ed1b1e310eef1fdc55401f24
2026-12-02 15:57:28 UTC  APPLY  places=22 changed=9 page_sha256=e542096ec971ece92d8865054ca1bc6d2f932871bc16ca054b18bc7849c9eea4 answers_sha256=c5fd5d417d1b1b33875f3721f72af4b1ab05fabe51568178860f1f1a2dd36a7c unknown_commands=0
2026-12-02 15:57:28 UTC  DONE  all conditions hold
```
