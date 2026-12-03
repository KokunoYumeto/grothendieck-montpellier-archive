# How the run worked: Q29_21_29_142

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_21_29_142

Page: cote 29, scan 142. Written by tools/done.py from out/progress.log, 2026-12-03 11:54:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 32 place pictures, 2 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

32 places listed.

| by choice | places |
|---|---|
| a letter | 23 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 11 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 25 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 17 |
| kept, without a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:47:41 UTC  PLACES  places=32 pictures=4 his=2 placed_by_map=44
2026-12-03 11:49:05 UTC  CROP  P03 P03_c01.jpg scan_box=857,89,932,171 size=640x700
2026-12-03 11:49:05 UTC  CROP  P06 P06_c01.jpg scan_box=287,175,465,252 size=700x303
2026-12-03 11:49:05 UTC  CROP  P08 P08_c01.jpg scan_box=1096,192,1160,266 size=605x700
2026-12-03 11:49:05 UTC  CROP  P09 P09_c01.jpg scan_box=1243,186,1392,258 size=700x338
2026-12-03 11:49:05 UTC  CROP  P11 P11_c01.jpg scan_box=1430,194,1563,257 size=700x332
2026-12-03 11:49:05 UTC  CROP  P15 P15_c01.jpg scan_box=1150,284,1308,360 size=700x337
2026-12-03 11:49:05 UTC  CROP  P16 P16_c01.jpg scan_box=1236,286,1332,363 size=700x561
2026-12-03 11:49:06 UTC  CROP  P17 P17_c01.jpg scan_box=1226,229,1657,360 size=700x213
2026-12-03 11:49:06 UTC  CROP  P19 P19_c01.jpg scan_box=292,386,521,481 size=700x290
2026-12-03 11:49:06 UTC  CROP  P20 P20_c01.jpg scan_box=819,389,967,456 size=700x317
2026-12-03 11:49:06 UTC  CROP  P21 P21_c01.jpg scan_box=1061,394,1402,469 size=700x154
2026-12-03 11:49:06 UTC  CROP  P22 P22_c01.jpg scan_box=247,510,428,608 size=700x379
2026-12-03 11:49:06 UTC  CROP  P23 P23_c01.jpg scan_box=996,506,1209,600 size=700x309
2026-12-03 11:49:06 UTC  CROP  P24 P24_c01.jpg scan_box=778,634,1216,731 size=700x155
2026-12-03 11:49:07 UTC  CROP  P26 P26_c01.jpg scan_box=981,753,1351,846 size=700x176
2026-12-03 11:49:07 UTC  CROP  P27 P27_c01.jpg scan_box=278,890,544,967 size=700x203
2026-12-03 11:49:07 UTC  CROP  P28 P28_c01.jpg scan_box=778,877,1073,959 size=700x195
2026-12-03 11:49:07 UTC  CROP  P30 P30_c01.jpg scan_box=704,1005,1252,1097 size=700x118
2026-12-03 11:49:07 UTC  CROP  P34 P34_c01.jpg scan_box=638,1346,909,1427 size=700x209
2026-12-03 11:49:07 UTC  CROP  P35 P35_c01.jpg scan_box=1153,1352,1328,1468 size=700x464
2026-12-03 11:49:08 UTC  CROP  P36 P36_c01.jpg scan_box=456,1465,625,1564 size=700x410
2026-12-03 11:49:08 UTC  CROP  P38 P38_c01.jpg scan_box=627,1567,967,1668 size=700x208
2026-12-03 11:49:08 UTC  CROP  P38 P38_c02.jpg scan_box=1008,1566,1249,1661 size=700x276
2026-12-03 11:49:08 UTC  CROP  P39 P39_c01.jpg scan_box=653,1839,1000,1943 size=700x210
2026-12-03 11:49:08 UTC  CROP  P43 P43_c01.jpg scan_box=727,2093,954,2161 size=700x210
2026-12-03 11:49:08 UTC  CROP  P44 P44_c01.jpg scan_box=1497,2111,1579,2162 size=700x435
2026-12-03 11:49:09 UTC  CROP  P45 P45_c01.jpg scan_box=14,2087,82,2145 size=700x597 on=G04
2026-12-03 11:49:50 UTC  CROP  P44 P44_c02.jpg scan_box=1502,2090,1655,2148 size=700x265 on=page.jpg
2026-12-03 11:49:51 UTC  CROP  P45 P45_c02.jpg scan_box=232,2018,294,2155 size=317x700 on=page.jpg
2026-12-03 11:50:32 UTC  READINGS  places=32 letters=62 seen_sha256=4f7d1ae7e92f4026f723c6c2aad670c79718a992e88117696bbd79d5166097ca
2026-12-03 11:51:45 UTC  CROP  P24 P24_c02.jpg scan_box=1117,87,1265,178 size=700x430 on=G01
2026-12-03 11:51:45 UTC  CROP  P38 P38_c03.jpg scan_box=909,1576,955,1661 size=379x700
2026-12-03 11:51:45 UTC  CROP  P38 P38_c04.jpg scan_box=1139,1572,1233,1652 size=700x596
2026-12-03 11:51:45 UTC  CROP  P08 P08_c02.jpg scan_box=1359,291,1445,373 size=700x667 on=G01
2026-12-03 11:52:47 UTC  CROP  X01 X01_c01.jpg scan_box=724,2033,1073,2109 size=700x152 on=G04
2026-12-03 11:54:21 UTC  APPLY  places=32 changed=10 page_sha256=f715ab3059c802b1c5f8a3173376658aa35117deca8ae7aca02f90f7f0e4de1c answers_sha256=967a9e1634510b4e42cd1a88f5bfe713115026e7165f8dd00c92b48a079664c8 unknown_commands=0
2026-12-03 11:54:21 UTC  DONE  all conditions hold
```
