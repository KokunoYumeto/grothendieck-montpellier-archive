# How the run worked: Q29_24_29_162

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_24_29_162

Page: cote 29, scan 162. Written by tools/done.py from out/progress.log, 2026-12-03 12:35:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 32 place pictures, 5 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 8 |
| crops refused (the page's crops used up) | 0 |

## Places

32 places listed.

| by choice | places |
|---|---|
| a letter | 23 |
| mine | 7 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 6 |
| SENSE | 4 |
| SKELETON | 8 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 28 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 17 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:25:47 UTC  PLACES  places=32 pictures=6 his=5 placed_by_map=38
2026-12-03 12:27:28 UTC  CROP  P01 P01_c01.jpg scan_box=396,98,512,158 size=700x362
2026-12-03 12:27:28 UTC  CROP  P02 P02_c01.jpg scan_box=803,42,970,160 size=700x495
2026-12-03 12:27:28 UTC  CROP  P03 P03_c01.jpg scan_box=1094,56,1300,191 size=700x459
2026-12-03 12:27:28 UTC  CROP  P07 P07_c01.jpg scan_box=1217,292,1339,355 size=700x361
2026-12-03 12:27:29 UTC  CROP  P07 P07_c02.jpg scan_box=1343,292,1519,358 size=700x262
2026-12-03 12:27:29 UTC  CROP  P08 P08_c01.jpg scan_box=464,453,635,509 size=700x229
2026-12-03 12:27:29 UTC  CROP  P09 P09_c01.jpg scan_box=1328,457,1499,517 size=700x246
2026-12-03 12:27:29 UTC  CROP  P10 P10_c01.jpg scan_box=1582,456,1648,519 size=700x668
2026-12-03 12:27:29 UTC  CROP  P12 P12_c01.jpg scan_box=1497,506,1653,603 size=700x435
2026-12-03 12:27:29 UTC  CROP  P14 P14_c01.jpg scan_box=1057,588,1154,656 size=700x491
2026-12-03 12:27:29 UTC  CROP  P16 P16_c01.jpg scan_box=577,683,706,751 size=700x369
2026-12-03 12:27:30 UTC  CROP  P20 P20_c01.jpg scan_box=284,1011,444,1062 size=700x223
2026-12-03 12:27:30 UTC  CROP  P21 P21_c01.jpg scan_box=743,997,1066,1063 size=700x143
2026-12-03 12:27:30 UTC  CROP  P22 P22_c01.jpg scan_box=288,1082,385,1149 size=700x484
2026-12-03 12:27:30 UTC  CROP  P23 P23_c01.jpg scan_box=532,1084,585,1146 size=598x700
2026-12-03 12:27:30 UTC  CROP  P25 P25_c01.jpg scan_box=420,1160,791,1231 size=700x134
2026-12-03 12:27:30 UTC  CROP  P27 P27_c01.jpg scan_box=1201,1154,1374,1226 size=700x291
2026-12-03 12:27:30 UTC  CROP  P29 P29_c01.jpg scan_box=317,1255,692,1331 size=700x142
2026-12-03 12:27:31 UTC  CROP  P30 P30_c01.jpg scan_box=736,1257,1128,1326 size=700x123
2026-12-03 12:27:31 UTC  CROP  P32 P32_c01.jpg scan_box=1075,1530,1263,1628 size=700x365
2026-12-03 12:27:31 UTC  CROP  P33 P33_c01.jpg scan_box=1304,1524,1450,1627 size=700x494
2026-12-03 12:27:31 UTC  CROP  P33 P33_c02.jpg scan_box=1448,1540,1650,1634 size=700x326
2026-12-03 12:27:31 UTC  CROP  P34 P34_c01.jpg scan_box=619,1594,823,1686 size=700x316
2026-12-03 12:27:31 UTC  CROP  P35 P35_c01.jpg scan_box=800,1642,862,1701 size=700x666
2026-12-03 12:27:32 UTC  CROP  P37 P37_c01.jpg scan_box=383,1907,980,2000 size=700x109
2026-12-03 12:27:32 UTC  CROP  P38 P38_c01.jpg scan_box=1361,2033,1519,2095 size=700x275
2026-12-03 12:29:37 UTC  READINGS  places=32 letters=63 seen_sha256=93ddd233aa1f7c4ba8344f201184f30ec37c109cc9c00779929b1ffa6a791380
2026-12-03 12:30:49 UTC  CROP  P06 P06_c01.jpg scan_box=929,289,1076,360 size=700x338
2026-12-03 12:30:50 UTC  CROP  X01 X01_c01.jpg scan_box=437,273,737,368 size=700x222 on=G01
2026-12-03 12:30:50 UTC  CROP  X02 X02_c01.jpg scan_box=279,1007,355,1068 size=700x562 on=G03
2026-12-03 12:30:50 UTC  CROP  X03 X03_c01.jpg scan_box=723,1259,835,1328 size=700x431 on=G03
2026-12-03 12:30:50 UTC  CROP  X04 X04_c01.jpg scan_box=696,576,773,674 size=550x700 on=G02
2026-12-03 12:30:50 UTC  CROP  P11 P11_c01.jpg scan_box=769,522,974,592 size=700x239
2026-12-03 12:30:50 UTC  CROP  P31 P31_c01.jpg scan_box=1342,1344,1503,1540 size=575x700 on=page.jpg
2026-12-03 12:34:59 UTC  APPLY-STOPPED  out/extra.tsv, row 3: that stretch lies inside a place of out/places.tsv; decide it in its row there.
2026-12-03 12:35:21 UTC  CROP  X03 X03_c02.jpg scan_box=696,576,773,674 size=550x700 on=G02
2026-12-03 12:35:23 UTC  APPLY  places=32 changed=15 page_sha256=e0f6a1a1d421a528f0735687421bf1b1088be9fd32654f294afe6a90098aa633 answers_sha256=fcd06f6e74636521c19c7da252bc76f612b8de1d25bf068107ca0e6379db2959 unknown_commands=0
2026-12-03 12:35:23 UTC  DONE  all conditions hold
```
