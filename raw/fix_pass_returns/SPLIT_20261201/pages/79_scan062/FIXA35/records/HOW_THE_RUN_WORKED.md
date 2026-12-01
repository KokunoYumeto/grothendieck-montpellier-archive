# How the run worked: FIXA35_79_062

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA35_79_062

Page: cote 79, scan 62. Written by tools/done.py from out/progress.log, 2026-12-01 15:37:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 38 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 5 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 15:31:25 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=12
2026-12-01 15:32:05 UTC  CROP  P01 P01_c01.jpg scan_box=245,70,351,144 size=700x489
2026-12-01 15:32:05 UTC  CROP  P02 P02_c01.jpg scan_box=619,56,698,148 size=601x700
2026-12-01 15:32:05 UTC  CROP  P03 P03_c01.jpg scan_box=563,271,698,375 size=700x539
2026-12-01 15:32:05 UTC  CROP  P03 P03_c02.jpg scan_box=575,386,1028,500 size=700x176
2026-12-01 15:32:05 UTC  CROP  P03 P03_c03.jpg scan_box=306,409,439,495 size=700x453
2026-12-01 15:32:05 UTC  CROP  P04 P04_c01.jpg scan_box=274,646,630,769 size=700x242
2026-12-01 15:32:06 UTC  CROP  P04 P04_c02.jpg scan_box=1311,672,1646,760 size=700x184
2026-12-01 15:32:06 UTC  CROP  P04 P04_c03.jpg scan_box=1255,751,1656,873 size=700x213
2026-12-01 15:32:06 UTC  CROP  P05 P05_c01.jpg scan_box=293,920,430,1002 size=700x419
2026-12-01 15:32:19 UTC  CROP  P05 P05_c02.jpg scan_box=410,65,594,145 size=700x304 on=G01
2026-12-01 15:32:19 UTC  CROP  P06 P06_c01.jpg scan_box=537,897,923,1046 size=700x270
2026-12-01 15:32:19 UTC  CROP  P06 P06_c02.jpg scan_box=903,897,1320,1038 size=700x237
2026-12-01 15:32:19 UTC  CROP  P06 P06_c03.jpg scan_box=1285,889,1667,1048 size=700x291
2026-12-01 15:32:19 UTC  CROP  P06 P06_c04.jpg scan_box=590,1030,916,1143 size=700x243
2026-12-01 15:32:19 UTC  CROP  P06 P06_c05.jpg scan_box=877,1025,1305,1142 size=700x191
2026-12-01 15:32:19 UTC  CROP  P06 P06_c06.jpg scan_box=1281,1016,1667,1145 size=700x234
2026-12-01 15:32:20 UTC  CROP  P06 P06_c07.jpg scan_box=754,1095,1251,1204 size=700x154
2026-12-01 15:32:20 UTC  CROP  P06 P06_c08.jpg scan_box=1232,1087,1665,1197 size=700x178
2026-12-01 15:32:39 UTC  CROP  P07 P07_c01.jpg scan_box=331,1171,758,1289 size=700x193
2026-12-01 15:32:39 UTC  CROP  P07 P07_c02.jpg scan_box=757,1161,1107,1260 size=700x198
2026-12-01 15:32:39 UTC  CROP  P08 P08_c01.jpg scan_box=547,1254,912,1397 size=700x274
2026-12-01 15:32:39 UTC  CROP  P08 P08_c02.jpg scan_box=965,1264,1510,1417 size=700x197
2026-12-01 15:32:39 UTC  CROP  P09 P09_c01.jpg scan_box=263,1463,815,1624 size=700x204
2026-12-01 15:32:39 UTC  CROP  P10 P10_c01.jpg scan_box=250,1605,419,1729 size=700x514
2026-12-01 15:32:39 UTC  CROP  P10 P10_c02.jpg scan_box=616,1594,878,1728 size=700x358
2026-12-01 15:32:39 UTC  CROP  P10 P10_c03.jpg scan_box=847,1583,1156,1707 size=700x281
2026-12-01 15:33:00 UTC  CROP  P11 P11_c01.jpg scan_box=493,1863,824,1969 size=700x224
2026-12-01 15:33:00 UTC  CROP  P11 P11_c02.jpg scan_box=1015,1833,1229,1918 size=700x278
2026-12-01 15:33:00 UTC  CROP  P11 P11_c03.jpg scan_box=720,1968,1105,2047 size=700x144
2026-12-01 15:33:00 UTC  CROP  P11 P11_c04.jpg scan_box=301,2057,669,2166 size=700x207
2026-12-01 15:33:00 UTC  CROP  P12 P12_c01.jpg scan_box=471,2165,793,2362 size=700x428
2026-12-01 15:33:00 UTC  CROP  P12 P12_c02.jpg scan_box=848,2158,1072,2255 size=700x303
2026-12-01 15:33:01 UTC  CROP  P13 P13_c01.jpg scan_box=43,1126,599,1334 size=700x262 on=page.jpg
2026-12-01 15:33:01 UTC  CROP  P13 P13_c02.jpg scan_box=35,1253,710,1470 size=700x225 on=page.jpg
2026-12-01 15:33:21 UTC  CROP  P10 P10_c04.jpg scan_box=294,297,433,382 size=700x428 on=G01
2026-12-01 15:33:22 UTC  CROP  P06 P06_c09.jpg scan_box=900,934,1123,1019 size=700x267
2026-12-01 15:33:22 UTC  CROP  P13 P13_c03.jpg scan_box=43,1217,403,1310 size=700x181 on=page.jpg
2026-12-01 15:33:22 UTC  CROP  P13 P13_c04.jpg scan_box=434,1110,934,1246 size=700x190 on=page.jpg
2026-12-01 15:33:55 UTC  READINGS  places=13 letters=25 seen_sha256=080a34737f652088bd2e49c220abeb0fd8bca38b75835868ef818c38780ea16d
2026-12-01 15:35:04 UTC  CROP  P08 P08_c03.jpg scan_box=990,1249,1498,1366 size=700x161
2026-12-01 15:36:49 UTC  APPLY  places=13 changed=10 page_sha256=a5e208af4c797c6a3c7e7d603530f42b9e069f933599254aa761f55fcece3fe9 answers_sha256=60c708023438bcc8d486a0943b07788aa975426d59d88ccec0235bef77ece1bf unknown_commands=0
2026-12-01 15:36:50 UTC  DONE  all conditions hold
2026-12-01 15:37:02 UTC  DONE  all conditions hold
```
