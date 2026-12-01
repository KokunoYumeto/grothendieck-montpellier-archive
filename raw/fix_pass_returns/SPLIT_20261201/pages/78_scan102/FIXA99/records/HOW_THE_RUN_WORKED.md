# How the run worked: FIXA99_78_102

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA99_78_102

Page: cote 78, scan 102. Written by tools/done.py from out/progress.log, 2026-12-01 15:39:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 11 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 17 |

| confidence | places |
|---|---|
| high | 19 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 15:25:08 UTC  PLACES  places=23 pictures=4 his=0 placed_by_map=23
2026-12-01 15:25:41 UTC  CROP  P01 P01_c01.jpg scan_box=791,388,1113,508 size=700x261
2026-12-01 15:25:41 UTC  CROP  P03 P03_c01.jpg scan_box=735,627,1076,726 size=700x203
2026-12-01 15:25:41 UTC  CROP  P04 P04_c01.jpg scan_box=260,697,848,792 size=700x113
2026-12-01 15:25:41 UTC  CROP  P04 P04_c02.jpg scan_box=817,698,1350,784 size=700x113
2026-12-01 15:25:41 UTC  CROP  P05 P05_c01.jpg scan_box=896,773,1259,904 size=700x253
2026-12-01 15:25:41 UTC  CROP  P05 P05_c02.jpg scan_box=1246,772,1660,908 size=700x230
2026-12-01 15:25:41 UTC  CROP  P07 P07_c01.jpg scan_box=1240,868,1365,993 size=700x700
2026-12-01 15:25:41 UTC  CROP  P08 P08_c01.jpg scan_box=732,974,1010,1083 size=700x274
2026-12-01 15:25:41 UTC  CROP  P09 P09_c01.jpg scan_box=14,1039,299,1407 size=542x700
2026-12-01 15:25:41 UTC  CROP  P09 P09_c02.jpg scan_box=528,1060,1105,1161 size=700x123
2026-12-01 15:25:41 UTC  CROP  P10 P10_c01.jpg scan_box=1123,1049,1507,1144 size=700x173
2026-12-01 15:25:42 UTC  CROP  P12 P12_c01.jpg scan_box=855,1129,1068,1238 size=700x358
2026-12-01 15:25:42 UTC  CROP  P13 P13_c01.jpg scan_box=1118,1121,1376,1243 size=700x331
2026-12-01 15:25:42 UTC  CROP  P15 P15_c01.jpg scan_box=438,1353,726,1444 size=700x221
2026-12-01 15:25:42 UTC  CROP  P16 P16_c01.jpg scan_box=535,1487,632,1572 size=700x613
2026-12-01 15:25:42 UTC  CROP  P17 P17_c01.jpg scan_box=741,1478,1113,1587 size=700x205
2026-12-01 15:25:42 UTC  CROP  P18 P18_c01.jpg scan_box=1129,1485,1422,1590 size=700x251
2026-12-01 15:25:42 UTC  CROP  P19 P19_c01.jpg scan_box=239,1612,437,1693 size=700x286
2026-12-01 15:25:42 UTC  CROP  P20 P20_c01.jpg scan_box=480,1582,1056,1705 size=700x149
2026-12-01 15:25:42 UTC  CROP  P21 P21_c01.jpg scan_box=1096,1609,1304,1703 size=700x316
2026-12-01 15:25:42 UTC  CROP  P23 P23_c01.jpg scan_box=243,1730,548,1853 size=700x282
2026-12-01 15:25:42 UTC  CROP  P24 P24_c01.jpg scan_box=556,1722,902,1818 size=700x194
2026-12-01 15:25:42 UTC  CROP  P25 P25_c01.jpg scan_box=920,1711,1302,1823 size=700x205
2026-12-01 15:25:42 UTC  CROP  P25 P25_c02.jpg scan_box=1338,1719,1616,1817 size=700x247
2026-12-01 15:25:42 UTC  CROP  P26 P26_c01.jpg scan_box=1121,1851,1334,1934 size=700x273
2026-12-01 15:25:42 UTC  CROP  P27 P27_c01.jpg scan_box=272,1989,438,2081 size=700x388
2026-12-01 15:25:42 UTC  CROP  P28 P28_c01.jpg scan_box=575,1978,740,2079 size=700x428
2026-12-01 15:26:31 UTC  READINGS  places=23 letters=30 seen_sha256=974e2a6678a31da4aa06caad48d393ddd747cbb205f6e83d1071a8b1f670e2f4
2026-12-01 15:26:49 UTC  CROP  P03 P03_c02.jpg scan_box=522,623,687,723 size=700x424
2026-12-01 15:26:49 UTC  CROP  P04 P04_c03.jpg scan_box=536,703,749,771 size=700x223
2026-12-01 15:26:49 UTC  CROP  P05 P05_c03.jpg scan_box=938,793,1080,890 size=700x478
2026-12-01 15:26:49 UTC  CROP  P05 P05_c04.jpg scan_box=1123,798,1213,896 size=643x700
2026-12-01 15:26:49 UTC  CROP  P07 P07_c02.jpg scan_box=539,925,865,1012 size=700x187
2026-12-01 15:26:49 UTC  CROP  P08 P08_c02.jpg scan_box=1365,1014,1605,1099 size=700x248
2026-12-01 15:26:49 UTC  CROP  P08 P08_c03.jpg scan_box=1166,1037,1469,1124 size=700x201 on=G03
2026-12-01 15:26:50 UTC  CROP  P10 P10_c02.jpg scan_box=1234,1061,1409,1142 size=700x324
2026-12-01 15:26:50 UTC  CROP  P10 P10_c03.jpg scan_box=353,636,458,702 size=700x440 on=G02
2026-12-01 15:26:50 UTC  CROP  P16 P16_c02.jpg scan_box=514,1502,595,1573 size=700x614
2026-12-01 15:26:50 UTC  CROP  P25 P25_c03.jpg scan_box=1064,1721,1163,1810 size=700x629
2026-12-01 15:30:45 UTC  APPLY  places=23 changed=5 page_sha256=c7a478e8a265dbbdb648fcad9fb18e45c70e568156669b8505c61fd21d938abe answers_sha256=100d764670b607289b4ded51046eb09c4929bf504e9af27fb861ab5038e90a33 unknown_commands=0
2026-12-01 15:30:46 UTC  DONE  all conditions hold
2026-12-01 15:39:11 UTC  DONE  all conditions hold
```
