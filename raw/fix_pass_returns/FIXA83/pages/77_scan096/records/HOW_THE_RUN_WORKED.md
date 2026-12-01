# How the run worked: FIXA83_77_096

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA83_77_096

Page: cote 77, scan 96. Written by tools/done.py from out/progress.log, 2026-12-01 11:00:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 42 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 18 |
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 3 |
| PLAIN | 5 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 16 |
| low | 3 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 10:56:11 UTC  PLACES  places=27 pictures=5 his=0 placed_by_map=0
2026-12-01 10:56:35 UTC  CROP  P01 P01_c01.jpg scan_box=1421,80,1537,180 size=700x603
2026-12-01 10:56:35 UTC  CROP  P02 P02_c01.jpg scan_box=384,171,459,233 size=700x579
2026-12-01 10:56:36 UTC  CROP  P03 P03_c01.jpg scan_box=488,134,730,266 size=700x382
2026-12-01 10:56:36 UTC  CROP  P04 P04_c01.jpg scan_box=1102,172,1229,251 size=700x435
2026-12-01 10:56:36 UTC  CROP  P05 P05_c01.jpg scan_box=237,300,334,361 size=700x440
2026-12-01 10:56:37 UTC  CROP  P06 P06_c01.jpg scan_box=1567,272,1661,374 size=645x700
2026-12-01 10:56:37 UTC  CROP  P07 P07_c01.jpg scan_box=538,489,646,587 size=700x635
2026-12-01 10:56:37 UTC  CROP  P08 P08_c01.jpg scan_box=681,512,804,589 size=700x438
2026-12-01 10:56:37 UTC  CROP  P09 P09_c01.jpg scan_box=934,530,1034,584 size=700x378
2026-12-01 10:56:38 UTC  CROP  P10 P10_c01.jpg scan_box=1061,518,1256,616 size=700x352
2026-12-01 10:56:38 UTC  CROP  P11 P11_c01.jpg scan_box=659,622,1044,796 size=700x316
2026-12-01 10:56:38 UTC  CROP  P12 P12_c01.jpg scan_box=196,842,601,926 size=700x145 on=G02
2026-12-01 10:56:39 UTC  CROP  P13 P13_c01.jpg scan_box=746,890,1055,989 size=700x224 on=G02
2026-12-01 10:56:39 UTC  CROP  P14 P14_c01.jpg scan_box=1058,897,1341,982 size=700x210
2026-12-01 10:56:39 UTC  CROP  P15 P15_c01.jpg scan_box=1378,881,1648,966 size=700x220
2026-12-01 10:56:54 UTC  CROP  P16 P16_c01.jpg scan_box=87,999,614,1147 size=700x197 on=page.jpg
2026-12-01 10:56:54 UTC  CROP  P16 P16_c02.jpg scan_box=605,1015,1116,1135 size=700x164 on=page.jpg
2026-12-01 10:56:55 UTC  CROP  P16 P16_c03.jpg scan_box=1179,999,1542,1227 size=700x440 on=page.jpg
2026-12-01 10:56:55 UTC  CROP  P16 P16_c04.jpg scan_box=227,1218,925,1394 size=700x177 on=page.jpg
2026-12-01 10:56:56 UTC  CROP  P16 P16_c05.jpg scan_box=992,1226,1562,1382 size=700x192 on=page.jpg
2026-12-01 10:56:56 UTC  CROP  P17 P17_c01.jpg scan_box=416,1376,977,1498 size=700x152
2026-12-01 10:56:56 UTC  CROP  P18 P18_c01.jpg scan_box=1235,1400,1550,1494 size=700x209
2026-12-01 10:56:57 UTC  CROP  P19 P19_c01.jpg scan_box=214,1532,406,1591 size=700x215
2026-12-01 10:56:57 UTC  CROP  P19 P19_c02.jpg scan_box=195,1585,383,1693 size=700x402 on=page.jpg
2026-12-01 10:56:58 UTC  CROP  P20 P20_c01.jpg scan_box=251,1658,773,1748 size=700x121 on=G04
2026-12-01 10:57:04 UTC  CROP  P20 P20_c02.jpg scan_box=254,1742,808,1856 size=700x144 on=G04
2026-12-01 10:57:04 UTC  CROP  P20 P20_c03.jpg scan_box=827,1739,1218,1852 size=700x202 on=G04
2026-12-01 10:57:04 UTC  CROP  P21 P21_c01.jpg scan_box=831,1908,1151,1994 size=700x188 on=G05
2026-12-01 10:57:05 UTC  CROP  P22 P22_c01.jpg scan_box=1122,1831,1446,1977 size=700x315
2026-12-01 10:57:05 UTC  CROP  P23 P23_c01.jpg scan_box=1170,1890,1470,1999 size=700x254
2026-12-01 10:57:06 UTC  CROP  P24 P24_c01.jpg scan_box=533,1996,1053,2092 size=700x129
2026-12-01 10:57:09 UTC  CROP  P25 P25_c01.jpg scan_box=432,2061,930,2219 size=700x222
2026-12-01 10:57:09 UTC  CROP  P26 P26_c01.jpg scan_box=227,2210,498,2322 size=700x289 on=page.jpg
2026-12-01 10:57:10 UTC  CROP  P27 P27_c01.jpg scan_box=569,2202,1184,2330 size=700x146 on=page.jpg
2026-12-01 10:57:10 UTC  CROP  P27 P27_c02.jpg scan_box=1092,2206,1343,2314 size=700x301 on=page.jpg
2026-12-01 10:57:36 UTC  CROP  P11 P11_c02.jpg scan_box=808,641,1016,726 size=700x286 on=G02
2026-12-01 10:57:37 UTC  CROP  P11 P11_c03.jpg scan_box=1330,662,1650,750 size=700x192 on=G02
2026-12-01 10:57:38 UTC  CROP  P16 P16_c06.jpg scan_box=282,1027,698,1155 size=700x215 on=page.jpg
2026-12-01 10:57:40 UTC  CROP  P19 P19_c03.jpg scan_box=215,1593,319,1685 size=700x619 on=page.jpg
2026-12-01 10:57:45 UTC  CROP  P23 P23_c02.jpg scan_box=1394,1908,1464,1958 size=700x500
2026-12-01 10:57:46 UTC  CROP  P24 P24_c02.jpg scan_box=560,1998,712,2084 size=700x396
2026-12-01 10:57:47 UTC  CROP  P27 P27_c03.jpg scan_box=872,2198,1144,2318 size=700x309 on=page.jpg
2026-12-01 10:58:27 UTC  READINGS  places=27 letters=46 seen_sha256=196b5aa175265c46e8be20ffb71b6fca3be7ecd2a2cba199341d6b74d3308dd6
2026-12-01 10:58:55 UTC  CROP  P02 P02_c02.jpg scan_box=1369,167,1450,249 size=691x700
2026-12-01 10:58:57 UTC  CROP  P02 P02_c03.jpg scan_box=1287,55,1377,133 size=700x607
2026-12-01 10:58:59 UTC  CROP  P03 P03_c02.jpg scan_box=488,146,573,238 size=647x700
2026-12-01 10:59:01 UTC  CROP  P04 P04_c02.jpg scan_box=1080,157,1371,244 size=700x209
2026-12-01 10:59:03 UTC  CROP  P06 P06_c02.jpg scan_box=1231,256,1648,365 size=700x183
2026-12-01 10:59:04 UTC  CROP  P19 P19_c04.jpg scan_box=215,1525,419,1689 size=700x563 on=page.jpg
2026-12-01 10:59:06 UTC  CROP  P20 P20_c04.jpg scan_box=860,1744,1066,1854 size=700x374 on=G04
2026-12-01 11:00:07 UTC  APPLY  places=27 changed=9 page_sha256=1df746a3347a140d7237730c705259def661e3aa1723cf148f65d99b3d45087f answers_sha256=ca1075ab049fde1caf54135e496135bb014e5b9b79b50f0a765ae8d5726d7adb unknown_commands=0
2026-12-01 11:00:57 UTC  DONE  all conditions hold
```
