# How the run worked: FIXW01_34_070

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXW01_34_070

Page: cote 34, scan 70. Written by tools/done.py from out/progress.log, 2026-11-30 13:33:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 33 |
| steps 3 and 4, cut with crop.py | 8 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 5 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 11 |
| low | 5 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## The log

```
2026-11-30 13:01:33 UTC  PLACES  places=21 pictures=5 his=0 placed_by_map=20
2026-11-30 13:02:01 UTC  CROP  P01 P01_c01.jpg scan_box=1065,30,1616,125 size=700x121
2026-11-30 13:02:01 UTC  CROP  P01 P01_c02.jpg scan_box=250,109,624,189 size=700x150
2026-11-30 13:02:01 UTC  CROP  P01 P01_c03.jpg scan_box=1180,111,1426,189 size=700x222
2026-11-30 13:02:01 UTC  CROP  P02 P02_c01.jpg scan_box=562,297,747,430 size=700x503
2026-11-30 13:02:01 UTC  CROP  P06 P06_c01.jpg scan_box=732,531,1250,598 size=700x91
2026-11-30 13:02:01 UTC  CROP  P08 P08_c01.jpg scan_box=1366,648,1447,729 size=700x700
2026-11-30 13:02:01 UTC  CROP  P09 P09_c01.jpg scan_box=285,728,815,828 size=700x132
2026-11-30 13:02:11 UTC  CROP  P10 P10_c01.jpg scan_box=452,827,763,956 size=700x290
2026-11-30 13:02:11 UTC  CROP  P10 P10_c02.jpg scan_box=761,827,1055,960 size=700x317
2026-11-30 13:02:11 UTC  CROP  P10 P10_c03.jpg scan_box=1049,831,1400,956 size=700x249
2026-11-30 13:02:11 UTC  CROP  P10 P10_c04.jpg scan_box=453,956,866,1032 size=700x129
2026-11-30 13:02:11 UTC  CROP  P10 P10_c05.jpg scan_box=863,957,1408,1032 size=700x96
2026-11-30 13:02:12 UTC  CROP  P12 P12_c01.jpg scan_box=522,1047,700,1134 size=700x342
2026-11-30 13:02:12 UTC  CROP  P14 P14_c01.jpg scan_box=299,1142,1079,1228 size=700x77 on=G03
2026-11-30 13:02:12 UTC  CROP  P15 P15_c01.jpg scan_box=654,1209,970,1282 size=700x162
2026-11-30 13:02:21 UTC  CROP  P17 P17_c01.jpg scan_box=276,1263,677,1328 size=700x113
2026-11-30 13:02:21 UTC  CROP  P17 P17_c02.jpg scan_box=666,1250,1136,1325 size=700x112
2026-11-30 13:02:21 UTC  CROP  P19 P19_c01.jpg scan_box=1306,1323,1488,1393 size=700x269
2026-11-30 13:02:21 UTC  CROP  P20 P20_c01.jpg scan_box=1026,1677,1138,1825 size=530x700
2026-11-30 13:02:21 UTC  CROP  P20 P20_c02.jpg scan_box=1435,1887,1582,1990 size=700x490
2026-11-30 13:02:21 UTC  CROP  P20 P20_c03.jpg scan_box=1216,1973,1404,2053 size=700x298
2026-11-30 13:02:21 UTC  CROP  P20 P20_c04.jpg scan_box=1079,2046,1542,2109 size=700x95
2026-11-30 13:02:21 UTC  CROP  P21 P21_c01.jpg scan_box=9,1298,300,1641 size=594x700 on=G05
2026-11-30 13:02:21 UTC  CROP  P21 P21_c02.jpg scan_box=6,1626,303,1910 size=700x669 on=G05
2026-11-30 13:02:21 UTC  CROP  P21 P21_c03.jpg scan_box=7,1888,329,2128 size=700x522 on=G05
2026-11-30 13:02:35 UTC  CROP  P21 P21_c04.jpg scan_box=3,1288,309,1757 size=457x700 on=G05
2026-11-30 13:02:35 UTC  CROP  P21 P21_c05.jpg scan_box=3,1669,324,2131 size=486x700 on=G05
2026-11-30 13:02:54 UTC  CROP  P01 P01_c04.jpg scan_box=253,46,854,122 size=700x89
2026-11-30 13:02:54 UTC  CROP  P01 P01_c05.jpg scan_box=845,51,1294,128 size=700x120
2026-11-30 13:02:54 UTC  CROP  P01 P01_c06.jpg scan_box=271,195,945,277 size=700x85
2026-11-30 13:02:55 UTC  CROP  P01 P01_c07.jpg scan_box=931,172,1580,273 size=700x109
2026-11-30 13:02:55 UTC  CROP  P18 P18_c01.jpg scan_box=534,1326,752,1403 size=700x247
2026-11-30 13:02:55 UTC  CROP  P20 P20_c05.jpg scan_box=312,1843,1003,1922 size=700x80
2026-11-30 13:03:29 UTC  READINGS  places=21 letters=40 seen_sha256=47cfce90a59cd935b13e720a2c7920cc97ba3774f209b78d77694548e650c2c2
2026-11-30 13:03:40 UTC  CROP  P16 P16_c01.jpg scan_box=1039,1198,1457,1263 size=700x109
2026-11-30 13:03:41 UTC  CROP  P07 P07_c01.jpg scan_box=590,673,669,731 size=700x514
2026-11-30 13:03:41 UTC  CROP  P01 P01_c08.jpg scan_box=824,118,1126,184 size=700x153
2026-11-30 13:03:41 UTC  CROP  P01 P01_c09.jpg scan_box=363,123,591,192 size=700x212
2026-11-30 13:03:41 UTC  CROP  P20 P20_c06.jpg scan_box=755,2048,947,2125 size=700x281
2026-11-30 13:04:01 UTC  CROP  P16 P16_c02.jpg scan_box=1006,1198,1420,1257 size=700x100
2026-11-30 13:04:02 UTC  CROP  P20 P20_c07.jpg scan_box=901,2054,1084,2121 size=700x256
2026-11-30 13:04:02 UTC  CROP  P14 P14_c02.jpg scan_box=292,1144,584,1231 size=700x209
2026-11-30 13:04:36 UTC  APPLY  places=21 changed=14 page_sha256=8dc7b0e414c9a043ab45bba864afa885b040bbc40ce19b2e4c1ab5f6c2b20b11 answers_sha256=ca1acc330e6a1ca05e429ff27720bdef8975a633efbaa35e951a0e9827feae17 unknown_commands=0
2026-11-30 13:04:36 UTC  DONE  all conditions hold
2026-11-30 13:33:03 UTC  DONE  all conditions hold
```
