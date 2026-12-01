# How the run worked: FIXA69_83_127

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA69_83_127

Page: cote 83, scan 127. Written by tools/done.py from out/progress.log, 2026-12-01 15:37:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:21:44 UTC  PLACES  places=15 pictures=7 his=0 placed_by_map=13
2026-12-01 15:22:09 UTC  CROP  P01 P01_c01.jpg scan_box=692,206,859,270 size=700x268
2026-12-01 15:22:09 UTC  CROP  P02 P02_c01.jpg scan_box=640,503,1037,620 size=700x206 on=page.jpg
2026-12-01 15:22:09 UTC  CROP  P03 P03_c01.jpg scan_box=1009,696,1273,788 size=700x244
2026-12-01 15:22:09 UTC  CROP  P05 P05_c01.jpg scan_box=784,912,1092,1037 size=700x284
2026-12-01 15:22:09 UTC  CROP  P08 P08_c01.jpg scan_box=483,1112,575,1203 size=700x692
2026-12-01 15:22:09 UTC  CROP  P09 P09_c01.jpg scan_box=934,1129,1201,1208 size=700x207
2026-12-01 15:22:09 UTC  CROP  P10 P10_c01.jpg scan_box=480,1220,857,1378 size=700x293
2026-12-01 15:22:09 UTC  CROP  P10 P10_c02.jpg scan_box=507,1345,878,1446 size=700x191
2026-12-01 15:22:09 UTC  CROP  P10 P10_c03.jpg scan_box=1090,1198,1474,1351 size=700x279
2026-12-01 15:22:09 UTC  CROP  P11 P11_c01.jpg scan_box=1094,1334,1548,1428 size=700x145
2026-12-01 15:22:09 UTC  CROP  P11 P11_c02.jpg scan_box=29,1358,428,1518 size=700x281
2026-12-01 15:22:09 UTC  CROP  P11 P11_c03.jpg scan_box=63,1402,468,1528 size=700x218
2026-12-01 15:22:09 UTC  CROP  P12 P12_c01.jpg scan_box=436,1826,724,1960 size=700x326
2026-12-01 15:22:09 UTC  CROP  P12 P12_c02.jpg scan_box=1139,1799,1435,1955 size=700x369
2026-12-01 15:22:10 UTC  CROP  P13 P13_c01.jpg scan_box=411,2081,513,2150 size=700x474
2026-12-01 15:22:10 UTC  CROP  P14 P14_c01.jpg scan_box=595,2069,703,2148 size=700x512
2026-12-01 15:22:10 UTC  CROP  P15 P15_c01.jpg scan_box=546,2153,695,2251 size=700x460
2026-12-01 15:22:10 UTC  CROP  P15 P15_c02.jpg scan_box=831,2135,1084,2229 size=700x260
2026-12-01 15:22:10 UTC  CROP  P15 P15_c03.jpg scan_box=1216,2143,1506,2253 size=700x266
2026-12-01 15:22:10 UTC  CROP  P16 P16_c01.jpg scan_box=543,2254,871,2333 size=700x169
2026-12-01 15:22:10 UTC  CROP  P16 P16_c02.jpg scan_box=1011,2221,1345,2317 size=700x201
2026-12-01 15:22:38 UTC  CROP  P17 P17_c01.jpg scan_box=39,1339,317,1469 size=700x327
2026-12-01 15:22:38 UTC  CROP  P17 P17_c02.jpg scan_box=59,1369,407,1532 size=700x328
2026-12-01 15:22:38 UTC  CROP  P18 P18_c01.jpg scan_box=85,1813,417,2050 size=700x500
2026-12-01 15:22:38 UTC  CROP  P18 P18_c02.jpg scan_box=49,1967,282,2229 size=623x700
2026-12-01 15:22:38 UTC  CROP  P18 P18_c03.jpg scan_box=28,2064,192,2324 size=442x700
2026-12-01 15:22:38 UTC  CROP  P12 P12_c03.jpg scan_box=443,1861,623,1959 size=700x381
2026-12-01 15:22:38 UTC  CROP  P12 P12_c04.jpg scan_box=1144,1852,1480,1955 size=700x215
2026-12-01 15:22:38 UTC  CROP  P09 P09_c02.jpg scan_box=927,1141,1199,1211 size=700x180
2026-12-01 15:22:38 UTC  CROP  P10 P10_c04.jpg scan_box=513,1356,837,1452 size=700x207
2026-12-01 15:22:38 UTC  CROP  P11 P11_c04.jpg scan_box=1419,1335,1549,1423 size=700x474
2026-12-01 15:23:19 UTC  READINGS  places=15 letters=24 seen_sha256=a4952ae14e2796ddf01dfda73309659e628797654ba6f06bbc8522291003ea4a
2026-12-01 15:24:01 UTC  CROP  P10 P10_c05.jpg scan_box=1282,1361,1384,1438 size=700x528
2026-12-01 15:24:01 UTC  CROP  P03 P03_c02.jpg scan_box=1059,735,1123,787 size=700x569
2026-12-01 15:24:01 UTC  CROP  P11 P11_c05.jpg scan_box=140,1747,559,1833 size=700x144
2026-12-01 15:24:01 UTC  CROP  P11 P11_c06.jpg scan_box=6,1379,505,1493 size=700x160
2026-12-01 15:24:01 UTC  CROP  P15 P15_c04.jpg scan_box=1189,2135,1360,2251 size=700x475
2026-12-01 15:24:01 UTC  CROP  P18 P18_c04.jpg scan_box=298,1407,510,1656 size=596x700
2026-12-01 15:24:01 UTC  CROP  P17 P17_c03.jpg scan_box=147,1390,401,1526 size=700x375
2026-12-01 15:25:12 UTC  APPLY  places=15 changed=7 page_sha256=990225803a01f1937909ed460c4577dde2ad92ad61bb06aa8e1e2b8fc0852233 answers_sha256=05f156eaa19c59881d1615c0cf6840fa0e3c4597d6b86cf8a8882f8aefa32953 unknown_commands=0
2026-12-01 15:25:14 UTC  DONE  all conditions hold
2026-12-01 15:37:33 UTC  DONE  all conditions hold
```
