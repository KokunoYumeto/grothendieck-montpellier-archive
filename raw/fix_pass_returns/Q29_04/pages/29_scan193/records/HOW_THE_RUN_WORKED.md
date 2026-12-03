# How the run worked: Q29_04_29_193

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_04_29_193

Page: cote 29, scan 193. Written by tools/done.py from out/progress.log, 2026-12-03 12:49:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 31 place pictures, 3 `_his` pictures |
| step 2, cut with crop.py | 34 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

31 places listed.

| by choice | places |
|---|---|
| a letter | 22 |
| mine | 2 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 18 |

| confidence | places |
|---|---|
| high | 22 |
| medium | 9 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 24 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:42:25 UTC  PLACES  places=31 pictures=5 his=3 placed_by_map=36
2026-12-03 12:43:50 UTC  CROP  P03 P03_c01.jpg scan_box=599,245,816,362 size=700x377
2026-12-03 12:43:50 UTC  CROP  P04 P04_c01.jpg scan_box=482,362,553,437 size=663x700
2026-12-03 12:43:50 UTC  CROP  P05 P05_c01.jpg scan_box=204,434,471,519 size=700x223
2026-12-03 12:43:50 UTC  CROP  P06 P06_c01.jpg scan_box=662,434,1271,506 size=700x83
2026-12-03 12:43:50 UTC  CROP  P06 P06_c02.jpg scan_box=935,513,1195,588 size=700x202
2026-12-03 12:43:50 UTC  CROP  P07 P07_c01.jpg scan_box=1012,664,1258,747 size=700x236
2026-12-03 12:43:51 UTC  CROP  P08 P08_c01.jpg scan_box=357,772,489,862 size=700x477
2026-12-03 12:43:51 UTC  CROP  P09 P09_c01.jpg scan_box=869,767,1390,830 size=700x85
2026-12-03 12:43:51 UTC  CROP  P10 P10_c01.jpg scan_box=599,837,742,908 size=700x348
2026-12-03 12:43:51 UTC  CROP  P11 P11_c01.jpg scan_box=346,943,535,1028 size=700x315
2026-12-03 12:43:51 UTC  CROP  P13 P13_c01.jpg scan_box=1305,931,1432,1033 size=700x562
2026-12-03 12:43:51 UTC  CROP  P14 P14_c01.jpg scan_box=245,1120,490,1195 size=700x214
2026-12-03 12:43:51 UTC  CROP  P16 P16_c01.jpg scan_box=247,1171,833,1247 size=700x91 on=G03
2026-12-03 12:43:52 UTC  CROP  P17 P17_c01.jpg scan_box=1126,1139,1655,1205 size=700x87
2026-12-03 12:43:52 UTC  CROP  P18 P18_c01.jpg scan_box=218,1209,451,1270 size=700x183
2026-12-03 12:43:52 UTC  CROP  P19 P19_c01.jpg scan_box=817,1175,1038,1238 size=700x200
2026-12-03 12:43:52 UTC  CROP  P20 P20_c01.jpg scan_box=794,1205,1042,1274 size=700x195
2026-12-03 12:43:52 UTC  CROP  P21 P21_c01.jpg scan_box=261,1290,387,1356 size=700x367
2026-12-03 12:43:52 UTC  CROP  P23 P23_c01.jpg scan_box=1051,1257,1128,1328 size=700x645
2026-12-03 12:43:52 UTC  CROP  P25 P25_c01.jpg scan_box=1153,1431,1272,1508 size=700x453
2026-12-03 12:44:32 UTC  CROP  P26 P26_c01.jpg scan_box=259,1540,484,1626 size=700x268
2026-12-03 12:44:32 UTC  CROP  P27 P27_c01.jpg scan_box=1013,1482,1318,1579 size=700x223
2026-12-03 12:44:32 UTC  CROP  P27 P27_c02.jpg scan_box=1250,1481,1598,1582 size=700x203
2026-12-03 12:44:32 UTC  CROP  P27 P27_c03.jpg scan_box=509,1606,636,1686 size=700x441
2026-12-03 12:44:32 UTC  CROP  P28 P28_c01.jpg scan_box=774,1598,896,1677 size=700x453
2026-12-03 12:44:32 UTC  CROP  P31 P31_c01.jpg scan_box=1332,1740,1507,1809 size=700x276
2026-12-03 12:44:32 UTC  CROP  P32 P32_c01.jpg scan_box=1507,1735,1625,1805 size=700x415
2026-12-03 12:44:33 UTC  CROP  P33 P33_c01.jpg scan_box=1363,1818,1611,1888 size=700x198
2026-12-03 12:44:33 UTC  CROP  P34 P34_c01.jpg scan_box=393,1976,633,2043 size=700x195
2026-12-03 12:44:33 UTC  CROP  P35 P35_c01.jpg scan_box=854,1939,929,2002 size=700x588
2026-12-03 12:44:33 UTC  CROP  P36 P36_c01.jpg scan_box=658,1999,791,2071 size=700x379
2026-12-03 12:44:33 UTC  CROP  P38 P38_c01.jpg scan_box=30,988,228,1187 size=696x700 on=G02
2026-12-03 12:44:33 UTC  CROP  P40 P40_c01.jpg scan_box=63,1194,408,1363 size=700x343 on=G03
2026-12-03 12:44:33 UTC  CROP  P41 P41_c01.jpg scan_box=16,1987,297,2113 size=700x314 on=G05
2026-12-03 12:45:31 UTC  READINGS  places=31 letters=62 seen_sha256=f95fe07afbb47cdd8551d224c60ecf19de61cc79935c3887237caa199182cc11
2026-12-03 12:47:18 UTC  CROP  P27 P27_c04.jpg scan_box=267,1624,434,1700 size=700x319
2026-12-03 12:47:18 UTC  CROP  P20 P20_c02.jpg scan_box=794,1192,1006,1281 size=700x294
2026-12-03 12:47:18 UTC  CROP  X01 X01_c01.jpg scan_box=132,589,343,748 size=700x527 on=G02
2026-12-03 12:49:52 UTC  APPLY  places=31 changed=7 page_sha256=52e30ed5aca57b55514a520aadfd666aa353eca876387079c927edc5a901184c answers_sha256=f16f809e6dbb9fc3532ba6fcee9d65928053a2394d807faa8730b564231481c8 unknown_commands=0
2026-12-03 12:49:53 UTC  DONE  all conditions hold
```
