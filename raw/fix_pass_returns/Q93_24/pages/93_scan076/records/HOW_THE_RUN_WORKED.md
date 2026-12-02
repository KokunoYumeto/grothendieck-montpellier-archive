# How the run worked: Q93_24_93_076

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_24_93_076

Page: cote 93, scan 76. Written by tools/done.py from out/progress.log, 2026-12-02 09:12:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 7 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 13 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:50:36 UTC  PLACES  places=20 pictures=5 his=0 placed_by_map=36
2026-12-02 08:51:59 UTC  CROP  P05 P05_c01.jpg scan_box=1227,123,1439,188 size=700x215
2026-12-02 08:51:59 UTC  CROP  P07 P07_c01.jpg scan_box=1301,190,1483,259 size=700x265
2026-12-02 08:51:59 UTC  CROP  P08 P08_c01.jpg scan_box=1237,248,1481,327 size=700x227
2026-12-02 08:51:59 UTC  CROP  P09 P09_c01.jpg scan_box=752,299,848,348 size=700x357
2026-12-02 08:52:00 UTC  CROP  P11 P11_c01.jpg scan_box=832,346,1189,420 size=700x145
2026-12-02 08:52:00 UTC  CROP  P13 P13_c01.jpg scan_box=923,432,1228,524 size=700x211
2026-12-02 08:52:00 UTC  CROP  P14 P14_c01.jpg scan_box=297,462,682,576 size=700x207 on=page.jpg
2026-12-02 08:52:00 UTC  CROP  P15 P15_c01.jpg scan_box=216,561,345,664 size=700x559 on=page.jpg
2026-12-02 08:52:00 UTC  CROP  P19 P19_c01.jpg scan_box=212,715,480,800 size=700x222 on=page.jpg
2026-12-02 08:52:01 UTC  CROP  P21 P21_c01.jpg scan_box=1144,715,1463,792 size=700x169 on=page.jpg
2026-12-02 08:52:01 UTC  CROP  P22 P22_c01.jpg scan_box=605,856,739,926 size=700x366
2026-12-02 08:52:01 UTC  CROP  P22 P22_c02.jpg scan_box=878,859,1093,972 size=700x368
2026-12-02 08:52:01 UTC  CROP  P23 P23_c01.jpg scan_box=783,985,979,1041 size=700x200
2026-12-02 08:52:01 UTC  CROP  P24 P24_c01.jpg scan_box=449,1050,600,1145 size=700x440
2026-12-02 08:52:01 UTC  CROP  P25 P25_c01.jpg scan_box=1273,1049,1427,1135 size=700x391
2026-12-02 08:52:01 UTC  CROP  P26 P26_c01.jpg scan_box=814,1155,938,1212 size=700x322
2026-12-02 08:52:02 UTC  CROP  P28 P28_c01.jpg scan_box=311,1339,686,1457 size=700x220 on=page.jpg
2026-12-02 08:52:02 UTC  CROP  P30 P30_c01.jpg scan_box=291,1493,576,1563 size=700x172
2026-12-02 08:52:02 UTC  CROP  P32 P32_c01.jpg scan_box=718,1575,887,1717 size=700x588
2026-12-02 08:52:02 UTC  CROP  P32 P32_c02.jpg scan_box=977,1597,1237,1703 size=700x285
2026-12-02 08:52:02 UTC  CROP  P33 P33_c01.jpg scan_box=1018,1775,1194,1852 size=700x306
2026-12-02 08:52:02 UTC  CROP  P36 P36_c01.jpg scan_box=776,2135,1004,2205 size=700x215
2026-12-02 08:52:02 UTC  CROP  P36 P36_c02.jpg scan_box=1003,2131,1101,2190 size=700x421
2026-12-02 08:52:03 UTC  CROP  X01 X01_c01.jpg scan_box=858,30,951,130 size=651x700 on=G01
2026-12-02 08:53:26 UTC  READINGS  places=20 letters=37 seen_sha256=c50e4ea1b5a779811130736029f7689f1300879d7b71fde1058fefb6ae1dc52d
2026-12-02 08:54:24 UTC  CROP  P28 P28_c02.jpg scan_box=190,1339,854,1413 size=700x78 on=page.jpg
2026-12-02 08:54:25 UTC  CROP  X02 X02_c01.jpg scan_box=1133,1408,1485,1497 size=700x177 on=page.jpg
2026-12-02 08:54:25 UTC  CROP  P19 P19_c02.jpg scan_box=366,715,576,803 size=700x293 on=page.jpg
2026-12-02 08:57:24 UTC  APPLY  places=20 changed=15 page_sha256=814ffc54199ae65573451e8977339fe437c3304cb1f8a0d978e64ecb4a728aa3 answers_sha256=1c58360634066c4721e271c897dc2a5ca6350c03d1a6308cfe84671b7b06f93a unknown_commands=0
2026-12-02 08:57:24 UTC  DONE  all conditions hold
2026-12-02 09:12:29 UTC  DONE  all conditions hold
```
