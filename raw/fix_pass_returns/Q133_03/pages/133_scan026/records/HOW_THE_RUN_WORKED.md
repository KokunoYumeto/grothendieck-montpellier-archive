# How the run worked: Q133_03_133_026

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q133_03_133_026

Page: cote 133, scan 26. Written by tools/done.py from out/progress.log, 2026-12-02 13:26:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 6 |
| SKELETON | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 8 |
| low | 4 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 4 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:06:36 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=18
2026-12-02 13:08:46 UTC  CROP  P01 P01_c01.jpg scan_box=897,25,1392,166 size=700x199
2026-12-02 13:08:46 UTC  CROP  P02 P02_c01.jpg scan_box=251,176,582,264 size=700x186
2026-12-02 13:08:46 UTC  CROP  P04 P04_c01.jpg scan_box=1063,232,1520,346 size=700x175
2026-12-02 13:08:47 UTC  CROP  P07 P07_c01.jpg scan_box=1003,876,1146,955 size=700x387
2026-12-02 13:08:47 UTC  CROP  P08 P08_c01.jpg scan_box=667,1307,923,1441 size=700x366
2026-12-02 13:08:47 UTC  CROP  P10 P10_c01.jpg scan_box=385,1669,519,1760 size=700x475
2026-12-02 13:08:47 UTC  CROP  P12 P12_c01.jpg scan_box=686,1738,880,1848 size=700x397
2026-12-02 13:08:48 UTC  CROP  P13 P13_c01.jpg scan_box=351,1810,1042,1935 size=700x127
2026-12-02 13:08:48 UTC  CROP  P14 P14_c01.jpg scan_box=649,1897,996,1985 size=700x178
2026-12-02 13:08:48 UTC  CROP  P15 P15_c01.jpg scan_box=658,1990,970,2078 size=700x197 on=G05
2026-12-02 13:08:49 UTC  CROP  P17 P17_c01.jpg scan_box=1471,2041,1637,2130 size=700x375
2026-12-02 13:08:49 UTC  CROP  P18 P18_c01.jpg scan_box=563,2180,791,2262 size=700x252
2026-12-02 13:08:49 UTC  CROP  P19 P19_c01.jpg scan_box=1009,1047,1638,1199 size=700x169 on=G03
2026-12-02 13:08:49 UTC  CROP  P19 P19_c02.jpg scan_box=1049,1210,1663,1326 size=700x132 on=G03
2026-12-02 13:08:50 UTC  CROP  P19 P19_c03.jpg scan_box=450,1262,930,1356 size=700x137 on=G03
2026-12-02 13:11:11 UTC  READINGS  places=14 letters=27 seen_sha256=bbf19a7a63de2b3c00254b59bac827c204cfe09d6d839613d0d14d24512b7b3c
2026-12-02 13:14:45 UTC  CROP  X01 X01_c01.jpg scan_box=270,72,858,176 size=700x124 on=G01
2026-12-02 13:17:31 UTC  APPLY  places=14 changed=10 page_sha256=40f9f3f955a36e5709f3c31e28aa613af16d6b7ff5fe921e66a84746da03a15e answers_sha256=af78cf27e68696b64793684b96571796dbbca92ec07ecc14a9614f525a3708f2 unknown_commands=0
2026-12-02 13:17:31 UTC  DONE  all conditions hold
2026-12-02 13:22:23 UTC  DONE  all conditions hold
2026-12-02 13:23:55 UTC  APPLY  places=14 changed=10 page_sha256=40f9f3f955a36e5709f3c31e28aa613af16d6b7ff5fe921e66a84746da03a15e answers_sha256=d1487b261313c4df4bc6131c980662a9520e9e1a4bdc083fcf5564c8e5df8243 unknown_commands=0
2026-12-02 13:23:55 UTC  DONE  all conditions hold
2026-12-02 13:26:18 UTC  DONE  all conditions hold
```
