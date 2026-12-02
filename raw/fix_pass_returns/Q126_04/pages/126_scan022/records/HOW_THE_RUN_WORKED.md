# How the run worked: Q126_04_126_022

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q126_04_126_022

Page: cote 126, scan 22. Written by tools/done.py from out/progress.log, 2026-12-02 13:02:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 5 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 10 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 15 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 14 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:36:05 UTC  PLACES  places=23 pictures=5 his=0 placed_by_map=32
2026-12-02 12:37:36 UTC  CROP  P01 P01_c01.jpg scan_box=1287,95,1441,177 size=700x373
2026-12-02 12:37:36 UTC  CROP  P03 P03_c01.jpg scan_box=1174,198,1413,289 size=700x267
2026-12-02 12:37:37 UTC  CROP  P06 P06_c01.jpg scan_box=1308,259,1667,416 size=700x306 on=page.jpg
2026-12-02 12:37:37 UTC  CROP  P07 P07_c01.jpg scan_box=351,423,574,521 size=700x308
2026-12-02 12:37:37 UTC  CROP  P08 P08_c01.jpg scan_box=1201,434,1303,533 size=700x679
2026-12-02 12:37:37 UTC  CROP  P09 P09_c01.jpg scan_box=1316,437,1508,546 size=700x397
2026-12-02 12:37:38 UTC  CROP  P10 P10_c01.jpg scan_box=883,543,1113,641 size=700x298
2026-12-02 12:37:38 UTC  CROP  P11 P11_c01.jpg scan_box=394,625,755,729 size=700x202
2026-12-02 12:37:38 UTC  CROP  P13 P13_c01.jpg scan_box=384,909,628,997 size=700x252
2026-12-02 12:37:38 UTC  CROP  P15 P15_c01.jpg scan_box=1433,902,1586,990 size=700x403
2026-12-02 12:37:39 UTC  CROP  P17 P17_c01.jpg scan_box=620,1241,933,1325 size=700x188
2026-12-02 12:37:39 UTC  CROP  P20 P20_c01.jpg scan_box=1132,1332,1485,1420 size=700x175
2026-12-02 12:37:39 UTC  CROP  P21 P21_c01.jpg scan_box=503,1447,735,1543 size=700x290
2026-12-02 12:37:39 UTC  CROP  P22 P22_c01.jpg scan_box=1160,1526,1533,1606 size=700x150
2026-12-02 12:37:40 UTC  CROP  P24 P24_c01.jpg scan_box=831,1729,946,1808 size=700x481
2026-12-02 12:37:40 UTC  CROP  P25 P25_c01.jpg scan_box=950,1741,1048,1811 size=700x500
2026-12-02 12:37:40 UTC  CROP  P26 P26_c01.jpg scan_box=653,1826,770,1941 size=700x688
2026-12-02 12:37:40 UTC  CROP  P27 P27_c01.jpg scan_box=1331,1823,1643,1924 size=700x227
2026-12-02 12:37:40 UTC  CROP  P28 P28_c01.jpg scan_box=832,1928,1095,2002 size=700x197
2026-12-02 12:37:41 UTC  CROP  P30 P30_c01.jpg scan_box=491,2017,658,2103 size=700x360 on=G04
2026-12-02 12:37:41 UTC  CROP  P31 P31_c01.jpg scan_box=666,2012,1110,2109 size=700x153
2026-12-02 12:37:41 UTC  CROP  P32 P32_c01.jpg scan_box=1497,2013,1642,2108 size=700x459
2026-12-02 12:37:41 UTC  CROP  P33 P33_c01.jpg scan_box=137,1655,424,2085 size=467x700 on=G04
2026-12-02 12:39:52 UTC  READINGS  places=23 letters=44 seen_sha256=0c9432d16b41bbc8b47023425e588a38406e926c0705255e7179218ab479be5e
2026-12-02 12:42:09 UTC  CROP  P13 P13_c02.jpg scan_box=860,1007,951,1094 size=700x669 on=G03
2026-12-02 12:42:09 UTC  CROP  P24 P24_c02.jpg scan_box=1300,1640,1379,1720 size=691x700 on=G04
2026-12-02 12:44:15 UTC  APPLY  places=23 changed=11 page_sha256=2c0ecc4567f1b62f150a7d390707b06eac38a2183085fc7d4017c30e0fd5405b answers_sha256=a6e3adfdfb72a612824e4c048c05f3e10e930d53765edbfb463c9a2b4bbacc59 unknown_commands=0
2026-12-02 12:44:15 UTC  DONE  all conditions hold
2026-12-02 12:55:41 UTC  APPLY  places=23 changed=11 page_sha256=2c0ecc4567f1b62f150a7d390707b06eac38a2183085fc7d4017c30e0fd5405b answers_sha256=d9eb507eea884337ccd786ddf62713383966a68e42f5285687f7cb50a707eaed unknown_commands=0
2026-12-02 12:55:41 UTC  DONE  all conditions hold
2026-12-02 13:02:03 UTC  DONE  all conditions hold
```
