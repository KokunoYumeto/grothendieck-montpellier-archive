# How the run worked: FIXA87_77_139

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA87_77_139

Page: cote 77, scan 139. Written by tools/done.py from out/progress.log, 2026-12-01 11:19:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 19 |
| mine | 3 |

| decided by | places |
|---|---|
| INK | 6 |
| SKELETON | 3 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 16 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 10:56:09 UTC  PLACES  places=22 pictures=5 his=0 placed_by_map=0
2026-12-01 10:56:29 UTC  CROP  P01 P01_c01.jpg scan_box=284,50,745,151 size=700x153
2026-12-01 10:56:29 UTC  CROP  P02 P02_c01.jpg scan_box=858,120,938,200 size=700x700
2026-12-01 10:56:29 UTC  CROP  P03 P03_c01.jpg scan_box=1312,171,1452,249 size=700x390
2026-12-01 10:56:29 UTC  CROP  P05 P05_c01.jpg scan_box=511,385,661,463 size=700x364
2026-12-01 10:56:29 UTC  CROP  P07 P07_c01.jpg scan_box=1184,376,1401,451 size=700x242
2026-12-01 10:56:29 UTC  CROP  P09 P09_c01.jpg scan_box=857,482,1103,576 size=700x267
2026-12-01 10:56:36 UTC  CROP  P10 P10_c01.jpg scan_box=458,710,934,871 size=700x237 on=page.jpg
2026-12-01 10:56:36 UTC  CROP  P10 P10_c02.jpg scan_box=670,806,878,970 size=700x552 on=page.jpg
2026-12-01 10:56:37 UTC  CROP  P10 P10_c03.jpg scan_box=905,706,1261,807 size=700x199 on=page.jpg
2026-12-01 10:56:37 UTC  CROP  P12 P12_c01.jpg scan_box=905,1123,1006,1199 size=700x527
2026-12-01 10:56:37 UTC  CROP  P13 P13_c01.jpg scan_box=446,1237,702,1346 size=700x298 on=page.jpg
2026-12-01 10:56:37 UTC  CROP  P14 P14_c01.jpg scan_box=690,1170,858,1338 size=700x700 on=page.jpg
2026-12-01 10:56:45 UTC  CROP  P16 P16_c01.jpg scan_box=649,1625,861,1684 size=700x195
2026-12-01 10:56:45 UTC  CROP  P17 P17_c01.jpg scan_box=878,1737,1111,1804 size=700x201
2026-12-01 10:56:45 UTC  CROP  P18 P18_c01.jpg scan_box=1269,1722,1363,1846 size=531x700
2026-12-01 10:56:45 UTC  CROP  P19 P19_c01.jpg scan_box=317,1867,527,1966 size=700x330
2026-12-01 10:56:45 UTC  CROP  P20 P20_c01.jpg scan_box=706,1988,1169,2136 size=700x224 on=page.jpg
2026-12-01 10:56:45 UTC  CROP  P22 P22_c01.jpg scan_box=494,2188,942,2288 size=700x156 on=page.jpg
2026-12-01 10:56:53 UTC  CROP  P22 P22_c02.jpg scan_box=909,2168,1261,2276 size=700x215 on=page.jpg
2026-12-01 10:56:53 UTC  CROP  P21 P21_c01.jpg scan_box=303,2140,575,2204 size=700x165 on=page.jpg
2026-12-01 10:56:53 UTC  CROP  P08 P08_c01.jpg scan_box=670,513,810,584 size=700x355
2026-12-01 10:56:53 UTC  CROP  P11 P11_c01.jpg scan_box=1386,966,1591,1045 size=700x270
2026-12-01 10:56:54 UTC  CROP  P04 P04_c01.jpg scan_box=305,250,407,373 size=580x700
2026-12-01 10:56:54 UTC  CROP  P06 P06_c01.jpg scan_box=315,433,598,504 size=700x176
2026-12-01 10:57:16 UTC  READINGS  places=22 letters=36 seen_sha256=d23286489deaa898a6fe7a7f251a811ba382f16b119b6faa37a442cf7166d881
2026-12-01 10:57:26 UTC  CROP  P20 P20_c02.jpg scan_box=969,2000,1046,2080 size=674x700 on=page.jpg
2026-12-01 10:57:27 UTC  CROP  P10 P10_c04.jpg scan_box=454,738,587,827 size=700x468 on=page.jpg
2026-12-01 10:57:27 UTC  CROP  P13 P13_c02.jpg scan_box=618,1213,710,1318 size=613x700 on=page.jpg
2026-12-01 10:57:27 UTC  CROP  P21 P21_c02.jpg scan_box=522,2104,694,2200 size=700x391 on=page.jpg
2026-12-01 10:57:27 UTC  CROP  P01 P01_c02.jpg scan_box=468,69,735,140 size=700x186
2026-12-01 10:57:58 UTC  APPLY  places=22 changed=3 page_sha256=d2becae682f7e4e7c2d151916c9805bf93c689cdc017d8933133f4e35da4a93e answers_sha256=9b4437036bf103042981757cc716807c96bad70feede2efc778adb8d4316963c unknown_commands=0
2026-12-01 10:58:05 UTC  CROP  P16 P16_c02.jpg scan_box=1264,1599,1472,1687 size=700x296
2026-12-01 10:58:05 UTC  CROP  P16 P16_c03.jpg scan_box=329,1390,408,1449 size=700x523
2026-12-01 10:58:18 UTC  DONE  all conditions hold
2026-12-01 11:19:25 UTC  DONE  all conditions hold
```
