# How the run worked: FIXA81_77_078

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA81_77_078

Page: cote 77, scan 78. Written by tools/done.py from out/progress.log, 2026-12-01 15:44:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 48 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 4 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SKELETON | 4 |
| STROKE | 17 |

| confidence | places |
|---|---|
| high | 12 |
| low | 6 |
| medium | 9 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:32:12 UTC  PLACES  places=27 pictures=5 his=0 placed_by_map=26
2026-12-01 15:32:38 UTC  CROP  P01 P01_c01.jpg scan_box=1260,131,1515,225 size=700x258
2026-12-01 15:32:38 UTC  CROP  P02 P02_c01.jpg scan_box=584,225,916,324 size=700x209
2026-12-01 15:32:38 UTC  CROP  P03 P03_c01.jpg scan_box=187,340,448,427 size=700x233
2026-12-01 15:32:38 UTC  CROP  P04 P04_c01.jpg scan_box=1113,329,1240,407 size=700x430
2026-12-01 15:32:38 UTC  CROP  P05 P05_c01.jpg scan_box=1386,320,1612,402 size=700x254
2026-12-01 15:32:38 UTC  CROP  P06 P06_c01.jpg scan_box=133,438,1065,535 size=700x73
2026-12-01 15:32:38 UTC  CROP  P07 P07_c01.jpg scan_box=210,547,363,632 size=700x389
2026-12-01 15:32:39 UTC  CROP  P08 P08_c01.jpg scan_box=444,534,764,629 size=700x208
2026-12-01 15:32:39 UTC  CROP  P09 P09_c01.jpg scan_box=748,465,924,587 size=700x485
2026-12-01 15:32:55 UTC  CROP  P06 P06_c02.jpg scan_box=825,431,1076,503 size=700x201
2026-12-01 15:32:55 UTC  CROP  P10 P10_c01.jpg scan_box=652,614,955,692 size=700x180
2026-12-01 15:32:56 UTC  CROP  P10 P10_c02.jpg scan_box=956,589,1192,669 size=700x237
2026-12-01 15:32:56 UTC  CROP  P10 P10_c03.jpg scan_box=605,670,1123,749 size=700x107
2026-12-01 15:32:56 UTC  CROP  P12 P12_c01.jpg scan_box=641,822,1036,911 size=700x158
2026-12-01 15:32:56 UTC  CROP  P14 P14_c01.jpg scan_box=1034,953,1443,1087 size=700x229
2026-12-01 15:32:56 UTC  CROP  P15 P15_c01.jpg scan_box=596,1065,1068,1210 size=700x215
2026-12-01 15:32:56 UTC  CROP  P16 P16_c01.jpg scan_box=604,1304,1026,1421 size=700x194
2026-12-01 15:32:56 UTC  CROP  P16 P16_c02.jpg scan_box=1030,1306,1297,1417 size=700x291
2026-12-01 15:33:06 UTC  CROP  P17 P17_c01.jpg scan_box=651,1433,1144,1534 size=700x143
2026-12-01 15:33:06 UTC  CROP  P18 P18_c01.jpg scan_box=247,1576,495,1667 size=700x257
2026-12-01 15:33:07 UTC  CROP  P19 P19_c01.jpg scan_box=467,1486,1084,1580 size=700x107
2026-12-01 15:33:07 UTC  CROP  P19 P19_c02.jpg scan_box=1052,1469,1624,1553 size=700x103
2026-12-01 15:33:07 UTC  CROP  P19 P19_c03.jpg scan_box=551,1555,777,1634 size=700x245
2026-12-01 15:33:07 UTC  CROP  P21 P21_c01.jpg scan_box=1211,1526,1325,1603 size=700x473
2026-12-01 15:33:07 UTC  CROP  P23 P23_c01.jpg scan_box=861,1639,963,1729 size=700x618
2026-12-01 15:33:07 UTC  CROP  P25 P25_c01.jpg scan_box=1130,1623,1238,1718 size=700x616
2026-12-01 15:33:07 UTC  CROP  P26 P26_c01.jpg scan_box=1219,1585,1503,1696 size=700x274
2026-12-01 15:33:17 UTC  CROP  P28 P28_c01.jpg scan_box=875,1754,1477,1866 size=700x130
2026-12-01 15:33:17 UTC  CROP  P30 P30_c01.jpg scan_box=325,1870,428,1947 size=700x523
2026-12-01 15:33:17 UTC  CROP  P31 P31_c01.jpg scan_box=917,1841,1188,1942 size=700x261
2026-12-01 15:33:17 UTC  CROP  P32 P32_c01.jpg scan_box=470,1990,961,2163 size=700x247
2026-12-01 15:33:18 UTC  CROP  P33 P33_c01.jpg scan_box=1056,2138,1167,2225 size=700x549
2026-12-01 15:33:18 UTC  CROP  P34 P34_c01.jpg scan_box=29,528,215,655 size=700x478
2026-12-01 15:33:18 UTC  CROP  P34 P34_c02.jpg scan_box=19,633,371,820 size=700x372
2026-12-01 15:33:18 UTC  CROP  P34 P34_c03.jpg scan_box=20,785,299,1023 size=700x597
2026-12-01 15:33:33 UTC  CROP  P34 P34_c04.jpg scan_box=11,486,220,716 size=636x700
2026-12-01 15:33:33 UTC  CROP  P34 P34_c05.jpg scan_box=207,636,384,819 size=677x700
2026-12-01 15:33:34 UTC  CROP  P34 P34_c06.jpg scan_box=11,911,175,1048 size=700x585
2026-12-01 15:33:34 UTC  CROP  P15 P15_c02.jpg scan_box=714,1050,1074,1182 size=700x257
2026-12-01 15:33:34 UTC  CROP  P10 P10_c04.jpg scan_box=985,594,1137,647 size=700x244
2026-12-01 15:33:34 UTC  CROP  P19 P19_c04.jpg scan_box=1054,1478,1253,1549 size=700x250
2026-12-01 15:33:34 UTC  CROP  P28 P28_c02.jpg scan_box=876,1739,1460,1843 size=700x125
2026-12-01 15:33:34 UTC  CROP  P32 P32_c02.jpg scan_box=542,1982,617,2092 size=477x700
2026-12-01 15:33:55 UTC  CROP  P17 P17_c02.jpg scan_box=1004,1440,1130,1514 size=700x411
2026-12-01 15:33:55 UTC  CROP  P14 P14_c02.jpg scan_box=1034,1000,1430,1087 size=700x154
2026-12-01 15:33:55 UTC  CROP  P05 P05_c02.jpg scan_box=1470,315,1612,395 size=700x394
2026-12-01 15:33:55 UTC  CROP  P31 P31_c02.jpg scan_box=240,1790,318,1893 size=530x700
2026-12-01 15:33:55 UTC  CROP  P34 P34_c07.jpg scan_box=11,978,110,1049 size=700x502
2026-12-01 15:34:45 UTC  READINGS  places=27 letters=43 seen_sha256=498bf5663153860fe244a4ba71076568c5e1d7c1cd515aa1b005622df0ec00e9
2026-12-01 15:35:18 UTC  CROP  P10 P10_c05.jpg scan_box=949,515,1215,674 size=700x418
2026-12-01 15:35:18 UTC  CROP  P09 P09_c02.jpg scan_box=748,530,968,606 size=700x242
2026-12-01 15:35:18 UTC  CROP  P15 P15_c03.jpg scan_box=239,1130,358,1234 size=700x612
2026-12-01 15:35:18 UTC  CROP  P19 P19_c05.jpg scan_box=1432,1473,1619,1543 size=700x262
2026-12-01 15:35:18 UTC  CROP  P26 P26_c02.jpg scan_box=1405,1629,1512,1689 size=700x393
2026-12-01 15:35:18 UTC  CROP  P34 P34_c08.jpg scan_box=23,486,321,620 size=700x315
2026-12-01 15:35:18 UTC  CROP  P06 P06_c03.jpg scan_box=136,437,555,547 size=700x184
2026-12-01 15:38:40 UTC  APPLY  places=27 changed=10 page_sha256=be351f5d6b7fc2e9bb238a768754f54f4f097f04f09ecc590e47074a9c4be135 answers_sha256=6df45b0feb7e09cd80f65cf491caf660c6b7c1d16b1ae7387d9cad5823043219 unknown_commands=0
2026-12-01 15:39:05 UTC  DONE  all conditions hold
2026-12-01 15:44:44 UTC  DONE  all conditions hold
```
