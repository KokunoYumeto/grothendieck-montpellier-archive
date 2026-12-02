# How the run worked: Q161x4_02_161-4_012

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x4_02_161-4_012

Page: cote 161-4, scan 12. Written by tools/done.py from out/progress.log, 2026-12-02 09:15:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 36 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 37 |
| steps 3 and 4, cut with crop.py | 9 |
| crops refused (the page's crops used up) | 0 |

## Places

36 places listed.

| by choice | places |
|---|---|
| a letter | 27 |
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 7 |
| STROKE | 16 |

| confidence | places |
|---|---|
| high | 25 |
| low | 5 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 30 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:54:06 UTC  PLACES  places=36 pictures=4 his=0 placed_by_map=37
2026-12-02 08:55:50 UTC  CROP  P02 P02_c01.jpg scan_box=112,72,799,238 size=700x169
2026-12-02 08:55:51 UTC  CROP  P03 P03_c01.jpg scan_box=1012,21,1194,167 size=700x562
2026-12-02 08:55:51 UTC  CROP  P04 P04_c01.jpg scan_box=1022,165,1118,243 size=700x569
2026-12-02 08:55:51 UTC  CROP  P05 P05_c01.jpg scan_box=1089,155,1206,250 size=700x568
2026-12-02 08:55:51 UTC  CROP  P06 P06_c01.jpg scan_box=1043,197,1184,279 size=700x407
2026-12-02 08:55:51 UTC  CROP  P07 P07_c01.jpg scan_box=1249,19,1629,78 size=700x109
2026-12-02 08:55:51 UTC  CROP  P07 P07_c02.jpg scan_box=1249,108,1653,182 size=700x128
2026-12-02 08:55:51 UTC  CROP  P08 P08_c01.jpg scan_box=1230,175,1656,246 size=700x117
2026-12-02 08:55:52 UTC  CROP  P09 P09_c01.jpg scan_box=1239,208,1643,292 size=700x146
2026-12-02 08:55:52 UTC  CROP  P10 P10_c01.jpg scan_box=149,307,697,370 size=700x80
2026-12-02 08:55:52 UTC  CROP  P11 P11_c01.jpg scan_box=871,267,1565,353 size=700x87
2026-12-02 08:55:52 UTC  CROP  P12 P12_c01.jpg scan_box=1314,345,1664,504 size=700x318
2026-12-02 08:55:52 UTC  CROP  P13 P13_c01.jpg scan_box=157,459,481,529 size=700x151
2026-12-02 08:55:52 UTC  CROP  P15 P15_c01.jpg scan_box=1252,508,1644,573 size=700x116
2026-12-02 08:55:52 UTC  CROP  P16 P16_c01.jpg scan_box=1264,555,1346,609 size=700x461
2026-12-02 08:55:53 UTC  CROP  P17 P17_c01.jpg scan_box=1248,683,1443,745 size=700x223
2026-12-02 08:55:53 UTC  CROP  P18 P18_c01.jpg scan_box=1511,667,1709,739 size=700x255
2026-12-02 08:55:53 UTC  CROP  P19 P19_c01.jpg scan_box=542,796,851,892 size=700x217
2026-12-02 08:55:53 UTC  CROP  P20 P20_c01.jpg scan_box=816,857,1264,938 size=700x127
2026-12-02 08:55:53 UTC  CROP  P21 P21_c01.jpg scan_box=1270,853,1459,939 size=700x319
2026-12-02 08:55:53 UTC  CROP  P22 P22_c01.jpg scan_box=419,916,531,1011 size=700x594
2026-12-02 08:55:54 UTC  CROP  P23 P23_c01.jpg scan_box=671,922,803,994 size=700x382
2026-12-02 08:55:54 UTC  CROP  P24 P24_c01.jpg scan_box=923,921,1124,1001 size=700x279
2026-12-02 08:55:54 UTC  CROP  P25 P25_c01.jpg scan_box=1030,971,1425,1071 size=700x177
2026-12-02 08:55:54 UTC  CROP  P26 P26_c01.jpg scan_box=1405,980,1655,1069 size=700x249
2026-12-02 08:55:54 UTC  CROP  P27 P27_c01.jpg scan_box=1058,1054,1304,1131 size=700x219
2026-12-02 08:55:54 UTC  CROP  P28 P28_c01.jpg scan_box=1264,1205,1546,1278 size=700x181
2026-12-02 08:55:54 UTC  CROP  P30 P30_c01.jpg scan_box=168,1206,596,1265 size=700x96
2026-12-02 08:55:55 UTC  CROP  P31 P31_c01.jpg scan_box=694,1066,1089,1185 size=700x211
2026-12-02 08:55:55 UTC  CROP  P32 P32_c01.jpg scan_box=611,1169,857,1281 size=700x319
2026-12-02 08:55:55 UTC  CROP  P34 P34_c01.jpg scan_box=636,1347,1051,1412 size=700x110
2026-12-02 08:55:55 UTC  CROP  P35 P35_c01.jpg scan_box=597,1394,826,1455 size=700x186
2026-12-02 08:55:55 UTC  CROP  P36 P36_c01.jpg scan_box=896,1383,1132,1444 size=700x181
2026-12-02 08:55:55 UTC  CROP  P37 P37_c01.jpg scan_box=1148,1373,1522,1536 size=700x305
2026-12-02 08:55:56 UTC  CROP  P38 P38_c01.jpg scan_box=0,204,185,531 size=396x700 on=page.jpg
2026-12-02 08:55:56 UTC  CROP  P40 P40_c01.jpg scan_box=614,1166,852,1281 size=700x338 on=G03
2026-12-02 08:55:56 UTC  CROP  P41 P41_c01.jpg scan_box=681,1063,1097,1191 size=700x215 on=G03
2026-12-02 08:58:30 UTC  READINGS  places=36 letters=71 seen_sha256=314d148d34698695f7113c8d725abed88979fa7cdd7b5a5d258718a82dd2c6b3
2026-12-02 09:06:23 UTC  CROP  P07 P07_c03.jpg scan_box=1494,63,1689,119 size=700x201
2026-12-02 09:06:24 UTC  CROP  P09 P09_c02.jpg scan_box=117,226,651,323 size=700x127
2026-12-02 09:06:24 UTC  CROP  P15 P15_c02.jpg scan_box=1332,509,1576,565 size=700x161
2026-12-02 09:06:24 UTC  CROP  P31 P31_c02.jpg scan_box=777,1106,1103,1186 size=700x172
2026-12-02 09:06:24 UTC  CROP  P40 P40_c02.jpg scan_box=6,248,177,332 size=700x344 on=G01
2026-12-02 09:06:24 UTC  CROP  P41 P41_c02.jpg scan_box=617,1180,852,1281 size=700x301 on=G03
2026-12-02 09:06:25 UTC  CROP  X01 X01_c01.jpg scan_box=1022,166,1174,268 size=700x470 on=G01
2026-12-02 09:08:00 UTC  CROP  P31 P31_c03.jpg scan_box=893,1124,1106,1181 size=700x187
2026-12-02 09:08:00 UTC  CROP  X02 X02_c01.jpg scan_box=1084,184,1171,270 size=700x692 on=G01
2026-12-02 09:11:54 UTC  APPLY  places=36 changed=8 page_sha256=45788198af6a29c47c6c74edc671f6bb38ddc3e9bbbf1de805f7e7ef28856f43 answers_sha256=b648f8b657c68bda5d94d5fde0cb10af8b639ac8a8d15c01981187f09c3a4823 unknown_commands=0
2026-12-02 09:11:54 UTC  DONE  all conditions hold
2026-12-02 09:14:00 UTC  APPLY  places=36 changed=8 page_sha256=45788198af6a29c47c6c74edc671f6bb38ddc3e9bbbf1de805f7e7ef28856f43 answers_sha256=d5e0d4715adf396e5ec91aac65605519eee9775d60cc60042692d0038c2e733a unknown_commands=0
2026-12-02 09:14:01 UTC  DONE  all conditions hold
2026-12-02 09:15:51 UTC  DONE  all conditions hold
```
