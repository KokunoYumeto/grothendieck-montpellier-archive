# How the run worked: QA13A_34_108

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run QA13A_34_108

Page: cote 34, scan 108. Written by tools/done.py from out/progress.log, 2026-12-01 12:50:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 37 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 9 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 12:32:54 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=17
2026-12-01 12:33:16 UTC  CROP  P01 P01_c01.jpg scan_box=806,53,1057,117 size=700x178
2026-12-01 12:33:16 UTC  CROP  P02 P02_c01.jpg scan_box=1138,47,1444,130 size=700x190
2026-12-01 12:33:16 UTC  CROP  P04 P04_c01.jpg scan_box=1189,122,1413,211 size=700x278
2026-12-01 12:33:16 UTC  CROP  P05 P05_c01.jpg scan_box=601,199,970,331 size=700x250
2026-12-01 12:33:17 UTC  CROP  P06 P06_c01.jpg scan_box=540,455,793,534 size=700x219
2026-12-01 12:33:17 UTC  CROP  P06 P06_c02.jpg scan_box=823,441,1223,531 size=700x158
2026-12-01 12:33:17 UTC  CROP  P08 P08_c01.jpg scan_box=551,633,850,734 size=700x236
2026-12-01 12:33:17 UTC  CROP  P08 P08_c02.jpg scan_box=921,624,1162,714 size=700x261
2026-12-01 12:33:17 UTC  CROP  P08 P08_c03.jpg scan_box=1248,600,1559,720 size=700x270
2026-12-01 12:33:30 UTC  CROP  P02 P02_c02.jpg scan_box=1321,74,1382,105 size=700x356
2026-12-01 12:33:30 UTC  CROP  P06 P06_c03.jpg scan_box=823,474,892,502 size=700x284
2026-12-01 12:33:30 UTC  CROP  P09 P09_c01.jpg scan_box=506,824,832,939 size=700x247
2026-12-01 12:33:30 UTC  CROP  P09 P09_c02.jpg scan_box=827,813,1301,914 size=700x149
2026-12-01 12:33:31 UTC  CROP  P10 P10_c01.jpg scan_box=521,992,960,1120 size=700x204
2026-12-01 12:33:31 UTC  CROP  P10 P10_c02.jpg scan_box=951,990,1405,1108 size=700x182
2026-12-01 12:33:31 UTC  CROP  P12 P12_c01.jpg scan_box=1268,1194,1572,1293 size=700x228
2026-12-01 12:33:31 UTC  CROP  P13 P13_c01.jpg scan_box=451,1414,863,1522 size=700x183
2026-12-01 12:33:31 UTC  CROP  P13 P13_c02.jpg scan_box=887,1394,1340,1490 size=700x148
2026-12-01 12:33:51 UTC  CROP  P13 P13_c03.jpg scan_box=1343,1382,1637,1505 size=700x293
2026-12-01 12:33:52 UTC  CROP  P13 P13_c04.jpg scan_box=1376,1390,1677,1535 size=700x337 on=page.jpg
2026-12-01 12:33:52 UTC  CROP  P14 P14_c01.jpg scan_box=523,1526,1102,1644 size=700x143
2026-12-01 12:33:52 UTC  CROP  P14 P14_c02.jpg scan_box=294,1640,747,1755 size=700x178
2026-12-01 12:33:52 UTC  CROP  P15 P15_c01.jpg scan_box=846,1708,1126,1808 size=700x250
2026-12-01 12:33:52 UTC  CROP  P15 P15_c02.jpg scan_box=1112,1707,1494,1802 size=700x174
2026-12-01 12:33:52 UTC  CROP  P15 P15_c03.jpg scan_box=511,1828,680,1905 size=700x319
2026-12-01 12:33:52 UTC  CROP  P16 P16_c01.jpg scan_box=722,1942,1084,2048 size=700x205
2026-12-01 12:33:52 UTC  CROP  P16 P16_c02.jpg scan_box=1093,1935,1646,2066 size=700x166
2026-12-01 12:34:04 UTC  CROP  P03 P03_c01.jpg scan_box=396,118,1082,204 size=700x88
2026-12-01 12:34:04 UTC  CROP  P07 P07_c01.jpg scan_box=647,533,923,607 size=700x188
2026-12-01 12:34:04 UTC  CROP  P07 P07_c02.jpg scan_box=917,519,1423,602 size=700x115
2026-12-01 12:34:04 UTC  CROP  P11 P11_c01.jpg scan_box=664,1142,1181,1223 size=700x110
2026-12-01 12:34:04 UTC  CROP  P13 P13_c05.jpg scan_box=461,1424,570,1517 size=700x597
2026-12-01 12:34:04 UTC  CROP  P14 P14_c03.jpg scan_box=1338,1518,1411,1607 size=574x700
2026-12-01 12:34:05 UTC  CROP  P17 P17_c01.jpg scan_box=510,2038,1065,2108 size=700x88
2026-12-01 12:34:15 UTC  CROP  P12 P12_c02.jpg scan_box=557,1224,1077,1315 size=700x123
2026-12-01 12:34:15 UTC  CROP  P04 P04_c02.jpg scan_box=1203,135,1273,194 size=700x590
2026-12-01 12:34:15 UTC  CROP  P17 P17_c02.jpg scan_box=1053,2032,1631,2107 size=700x91
2026-12-01 12:35:04 UTC  READINGS  places=17 letters=32 seen_sha256=9918cb7569fda3fd4bf50f16a80fa924329fc33fce1bc8ab36bd87a8214a2b92
2026-12-01 12:35:24 UTC  CROP  P06 P06_c04.jpg scan_box=289,460,369,525 size=700x569
2026-12-01 12:35:24 UTC  CROP  P10 P10_c03.jpg scan_box=263,1044,363,1117 size=700x511
2026-12-01 12:35:24 UTC  CROP  P13 P13_c06.jpg scan_box=1289,1411,1359,1458 size=700x470
2026-12-01 12:35:24 UTC  CROP  P15 P15_c04.jpg scan_box=1332,1735,1377,1770 size=700x544
2026-12-01 12:35:24 UTC  CROP  P12 P12_c03.jpg scan_box=843,1256,967,1292 size=700x203 on=G03
2026-12-01 12:36:10 UTC  APPLY  places=17 changed=8 page_sha256=5b96effcb8e3040fca5e7561c46f4f6359651e42e9b34a3ac65e684795a2d628 answers_sha256=7ba3bb05b28cf4911f9350c9717fbe56041e8b013ce05eb6a1bc41cddb692421 unknown_commands=0
2026-12-01 12:36:22 UTC  DONE  all conditions hold
2026-12-01 12:44:42 UTC  DONE  all conditions hold
2026-12-01 12:49:53 UTC  APPLY  places=17 changed=11 page_sha256=dd7db1e3b516845b5b0d6d5c7d59bfed49c3deab6a0b6ab600ff2671b089a232 answers_sha256=b403f788ccd1df4d9fa0849a326c283cff0d85073ec35d39547a83e4f8999dae unknown_commands=0
2026-12-01 12:49:53 UTC  DONE  all conditions hold
2026-12-01 12:50:11 UTC  DONE  all conditions hold
```
