# How the run worked: Q14_13_14_095

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_13_14_095

Page: cote 14, scan 95. Written by tools/done.py from out/progress.log, 2026-12-02 13:11:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 7 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 1 |
| SENSE | 5 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 8 |
| low | 3 |
| medium | 10 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:57:35 UTC  PLACES  places=21 pictures=6 his=0 placed_by_map=27
2026-12-02 12:59:28 UTC  CROP  P01 P01_c01.jpg scan_box=1203,180,1291,257 size=700x612
2026-12-02 12:59:29 UTC  CROP  P04 P04_c01.jpg scan_box=277,388,371,446 size=700x432
2026-12-02 12:59:29 UTC  CROP  P05 P05_c01.jpg scan_box=264,576,481,672 size=700x310
2026-12-02 12:59:30 UTC  CROP  P06 P06_c01.jpg scan_box=737,660,1377,751 size=700x100
2026-12-02 12:59:31 UTC  CROP  P06 P06_c02.jpg scan_box=1434,570,1656,667 size=700x306
2026-12-02 12:59:31 UTC  CROP  P09 P09_c01.jpg scan_box=1350,814,1564,878 size=700x209
2026-12-02 12:59:32 UTC  CROP  P10 P10_c01.jpg scan_box=304,1049,747,1144 size=700x150
2026-12-02 12:59:33 UTC  CROP  P11 P11_c01.jpg scan_box=302,1146,530,1242 size=700x295
2026-12-02 12:59:35 UTC  CROP  P11 P11_c02.jpg scan_box=1013,1069,1371,1189 size=700x235
2026-12-02 12:59:36 UTC  CROP  P12 P12_c01.jpg scan_box=326,1260,535,1332 size=700x241
2026-12-02 12:59:36 UTC  CROP  P13 P13_c01.jpg scan_box=1042,1230,1194,1307 size=700x355
2026-12-02 12:59:37 UTC  CROP  P14 P14_c01.jpg scan_box=775,1316,1101,1420 size=700x223
2026-12-02 12:59:38 UTC  CROP  P16 P16_c01.jpg scan_box=428,1443,527,1506 size=700x445
2026-12-02 12:59:39 UTC  CROP  P17 P17_c01.jpg scan_box=592,1420,737,1487 size=700x323
2026-12-02 12:59:40 UTC  CROP  P18 P18_c01.jpg scan_box=1519,1459,1637,1529 size=700x415
2026-12-02 12:59:41 UTC  CROP  P19 P19_c01.jpg scan_box=415,1667,614,1773 size=700x373
2026-12-02 12:59:41 UTC  CROP  P21 P21_c01.jpg scan_box=1363,1613,1529,1689 size=700x320 on=G04
2026-12-02 12:59:42 UTC  CROP  P23 P23_c01.jpg scan_box=887,1720,1255,1791 size=700x135
2026-12-02 12:59:43 UTC  CROP  P24 P24_c01.jpg scan_box=732,1828,945,1885 size=700x187
2026-12-02 12:59:43 UTC  CROP  P25 P25_c01.jpg scan_box=651,2003,862,2075 size=700x239
2026-12-02 12:59:44 UTC  CROP  P26 P26_c01.jpg scan_box=1300,2029,1666,2091 size=700x119
2026-12-02 12:59:45 UTC  CROP  P27 P27_c01.jpg scan_box=515,2093,642,2141 size=700x265
2026-12-02 12:59:46 UTC  CROP  P28 P28_c01.jpg scan_box=37,829,302,1126 size=625x700
2026-12-02 13:01:34 UTC  CROP  X01 X01_c01.jpg scan_box=326,1607,544,1704 size=700x311 on=G04
2026-12-02 13:01:34 UTC  CROP  X02 X02_c01.jpg scan_box=1521,1277,1615,1363 size=700x640 on=G03
2026-12-02 13:04:00 UTC  READINGS  places=21 letters=38 seen_sha256=0612d6516d4f18e83a60dfd92a0e66809458f28426ac831eeebb4e2c9b897fab
2026-12-02 13:08:49 UTC  APPLY  places=21 changed=14 page_sha256=b05a6633566dedcfbdac0318bb39e8c47c8de9c7c8baca88684d3238dbcbcfd2 answers_sha256=3f5db922c80b839e3bd24ec028476036eda3fd49ed7151474712ae2152222912 unknown_commands=0
2026-12-02 13:08:50 UTC  DONE  all conditions hold
2026-12-02 13:10:29 UTC  APPLY  places=21 changed=14 page_sha256=b05a6633566dedcfbdac0318bb39e8c47c8de9c7c8baca88684d3238dbcbcfd2 answers_sha256=2f849c3f6e52e227c3daa85e377ee053c65f2d7e7d87697b49d8208c461e10a6 unknown_commands=0
2026-12-02 13:10:29 UTC  DONE  all conditions hold
2026-12-02 13:11:50 UTC  DONE  all conditions hold
```
