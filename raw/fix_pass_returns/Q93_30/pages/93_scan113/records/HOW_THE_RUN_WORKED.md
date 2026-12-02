# How the run worked: Q93_30_93_113

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_30_93_113

Page: cote 93, scan 113. Written by tools/done.py from out/progress.log, 2026-12-02 09:02:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 40 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 43 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

40 places listed.

| by choice | places |
|---|---|
| a letter | 23 |
| mine | 11 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 11 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 20 |

| confidence | places |
|---|---|
| high | 31 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 19 |
| kept, on a close-up | 22 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:36:31 UTC  PLACES  places=40 pictures=5 his=0 placed_by_map=43
2026-12-02 08:38:00 UTC  CROP  P01 P01_c01.jpg scan_box=243,44,463,94 size=700x159
2026-12-02 08:38:00 UTC  CROP  P02 P02_c01.jpg scan_box=576,46,824,136 size=700x254
2026-12-02 08:38:01 UTC  CROP  P03 P03_c01.jpg scan_box=410,134,707,235 size=700x238
2026-12-02 08:38:01 UTC  CROP  P03 P03_c02.jpg scan_box=861,129,1193,211 size=700x173
2026-12-02 08:38:01 UTC  CROP  P04 P04_c01.jpg scan_box=397,236,752,317 size=700x160
2026-12-02 08:38:01 UTC  CROP  P05 P05_c01.jpg scan_box=214,343,622,459 size=700x199
2026-12-02 08:38:01 UTC  CROP  P05 P05_c02.jpg scan_box=651,338,1218,419 size=700x100
2026-12-02 08:38:02 UTC  CROP  P06 P06_c01.jpg scan_box=1259,468,1383,515 size=700x265
2026-12-02 08:38:02 UTC  CROP  P07 P07_c01.jpg scan_box=623,520,858,614 size=700x280
2026-12-02 08:38:02 UTC  CROP  P09 P09_c01.jpg scan_box=1046,617,1132,674 size=700x464
2026-12-02 08:38:02 UTC  CROP  P10 P10_c01.jpg scan_box=958,722,1068,784 size=700x395
2026-12-02 08:38:02 UTC  CROP  P11 P11_c01.jpg scan_box=1229,692,1391,774 size=700x354
2026-12-02 08:38:02 UTC  CROP  P12 P12_c01.jpg scan_box=238,831,357,888 size=700x335
2026-12-02 08:38:02 UTC  CROP  P13 P13_c01.jpg scan_box=354,815,666,875 size=700x135
2026-12-02 08:38:03 UTC  CROP  P16 P16_c01.jpg scan_box=759,1001,1294,1069 size=700x89
2026-12-02 08:38:03 UTC  CROP  P17 P17_c01.jpg scan_box=904,1048,1069,1104 size=700x238
2026-12-02 08:38:03 UTC  CROP  P18 P18_c01.jpg scan_box=592,1116,693,1186 size=700x485
2026-12-02 08:38:03 UTC  CROP  P19 P19_c01.jpg scan_box=849,1103,1026,1172 size=700x273
2026-12-02 08:38:03 UTC  CROP  P20 P20_c01.jpg scan_box=211,1217,493,1284 size=700x166
2026-12-02 08:38:04 UTC  CROP  P21 P21_c01.jpg scan_box=782,1170,1040,1267 size=700x263
2026-12-02 08:38:04 UTC  CROP  P22 P22_c01.jpg scan_box=1080,1171,1425,1262 size=700x185
2026-12-02 08:38:04 UTC  CROP  P23 P23_c01.jpg scan_box=421,1288,536,1337 size=700x298
2026-12-02 08:38:04 UTC  CROP  P24 P24_c01.jpg scan_box=427,1338,519,1385 size=700x358
2026-12-02 08:38:04 UTC  CROP  P25 P25_c01.jpg scan_box=436,1358,611,1413 size=700x220
2026-12-02 08:38:04 UTC  CROP  P26 P26_c01.jpg scan_box=586,1261,792,1391 size=700x442
2026-12-02 08:38:04 UTC  CROP  P27 P27_c01.jpg scan_box=1235,1305,1463,1362 size=700x175
2026-12-02 08:38:05 UTC  CROP  P28 P28_c01.jpg scan_box=443,1358,616,1445 size=700x352
2026-12-02 08:38:05 UTC  CROP  P29 P29_c01.jpg scan_box=848,1386,998,1437 size=700x238
2026-12-02 08:38:05 UTC  CROP  P31 P31_c01.jpg scan_box=1256,1454,1447,1503 size=700x180
2026-12-02 08:38:05 UTC  CROP  P33 P33_c01.jpg scan_box=1354,1520,1454,1570 size=700x350
2026-12-02 08:38:06 UTC  CROP  P34 P34_c01.jpg scan_box=726,1543,975,1626 size=700x233
2026-12-02 08:38:06 UTC  CROP  P36 P36_c01.jpg scan_box=1312,1563,1471,1641 size=700x343
2026-12-02 08:38:06 UTC  CROP  P37 P37_c01.jpg scan_box=494,1648,737,1708 size=700x173
2026-12-02 08:38:06 UTC  CROP  P38 P38_c01.jpg scan_box=1125,1645,1473,1722 size=700x155
2026-12-02 08:38:06 UTC  CROP  P39 P39_c01.jpg scan_box=507,1746,904,1851 size=700x185
2026-12-02 08:38:06 UTC  CROP  P39 P39_c02.jpg scan_box=1231,1746,1432,1826 size=700x279
2026-12-02 08:38:07 UTC  CROP  P41 P41_c01.jpg scan_box=401,1954,990,2043 size=700x106
2026-12-02 08:38:07 UTC  CROP  P42 P42_c01.jpg scan_box=645,2060,974,2133 size=700x155
2026-12-02 08:38:07 UTC  CROP  P43 P43_c01.jpg scan_box=1040,2042,1170,2117 size=700x404
2026-12-02 08:38:07 UTC  CROP  P44 P44_c01.jpg scan_box=1037,2037,1450,2127 size=700x153
2026-12-02 08:38:07 UTC  CROP  P46 P46_c01.jpg scan_box=97,1332,329,1454 size=700x368 on=G03
2026-12-02 08:38:07 UTC  CROP  P48 P48_c01.jpg scan_box=58,1575,306,1732 size=700x443 on=G04
2026-12-02 08:38:08 UTC  CROP  P49 P49_c01.jpg scan_box=1017,1961,1438,2122 size=700x268 on=G05
2026-12-02 08:39:29 UTC  READINGS  places=40 letters=78 seen_sha256=358e8a54ae9fce08b61acdafd8b73f8de8e71907e0b19e6039763a8ac598c8bb
2026-12-02 08:41:09 UTC  CROP  P16 P16_c02.jpg scan_box=214,1004,837,1110 size=700x119
2026-12-02 08:41:09 UTC  CROP  P49 P49_c02.jpg scan_box=60,1570,335,1738 size=700x428 on=G04
2026-12-02 08:41:09 UTC  CROP  X01 X01_c01.jpg scan_box=620,1057,913,1113 size=700x134 on=G03
2026-12-02 08:43:41 UTC  APPLY  places=40 changed=19 page_sha256=5eafca5ebbaaf89ebd1196c48941cdb3a693746a59f78565e561bb20d580688b answers_sha256=11a16c0d1876480c8903ba84bbe12794cb65eff7385114179c0ed1307801f923 unknown_commands=0
2026-12-02 08:43:41 UTC  DONE  all conditions hold
2026-12-02 08:58:11 UTC  DONE  all conditions hold
2026-12-02 09:02:32 UTC  APPLY  places=40 changed=19 page_sha256=5eafca5ebbaaf89ebd1196c48941cdb3a693746a59f78565e561bb20d580688b answers_sha256=25027eb865f63b59f54db30ec57a8b6a3d9890e1673401a241906178f8dd84a1 unknown_commands=0
2026-12-02 09:02:32 UTC  DONE  all conditions hold
2026-12-02 09:02:33 UTC  DONE  all conditions hold
```
