# How the run worked: FIXB04_70_044

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXB04_70_044

Page: cote 70, scan 44. Written by tools/done.py from out/progress.log, 2026-12-01 15:49:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:27:39 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=12
2026-12-01 15:28:00 UTC  CROP  P02 P02_c01.jpg scan_box=206,192,326,289 size=700x566
2026-12-01 15:28:00 UTC  CROP  P03 P03_c01.jpg scan_box=443,315,692,431 size=700x326
2026-12-01 15:28:01 UTC  CROP  P03 P03_c02.jpg scan_box=689,316,1279,443 size=700x151
2026-12-01 15:28:01 UTC  CROP  P03 P03_c03.jpg scan_box=1324,320,1673,465 size=700x291
2026-12-01 15:28:01 UTC  CROP  P04 P04_c01.jpg scan_box=709,474,1063,618 size=700x285
2026-12-01 15:28:02 UTC  CROP  P05 P05_c01.jpg scan_box=1404,543,1670,631 size=700x232
2026-12-01 15:28:02 UTC  CROP  P06 P06_c01.jpg scan_box=906,607,1387,728 size=700x176
2026-12-01 15:28:02 UTC  CROP  P06 P06_c02.jpg scan_box=1379,599,1662,719 size=700x297
2026-12-01 15:28:03 UTC  CROP  P09 P09_c01.jpg scan_box=507,904,831,1014 size=700x238
2026-12-01 15:28:03 UTC  CROP  P09 P09_c02.jpg scan_box=847,893,1311,1014 size=700x183
2026-12-01 15:28:03 UTC  CROP  P09 P09_c03.jpg scan_box=954,1018,1446,1158 size=700x199
2026-12-01 15:28:04 UTC  CROP  P09 P09_c04.jpg scan_box=1422,1042,1653,1175 size=700x403
2026-12-01 15:28:05 UTC  CROP  P10 P10_c01.jpg scan_box=1238,1052,1556,1312 size=700x572
2026-12-01 15:28:05 UTC  CROP  P11 P11_c01.jpg scan_box=553,1452,986,1570 size=700x191
2026-12-01 15:28:05 UTC  CROP  P11 P11_c02.jpg scan_box=971,1450,1401,1576 size=700x205
2026-12-01 15:28:05 UTC  CROP  P11 P11_c03.jpg scan_box=636,1577,1093,1683 size=700x162
2026-12-01 15:28:06 UTC  CROP  P12 P12_c01.jpg scan_box=388,1693,582,1803 size=700x397
2026-12-01 15:28:06 UTC  CROP  P13 P13_c01.jpg scan_box=1293,1805,1631,1960 size=700x321
2026-12-01 15:28:06 UTC  CROP  P15 P15_c01.jpg scan_box=152,2060,300,2169 size=700x516
2026-12-01 15:28:07 UTC  CROP  P16 P16_c01.jpg scan_box=507,2149,771,2281 size=700x350
2026-12-01 15:28:07 UTC  CROP  P16 P16_c02.jpg scan_box=779,2109,974,2231 size=700x438
2026-12-01 15:28:07 UTC  CROP  P16 P16_c03.jpg scan_box=962,2149,1389,2274 size=700x205
2026-12-01 15:28:08 UTC  CROP  P16 P16_c04.jpg scan_box=1475,2159,1676,2264 size=700x366
2026-12-01 15:28:23 UTC  CROP  P06 P06_c03.jpg scan_box=1325,604,1605,701 size=700x242
2026-12-01 15:28:24 UTC  CROP  P06 P06_c04.jpg scan_box=1346,564,1665,728 size=700x360
2026-12-01 15:28:25 UTC  CROP  P17 P17_c01.jpg scan_box=1404,546,1672,754 size=700x543 on=page.jpg
2026-12-01 15:28:26 UTC  CROP  P17 P17_c02.jpg scan_box=658,35,922,180 size=700x384 on=page.jpg
2026-12-01 15:28:26 UTC  CROP  P03 P03_c04.jpg scan_box=1508,331,1676,475 size=700x600 on=page.jpg
2026-12-01 15:28:27 UTC  CROP  P13 P13_c02.jpg scan_box=1327,1811,1647,1959 size=700x324
2026-12-01 15:28:28 UTC  CROP  P02 P02_c02.jpg scan_box=208,188,397,293 size=700x389
2026-12-01 15:28:28 UTC  CROP  P04 P04_c02.jpg scan_box=968,499,1054,608 size=552x700
2026-12-01 15:28:55 UTC  READINGS  places=13 letters=23 seen_sha256=87c673c17735a759dd8c438294fe026054d2b04a688447be7db406b58fd0c7a1
2026-12-01 15:29:50 UTC  APPLY  places=13 changed=6 page_sha256=b60fe670e72d15b239f91217291dc14947846130b3b07f7c7367fdf139aa2809 answers_sha256=70c7834d3f71cac368200e43a5cb8764e9ac0cb50ddd913a1681aaaf7090fef3 unknown_commands=0
2026-12-01 15:30:05 UTC  APPLY  places=13 changed=6 page_sha256=b60fe670e72d15b239f91217291dc14947846130b3b07f7c7367fdf139aa2809 answers_sha256=d5e050e394b99c58c42790e92bfab24310e3345ed5a96e45820bc37a8c2acbe0 unknown_commands=0
2026-12-01 15:30:19 UTC  DONE  all conditions hold
2026-12-01 15:49:21 UTC  DONE  all conditions hold
```
