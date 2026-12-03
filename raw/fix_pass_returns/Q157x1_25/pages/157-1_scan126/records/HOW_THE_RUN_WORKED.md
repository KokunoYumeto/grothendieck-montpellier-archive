# How the run worked: Q157x1_25_157-1_126

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_25_157-1_126

Page: cote 157-1, scan 126. Written by tools/done.py from out/progress.log, 2026-12-03 15:46:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 30 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

30 places listed.

| by choice | places |
|---|---|
| mine | 14 |
| open | 16 |

| decided by | places |
|---|---|
| INK | 10 |
| SENSE | 4 |
| SKELETON | 4 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 11 |
| low | 11 |
| medium | 8 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 22 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:27:53 UTC  PLACES  places=30 pictures=3 his=0 placed_by_map=40
2026-12-03 15:30:10 UTC  CROP  P01 P01_c01.jpg scan_box=746,25,813,101 size=617x700
2026-12-03 15:30:11 UTC  CROP  P02 P02_c01.jpg scan_box=970,35,1062,106 size=700x540
2026-12-03 15:30:11 UTC  CROP  P03 P03_c01.jpg scan_box=273,109,499,203 size=700x291
2026-12-03 15:30:11 UTC  CROP  P03 P03_c02.jpg scan_box=579,113,689,211 size=700x624
2026-12-03 15:30:12 UTC  CROP  P04 P04_c01.jpg scan_box=1383,70,1627,220 size=700x430
2026-12-03 15:30:12 UTC  CROP  P05 P05_c01.jpg scan_box=1419,233,1589,347 size=700x469
2026-12-03 15:30:12 UTC  CROP  P07 P07_c01.jpg scan_box=77,286,194,400 size=700x682
2026-12-03 15:30:13 UTC  CROP  P10 P10_c01.jpg scan_box=797,368,943,439 size=700x340
2026-12-03 15:30:13 UTC  CROP  P11 P11_c01.jpg scan_box=466,485,880,574 size=700x150
2026-12-03 15:30:14 UTC  CROP  P13 P13_c01.jpg scan_box=986,604,1155,684 size=700x331
2026-12-03 15:30:14 UTC  CROP  P14 P14_c01.jpg scan_box=1277,388,1532,578 size=700x522
2026-12-03 15:30:14 UTC  CROP  P16 P16_c01.jpg scan_box=786,572,952,651 size=700x333
2026-12-03 15:30:14 UTC  CROP  P20 P20_c01.jpg scan_box=1466,701,1553,788 size=700x700
2026-12-03 15:30:15 UTC  CROP  P21 P21_c01.jpg scan_box=1540,618,1840,727 size=700x254
2026-12-03 15:30:15 UTC  CROP  P21 P21_c02.jpg scan_box=2048,609,2344,848 size=700x565
2026-12-03 15:31:02 UTC  CROP  P22 P22_c01.jpg scan_box=1953,770,2116,883 size=700x485
2026-12-03 15:31:02 UTC  CROP  P23 P23_c01.jpg scan_box=1942,844,2135,928 size=700x305
2026-12-03 15:31:02 UTC  CROP  P24 P24_c01.jpg scan_box=1477,931,1722,1036 size=700x300
2026-12-03 15:31:03 UTC  CROP  P25 P25_c01.jpg scan_box=1894,928,2025,1040 size=700x598
2026-12-03 15:31:03 UTC  CROP  P26 P26_c01.jpg scan_box=136,1007,241,1123 size=634x700
2026-12-03 15:31:03 UTC  CROP  P28 P28_c01.jpg scan_box=552,1087,789,1173 size=700x254
2026-12-03 15:31:04 UTC  CROP  P29 P29_c01.jpg scan_box=235,1194,532,1288 size=700x222 on=G03
2026-12-03 15:31:04 UTC  CROP  P30 P30_c01.jpg scan_box=1037,1136,1223,1218 size=700x309
2026-12-03 15:31:05 UTC  CROP  P31 P31_c01.jpg scan_box=1206,1115,1381,1211 size=700x384
2026-12-03 15:31:05 UTC  CROP  P32 P32_c01.jpg scan_box=1780,1083,1876,1184 size=665x700
2026-12-03 15:31:05 UTC  CROP  P33 P33_c01.jpg scan_box=1871,1382,2049,1471 size=700x350 on=G03
2026-12-03 15:31:05 UTC  CROP  P34 P34_c01.jpg scan_box=499,1349,673,1491 size=700x571 on=G03
2026-12-03 15:31:06 UTC  CROP  P35 P35_c01.jpg scan_box=860,1421,942,1491 size=700x598 on=G03
2026-12-03 15:31:06 UTC  CROP  P36 P36_c01.jpg scan_box=1146,1335,1303,1410 size=700x334 on=G03
2026-12-03 15:31:06 UTC  CROP  P38 P38_c01.jpg scan_box=128,1497,511,1650 size=700x280
2026-12-03 15:31:06 UTC  CROP  P40 P40_c01.jpg scan_box=1135,1554,1266,1639 size=700x454
2026-12-03 15:31:07 UTC  CROP  P41 P41_c01.jpg scan_box=1004,16,1481,419 size=700x591 on=G01
2026-12-03 15:32:59 UTC  READINGS  places=30 letters=30 seen_sha256=cfc7f10c63b6f823907f5ee5e9acab9034f024ad3c8589100feff5ec00f00bcf
2026-12-03 15:35:46 UTC  CROP  P13 P13_c02.jpg scan_box=919,444,1157,536 size=700x271
2026-12-03 15:35:46 UTC  CROP  P34 P34_c02.jpg scan_box=745,1323,1094,1435 size=700x225 on=G03
2026-12-03 15:35:46 UTC  CROP  X01 X01_c01.jpg scan_box=44,507,268,583 size=700x238 on=G01
2026-12-03 15:35:47 UTC  CROP  X02 X02_c01.jpg scan_box=201,806,522,920 size=700x249 on=G01
2026-12-03 15:38:47 UTC  APPLY  places=30 changed=22 page_sha256=079f54d2f3f525b49703716f175f077d5705eaf50eadb245c436d5ebd99b7508 answers_sha256=56d9cf869f68124f79800dd022a50a5a4713a2ad57e4c3079864fdaa296b9a0f unknown_commands=0
2026-12-03 15:38:47 UTC  DONE  all conditions hold
2026-12-03 15:46:16 UTC  DONE  all conditions hold
```
