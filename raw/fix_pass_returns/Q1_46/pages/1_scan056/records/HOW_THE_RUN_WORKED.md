# How the run worked: Q1_46_1_056

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q1_46_1_056

Page: cote 1, scan 56. Written by tools/done.py from out/progress.log, 2026-12-02 08:47:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 47 place pictures, 8 `_his` pictures |
| step 2, cut with crop.py | 46 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

47 places listed.

| by choice | places |
|---|---|
| a letter | 29 |
| mine | 4 |
| open | 14 |

| decided by | places |
|---|---|
| HIS | 1 |
| INK | 11 |
| PAGE | 2 |
| SENSE | 3 |
| SKELETON | 10 |
| STROKE | 20 |

| confidence | places |
|---|---|
| high | 32 |
| low | 8 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 31 |
| kept, without a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:03:09 UTC  PLACES  places=47 pictures=7 his=8 placed_by_map=57
2026-12-02 08:05:32 UTC  CROP  P01 P01_c01.jpg scan_box=158,28,387,98 size=700x214
2026-12-02 08:05:32 UTC  CROP  P02 P02_c01.jpg scan_box=539,8,634,82 size=700x545
2026-12-02 08:05:32 UTC  CROP  P06 P06_c01.jpg scan_box=1141,113,1230,167 size=700x425
2026-12-02 08:05:32 UTC  CROP  P07 P07_c01.jpg scan_box=451,156,603,222 size=700x304
2026-12-02 08:05:33 UTC  CROP  P10 P10_c01.jpg scan_box=210,311,373,358 size=700x202
2026-12-02 08:05:33 UTC  CROP  P11 P11_c01.jpg scan_box=471,295,606,354 size=700x306
2026-12-02 08:05:33 UTC  CROP  P13 P13_c01.jpg scan_box=1033,312,1606,375 size=700x77
2026-12-02 08:05:33 UTC  CROP  P14 P14_c01.jpg scan_box=1132,355,1614,437 size=700x119
2026-12-02 08:05:33 UTC  CROP  P15 P15_c01.jpg scan_box=1000,424,1307,513 size=700x203
2026-12-02 08:05:34 UTC  CROP  P22 P22_c01.jpg scan_box=501,731,561,775 size=700x513
2026-12-02 08:05:34 UTC  CROP  P23 P23_c01.jpg scan_box=854,711,945,780 size=700x531
2026-12-02 08:05:34 UTC  CROP  P26 P26_c01.jpg scan_box=1027,772,1174,847 size=700x357
2026-12-02 08:05:34 UTC  CROP  P27 P27_c01.jpg scan_box=1049,948,1359,1051 size=700x233
2026-12-02 08:05:34 UTC  CROP  P27 P27_c02.jpg scan_box=1057,859,1437,953 size=700x173
2026-12-02 08:05:35 UTC  CROP  P28 P28_c01.jpg scan_box=1308,1038,1604,1120 size=700x194
2026-12-02 08:05:35 UTC  CROP  P29 P29_c01.jpg scan_box=1127,1124,1459,1200 size=700x160
2026-12-02 08:05:35 UTC  CROP  P33 P33_c01.jpg scan_box=686,1268,808,1341 size=700x419
2026-12-02 08:05:35 UTC  CROP  P34 P34_c01.jpg scan_box=871,1263,1081,1341 size=700x260
2026-12-02 08:05:35 UTC  CROP  P35 P35_c01.jpg scan_box=1305,1269,1606,1343 size=700x172
2026-12-02 08:05:36 UTC  CROP  P36 P36_c01.jpg scan_box=550,1360,740,1434 size=700x273
2026-12-02 08:05:36 UTC  CROP  P38 P38_c01.jpg scan_box=1118,1444,1271,1515 size=700x325
2026-12-02 08:05:36 UTC  CROP  P39 P39_c01.jpg scan_box=267,1500,535,1578 size=700x204
2026-12-02 08:05:36 UTC  CROP  P40 P40_c01.jpg scan_box=674,1546,1189,1602 size=700x76
2026-12-02 08:05:36 UTC  CROP  P41 P41_c01.jpg scan_box=480,1655,582,1728 size=700x501
2026-12-02 08:05:36 UTC  CROP  P42 P42_c01.jpg scan_box=681,1650,1122,1752 size=700x162
2026-12-02 08:05:36 UTC  CROP  P44 P44_c01.jpg scan_box=679,1725,740,1788 size=678x700
2026-12-02 08:05:37 UTC  CROP  P45 P45_c01.jpg scan_box=731,1728,839,1795 size=700x434
2026-12-02 08:05:37 UTC  CROP  P46 P46_c01.jpg scan_box=834,1731,931,1794 size=700x455
2026-12-02 08:05:37 UTC  CROP  P47 P47_c01.jpg scan_box=935,1728,1192,1795 size=700x182
2026-12-02 08:05:37 UTC  CROP  P48 P48_c01.jpg scan_box=685,1767,993,1820 size=700x120
2026-12-02 08:05:37 UTC  CROP  P49 P49_c01.jpg scan_box=387,1791,493,1843 size=700x343
2026-12-02 08:05:37 UTC  CROP  P52 P52_c01.jpg scan_box=524,1902,857,1989 size=700x183
2026-12-02 08:05:38 UTC  CROP  P53 P53_c01.jpg scan_box=1272,1914,1458,1989 size=700x282
2026-12-02 08:05:38 UTC  CROP  P54 P54_c01.jpg scan_box=1473,1935,1659,2006 size=700x267
2026-12-02 08:05:38 UTC  CROP  P55 P55_c01.jpg scan_box=456,2009,794,2069 size=700x124
2026-12-02 08:05:38 UTC  CROP  P56 P56_c01.jpg scan_box=961,2016,1068,2061 size=700x294
2026-12-02 08:05:38 UTC  CROP  P57 P57_c01.jpg scan_box=925,2080,1141,2136 size=700x181
2026-12-02 08:05:38 UTC  CROP  P58 P58_c01.jpg scan_box=11,483,244,1080 size=273x700 on=page.jpg
2026-12-02 08:05:39 UTC  CROP  P58 P58_c02.jpg scan_box=7,1046,251,1640 size=288x700 on=page.jpg
2026-12-02 08:05:39 UTC  CROP  P59 P59_c01.jpg scan_box=64,1457,278,2073 size=243x700 on=page.jpg
2026-12-02 08:06:52 UTC  CROP  P33 P33_c02.jpg scan_box=570,1270,699,1337 size=700x364
2026-12-02 08:06:52 UTC  CROP  P38 P38_c02.jpg scan_box=1212,1447,1398,1513 size=700x248
2026-12-02 08:06:52 UTC  CROP  P57 P57_c02.jpg scan_box=833,2079,951,2134 size=700x326
2026-12-02 08:06:52 UTC  CROP  P59 P59_c02.jpg scan_box=178,1593,312,2062 size=200x700 on=page.jpg
2026-12-02 08:06:52 UTC  CROP  P59 P59_c03.jpg scan_box=148,1217,251,1640 size=170x700 on=page.jpg
2026-12-02 08:06:52 UTC  CROP  P58 P58_c03.jpg scan_box=0,1122,152,1560 size=243x700 on=page.jpg
2026-12-02 08:08:19 UTC  READINGS  places=47 letters=94 seen_sha256=cd3fe35298ba36c021295b96e7b0b0590b4459ace98abde5db62f836e99af24c
2026-12-02 08:09:34 UTC  CROP  P07 P07_c02.jpg scan_box=237,165,366,220 size=700x298
2026-12-02 08:09:35 UTC  CROP  P33 P33_c03.jpg scan_box=454,1274,698,1332 size=700x166
2026-12-02 08:09:35 UTC  CROP  P41 P41_c02.jpg scan_box=222,1665,476,1717 size=700x143
2026-12-02 08:09:35 UTC  CROP  P58 P58_c04.jpg scan_box=205,1586,343,2020 size=223x700 on=page.jpg
2026-12-02 08:09:35 UTC  CROP  P59 P59_c04.jpg scan_box=64,486,247,1027 size=237x700 on=page.jpg
2026-12-02 08:09:35 UTC  CROP  X01 X01_c01.jpg scan_box=480,510,622,563 size=700x261 on=G02
2026-12-02 08:12:01 UTC  APPLY  places=47 changed=8 page_sha256=1c7900b29101316ddec87e071b0868fa488c7469c6faf0b2b3e236e3094ec1d9 answers_sha256=a4c06af5fc4a9fe16ed6084dc6a130a9a968d47dd1996a83d035ce5b0d029d71 unknown_commands=0
2026-12-02 08:12:01 UTC  DONE  all conditions hold
2026-12-02 08:47:20 UTC  DONE  all conditions hold
```
