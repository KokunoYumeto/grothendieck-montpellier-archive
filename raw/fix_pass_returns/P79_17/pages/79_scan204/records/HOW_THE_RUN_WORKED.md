# How the run worked: P79_17_79_204

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_17_79_204

Page: cote 79, scan 204. Written by tools/done.py from out/progress.log, 2026-12-02 08:19:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 31 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 36 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

31 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 4 |
| open | 14 |

| decided by | places |
|---|---|
| INK | 14 |
| PAGE | 1 |
| SENSE | 4 |
| SKELETON | 3 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 13 |
| low | 11 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| changed, without a close-up | 1 |
| kept, on a close-up | 22 |

Changed without a close-up: X01 (none (G02 x0.49)).

## The log

```
2026-12-01 18:39:15 UTC  PLACES  places=31 pictures=3 his=0 placed_by_map=36
2026-12-01 18:41:01 UTC  CROP  P01 P01_c01.jpg scan_box=824,14,1005,73 size=700x228
2026-12-01 18:41:02 UTC  CROP  P02 P02_c01.jpg scan_box=893,198,989,273 size=700x547
2026-12-01 18:41:03 UTC  CROP  P03 P03_c01.jpg scan_box=676,260,737,345 size=502x700
2026-12-01 18:41:04 UTC  CROP  P04 P04_c01.jpg scan_box=646,351,808,437 size=700x372
2026-12-01 18:41:05 UTC  CROP  P04 P04_c02.jpg scan_box=869,331,1140,430 size=700x256
2026-12-01 18:41:06 UTC  CROP  P05 P05_c01.jpg scan_box=530,466,639,532 size=700x424
2026-12-01 18:41:07 UTC  CROP  P07 P07_c01.jpg scan_box=1062,404,1255,506 size=700x370
2026-12-01 18:41:07 UTC  CROP  P08 P08_c01.jpg scan_box=1208,409,1446,517 size=700x318
2026-12-01 18:41:07 UTC  CROP  P09 P09_c01.jpg scan_box=484,510,1116,684 size=700x193
2026-12-01 18:41:08 UTC  CROP  P09 P09_c02.jpg scan_box=911,516,1524,678 size=700x185
2026-12-01 18:41:08 UTC  CROP  P09 P09_c03.jpg scan_box=587,627,1269,729 size=700x105
2026-12-01 18:41:09 UTC  CROP  P10 P10_c01.jpg scan_box=76,759,254,848 size=700x350 on=G01
2026-12-01 18:41:09 UTC  CROP  P11 P11_c01.jpg scan_box=388,735,587,804 size=700x243
2026-12-01 18:41:09 UTC  CROP  P13 P13_c01.jpg scan_box=904,667,1362,766 size=700x151
2026-12-01 18:41:10 UTC  CROP  P15 P15_c01.jpg scan_box=607,737,1073,887 size=700x225
2026-12-01 18:41:10 UTC  CROP  P16 P16_c01.jpg scan_box=1317,674,1515,757 size=700x293
2026-12-01 18:41:11 UTC  CROP  P17 P17_c01.jpg scan_box=271,854,474,960 size=700x366
2026-12-01 18:41:12 UTC  CROP  P18 P18_c01.jpg scan_box=842,781,1024,889 size=700x415
2026-12-01 18:41:13 UTC  CROP  P19 P19_c01.jpg scan_box=1000,801,1156,911 size=700x494
2026-12-01 18:41:13 UTC  CROP  P20 P20_c01.jpg scan_box=1066,749,1294,840 size=700x279
2026-12-01 18:41:14 UTC  CROP  P21 P21_c01.jpg scan_box=271,1083,547,1162 size=700x200
2026-12-01 18:41:14 UTC  CROP  P22 P22_c01.jpg scan_box=579,1070,717,1154 size=700x426
2026-12-01 18:41:15 UTC  CROP  P23 P23_c01.jpg scan_box=486,1139,903,1300 size=700x270
2026-12-01 18:41:15 UTC  CROP  P23 P23_c02.jpg scan_box=599,1242,1061,1346 size=700x158
2026-12-01 18:41:16 UTC  CROP  P24 P24_c01.jpg scan_box=1220,1089,1516,1176 size=700x206
2026-12-01 18:41:17 UTC  CROP  P26 P26_c01.jpg scan_box=269,1321,666,1423 size=700x180
2026-12-01 18:41:17 UTC  CROP  P27 P27_c01.jpg scan_box=534,1335,972,1496 size=700x257
2026-12-01 18:41:18 UTC  CROP  P27 P27_c02.jpg scan_box=1000,1337,1650,1500 size=700x176
2026-12-01 18:41:18 UTC  CROP  P28 P28_c01.jpg scan_box=263,1546,887,1674 size=700x144
2026-12-01 18:41:18 UTC  CROP  P29 P29_c01.jpg scan_box=512,1605,838,1747 size=700x305
2026-12-01 18:41:19 UTC  CROP  P30 P30_c01.jpg scan_box=1364,1597,1634,1685 size=700x228
2026-12-01 18:41:19 UTC  CROP  P31 P31_c01.jpg scan_box=547,1778,802,1883 size=700x288
2026-12-01 18:41:20 UTC  CROP  P32 P32_c01.jpg scan_box=259,1884,902,2005 size=700x132
2026-12-01 18:41:21 UTC  CROP  P33 P33_c01.jpg scan_box=474,1943,999,2057 size=700x152
2026-12-01 18:41:22 UTC  CROP  P34 P34_c01.jpg scan_box=251,2064,862,2195 size=700x150
2026-12-01 18:41:22 UTC  CROP  P36 P36_c01.jpg scan_box=1369,2137,1659,2243 size=700x256
2026-12-01 18:42:57 UTC  READINGS  places=31 letters=61 seen_sha256=a45460de364502ff6b85d9238d08cd1bc5f08b64de1cab35427644200540c43c
2026-12-01 18:43:37 UTC  CROP  P02 P02_c02.jpg scan_box=835,194,926,269 size=700x577
2026-12-01 18:43:37 UTC  CROP  P07 P07_c02.jpg scan_box=1135,419,1217,508 size=645x700
2026-12-01 18:43:38 UTC  CROP  P23 P23_c03.jpg scan_box=822,1240,1067,1330 size=700x257
2026-12-01 18:43:38 UTC  CROP  P27 P27_c03.jpg scan_box=1263,1382,1534,1496 size=700x294
2026-12-02 08:19:40 UTC  APPLY  places=31 changed=10 page_sha256=53e93e3daf6ef3f164436e3d8e1b20e1a301ee4a404e08caa551219f6cc084dd answers_sha256=4ed8a6d47ac03d744d6a171a7fc5c2b2ed99569ecb34dd40adc3488876cd4caa unknown_commands=0
2026-12-02 08:19:40 UTC  DONE  all conditions hold
```
