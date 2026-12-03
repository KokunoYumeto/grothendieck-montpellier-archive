# How the run worked: Q156x7_21_156-7_110

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_21_156-7_110

Page: cote 156-7, scan 110. Written by tools/done.py from out/progress.log, 2026-12-03 12:00:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SKELETON | 7 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 22 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:54:12 UTC  PLACES  places=25 pictures=7 his=0 placed_by_map=24
2026-12-03 11:55:31 UTC  CROP  P03 P03_c01.jpg scan_box=411,200,650,315 size=700x337
2026-12-03 11:55:32 UTC  CROP  P04 P04_c01.jpg scan_box=828,185,1226,279 size=700x165
2026-12-03 11:55:32 UTC  CROP  P05 P05_c01.jpg scan_box=1466,617,1661,694 size=700x276
2026-12-03 11:55:32 UTC  CROP  P05 P05_c02.jpg scan_box=302,707,930,793 size=700x96
2026-12-03 11:55:32 UTC  CROP  P06 P06_c01.jpg scan_box=306,825,599,904 size=700x189
2026-12-03 11:55:32 UTC  CROP  P07 P07_c01.jpg scan_box=958,774,1198,864 size=700x262
2026-12-03 11:55:32 UTC  CROP  P08 P08_c01.jpg scan_box=1207,862,1323,946 size=700x507
2026-12-03 11:55:32 UTC  CROP  P09 P09_c01.jpg scan_box=1355,867,1440,947 size=700x659
2026-12-03 11:55:33 UTC  CROP  P10 P10_c01.jpg scan_box=307,1125,492,1256 size=700x496
2026-12-03 11:55:33 UTC  CROP  P11 P11_c01.jpg scan_box=695,1192,1118,1278 size=700x142
2026-12-03 11:55:33 UTC  CROP  P12 P12_c01.jpg scan_box=306,1280,464,1386 size=700x470
2026-12-03 11:55:33 UTC  CROP  P13 P13_c01.jpg scan_box=491,1265,986,1365 size=700x141
2026-12-03 11:55:33 UTC  CROP  P13 P13_c02.jpg scan_box=705,1350,1079,1449 size=700x185
2026-12-03 11:55:33 UTC  CROP  P14 P14_c01.jpg scan_box=334,1451,713,1537 size=700x159
2026-12-03 11:55:33 UTC  CROP  P15 P15_c01.jpg scan_box=1052,1520,1319,1627 size=700x281
2026-12-03 11:55:34 UTC  CROP  P15 P15_c02.jpg scan_box=630,1462,1058,1587 size=700x204
2026-12-03 11:55:34 UTC  CROP  P16 P16_c01.jpg scan_box=315,1646,694,1755 size=700x201
2026-12-03 11:55:34 UTC  CROP  P17 P17_c01.jpg scan_box=742,1633,981,1800 size=700x489
2026-12-03 11:55:34 UTC  CROP  P18 P18_c01.jpg scan_box=1139,1632,1272,1701 size=700x363
2026-12-03 11:55:34 UTC  CROP  P19 P19_c01.jpg scan_box=680,1871,998,2017 size=700x321
2026-12-03 11:55:34 UTC  CROP  P20 P20_c01.jpg scan_box=329,2048,443,2106 size=700x356
2026-12-03 11:55:34 UTC  CROP  P21 P21_c01.jpg scan_box=968,2001,1215,2085 size=700x238
2026-12-03 11:55:35 UTC  CROP  P22 P22_c01.jpg scan_box=1355,1964,1659,2058 size=700x216
2026-12-03 11:55:35 UTC  CROP  P23 P23_c01.jpg scan_box=664,2080,1223,2157 size=700x96
2026-12-03 11:55:35 UTC  CROP  P25 P25_c01.jpg scan_box=45,1331,247,1607 size=512x700
2026-12-03 11:55:35 UTC  CROP  P26 P26_c01.jpg scan_box=3,1845,306,2087 size=700x559
2026-12-03 11:55:35 UTC  CROP  P26 P26_c02.jpg scan_box=3,1981,394,2205 size=700x401
2026-12-03 11:56:10 UTC  CROP  P26 P26_c03.jpg scan_box=15,1982,594,2301 size=700x386 on=page.jpg
2026-12-03 11:56:10 UTC  CROP  P01 P01_c01.jpg scan_box=430,73,649,125 size=700x166
2026-12-03 11:56:10 UTC  CROP  P02 P02_c01.jpg scan_box=830,49,949,151 size=700x600
2026-12-03 11:56:11 UTC  CROP  P10 P10_c02.jpg scan_box=953,1101,1426,1190 size=700x132
2026-12-03 11:56:11 UTC  CROP  P15 P15_c03.jpg scan_box=1449,1536,1627,1624 size=700x346
2026-12-03 11:57:07 UTC  READINGS  places=25 letters=48 seen_sha256=c63386ef7a9ce1cd4d25886483e965939dde8a121b4dcc69c0483d7e967677eb
2026-12-03 11:58:10 UTC  CROP  X01 X01_c01.jpg scan_box=956,431,1072,529 size=700x591 on=G02
2026-12-03 12:00:39 UTC  APPLY  places=25 changed=15 page_sha256=313b6a7802698c419c903cd0983dc6d607c1f6ff3ac70940866f3702a6a1771f answers_sha256=9e64dc4310f2385e1bc01040218f5c098fc715edbb6888c7ce57513e89d155ac unknown_commands=0
2026-12-03 12:00:39 UTC  DONE  all conditions hold
```
