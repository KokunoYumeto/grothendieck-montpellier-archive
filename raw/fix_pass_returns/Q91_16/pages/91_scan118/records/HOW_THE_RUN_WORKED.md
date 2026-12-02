# How the run worked: Q91_16_91_118

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_16_91_118

Page: cote 91, scan 118. Written by tools/done.py from out/progress.log, 2026-12-02 13:23:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 4 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 3 |
| SKELETON | 6 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 15 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 8 |
| kept, without a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:53:23 UTC  PLACES  places=24 pictures=4 his=0 placed_by_map=23
2026-12-02 12:54:42 UTC  CROP  P01 P01_c01.jpg scan_box=315,71,439,149 size=700x440
2026-12-02 12:54:42 UTC  CROP  P02 P02_c01.jpg scan_box=458,68,681,145 size=700x242
2026-12-02 12:54:42 UTC  CROP  P04 P04_c01.jpg scan_box=463,136,938,248 size=700x165
2026-12-02 12:54:43 UTC  CROP  P05 P05_c01.jpg scan_box=1634,144,2052,284 size=700x234
2026-12-02 12:54:43 UTC  CROP  P07 P07_c01.jpg scan_box=497,238,1453,366 size=700x94
2026-12-02 12:54:43 UTC  CROP  P08 P08_c01.jpg scan_box=907,349,1199,405 size=700x134
2026-12-02 12:54:44 UTC  CROP  P09 P09_c01.jpg scan_box=1228,355,1323,405 size=700x368
2026-12-02 12:54:44 UTC  CROP  P12 P12_c01.jpg scan_box=840,425,1109,487 size=700x161
2026-12-02 12:54:45 UTC  CROP  P13 P13_c01.jpg scan_box=1145,423,1267,489 size=700x379
2026-12-02 12:54:45 UTC  CROP  P14 P14_c01.jpg scan_box=1334,391,1658,493 size=700x220
2026-12-02 12:54:45 UTC  CROP  P15 P15_c01.jpg scan_box=1310,375,1828,448 size=700x99 on=G01
2026-12-02 12:54:46 UTC  CROP  P17 P17_c01.jpg scan_box=503,478,845,574 size=700x196
2026-12-02 12:54:46 UTC  CROP  P18 P18_c01.jpg scan_box=1081,549,1271,663 size=700x420 on=G02
2026-12-02 12:54:46 UTC  CROP  P18 P18_c02.jpg scan_box=1467,572,1815,741 size=700x340 on=G02
2026-12-02 12:54:46 UTC  CROP  P19 P19_c01.jpg scan_box=449,812,641,886 size=700x270 on=G03
2026-12-02 12:54:47 UTC  CROP  P20 P20_c01.jpg scan_box=716,920,934,1101 size=700x581
2026-12-02 12:54:47 UTC  CROP  P20 P20_c02.jpg scan_box=1152,918,1446,1129 size=700x502
2026-12-02 12:54:47 UTC  CROP  P20 P20_c03.jpg scan_box=912,1160,1330,1233 size=700x122
2026-12-02 12:54:48 UTC  CROP  P21 P21_c01.jpg scan_box=516,1276,1046,1362 size=700x114
2026-12-02 12:54:48 UTC  CROP  P23 P23_c01.jpg scan_box=1332,1276,1890,1358 size=700x103
2026-12-02 12:54:49 UTC  CROP  P24 P24_c01.jpg scan_box=22,282,332,461 size=700x404 on=page.jpg
2026-12-02 12:54:49 UTC  CROP  P25 P25_c01.jpg scan_box=1810,967,2112,1172 size=700x475 on=G04
2026-12-02 12:56:21 UTC  CROP  P09 P09_c02.jpg scan_box=1318,351,1366,404 size=634x700
2026-12-02 12:56:22 UTC  CROP  P15 P15_c02.jpg scan_box=1154,387,1669,438 size=700x69 on=G01
2026-12-02 12:56:22 UTC  CROP  P20 P20_c04.jpg scan_box=974,859,1205,953 size=700x285
2026-12-02 12:56:22 UTC  CROP  P20 P20_c05.jpg scan_box=676,1024,919,1110 size=700x248
2026-12-02 12:57:05 UTC  READINGS  places=24 letters=47 seen_sha256=bad6a5dd67999697c0484d9c141f598fe00dfeacbf5eeed015568c1e0f74a722
2026-12-02 12:59:06 UTC  CROP  P18 P18_c03.jpg scan_box=1696,510,1790,556 size=700x343 on=G02
2026-12-02 12:59:06 UTC  CROP  X01 X01_c01.jpg scan_box=440,812,641,888 size=700x265 on=G03
2026-12-02 13:00:56 UTC  APPLY  places=24 changed=12 page_sha256=d0beb623377b4ac00a1d5bec187e5c9e81a4825be80b38b59f49dc7f03133abd answers_sha256=9f18e80e8022e3fe6a0158f1480880ae27c96d7e5f0bced690bdd9873a6e536c unknown_commands=0
2026-12-02 13:00:56 UTC  DONE  all conditions hold
2026-12-02 13:23:01 UTC  DONE  all conditions hold
```
