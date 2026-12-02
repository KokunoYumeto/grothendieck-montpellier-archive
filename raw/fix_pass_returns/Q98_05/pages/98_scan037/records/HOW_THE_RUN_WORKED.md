# How the run worked: Q98_05_98_037

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q98_05_98_037

Page: cote 98, scan 37. Written by tools/done.py from out/progress.log, 2026-12-02 12:09:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 14 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 11 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:56:46 UTC  PLACES  places=20 pictures=5 his=0 placed_by_map=23
2026-12-02 11:58:53 UTC  CROP  P01 P01_c01.jpg scan_box=298,80,566,180 size=700x261 on=page.jpg
2026-12-02 11:58:53 UTC  CROP  P03 P03_c01.jpg scan_box=1408,103,1507,177 size=700x523
2026-12-02 11:58:54 UTC  CROP  P04 P04_c01.jpg scan_box=325,180,399,258 size=664x700
2026-12-02 11:58:54 UTC  CROP  P05 P05_c01.jpg scan_box=407,204,509,254 size=700x343
2026-12-02 11:58:54 UTC  CROP  P07 P07_c01.jpg scan_box=476,285,818,391 size=700x217
2026-12-02 11:58:54 UTC  CROP  P07 P07_c02.jpg scan_box=814,286,1281,393 size=700x160
2026-12-02 11:58:54 UTC  CROP  P08 P08_c01.jpg scan_box=672,737,858,795 size=700x218
2026-12-02 11:58:55 UTC  CROP  P09 P09_c01.jpg scan_box=907,722,990,804 size=700x692
2026-12-02 11:58:55 UTC  CROP  P11 P11_c01.jpg scan_box=1092,774,1604,874 size=700x137
2026-12-02 11:58:55 UTC  CROP  P12 P12_c01.jpg scan_box=1266,902,1526,986 size=700x226
2026-12-02 11:58:55 UTC  CROP  P12 P12_c02.jpg scan_box=383,971,1064,1107 size=700x140
2026-12-02 11:58:55 UTC  CROP  P12 P12_c03.jpg scan_box=400,1107,889,1289 size=700x261
2026-12-02 11:58:55 UTC  CROP  P13 P13_c01.jpg scan_box=1516,1228,1657,1315 size=700x432
2026-12-02 11:58:56 UTC  CROP  P14 P14_c01.jpg scan_box=437,1416,672,1503 size=700x259
2026-12-02 11:58:56 UTC  CROP  P15 P15_c01.jpg scan_box=816,1514,986,1597 size=700x342
2026-12-02 11:58:56 UTC  CROP  P16 P16_c01.jpg scan_box=1169,1503,1439,1596 size=700x241
2026-12-02 11:58:56 UTC  CROP  P19 P19_c01.jpg scan_box=594,1963,693,2019 size=700x396
2026-12-02 11:58:57 UTC  CROP  P20 P20_c01.jpg scan_box=1082,1928,1287,2006 size=700x266
2026-12-02 11:58:57 UTC  CROP  P21 P21_c01.jpg scan_box=1285,1903,1553,2003 size=700x261
2026-12-02 11:58:57 UTC  CROP  P22 P22_c01.jpg scan_box=380,2010,737,2097 size=700x171
2026-12-02 11:58:57 UTC  CROP  P24 P24_c01.jpg scan_box=52,984,363,1179 size=700x439 on=G03
2026-12-02 11:58:58 UTC  CROP  P25 P25_c01.jpg scan_box=68,1359,298,1742 size=420x700
2026-12-02 12:00:31 UTC  CROP  P07 P07_c03.jpg scan_box=713,295,789,383 size=605x700
2026-12-02 12:01:09 UTC  READINGS  places=20 letters=38 seen_sha256=b5fee22fa2fc1060a4ff388725c11946a035ad6cfda059377ad735d1b7956afe
2026-12-02 12:03:07 UTC  CROP  P23 P23_c01.jpg scan_box=1068,1991,1343,2090 size=700x252 on=G05
2026-12-02 12:05:35 UTC  APPLY  places=20 changed=8 page_sha256=09fbbec09ff99bf241bfc45aeaed3830b8763ba20d2b3c6fb8e5b5fd11cb3ac5 answers_sha256=035570aa272645d14a4c9cf642a5f1c88a0c44690777b553af24712139898b3a unknown_commands=0
2026-12-02 12:05:35 UTC  DONE  all conditions hold
2026-12-02 12:09:12 UTC  DONE  all conditions hold
```
