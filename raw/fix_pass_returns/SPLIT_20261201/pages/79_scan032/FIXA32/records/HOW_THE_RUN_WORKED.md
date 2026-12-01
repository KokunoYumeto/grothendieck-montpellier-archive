# How the run worked: FIXA32_79_032

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA32_79_032

Page: cote 79, scan 32. Written by tools/done.py from out/progress.log, 2026-12-01 15:33:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 38 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 5 |
| PLAIN | 2 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 10 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:25:55 UTC  PLACES  places=14 pictures=3 his=0 placed_by_map=14
2026-12-01 15:26:21 UTC  CROP  P01 P01_c01.jpg scan_box=1001,26,1189,135 size=700x406
2026-12-01 15:26:22 UTC  CROP  P01 P01_c02.jpg scan_box=1186,79,1332,144 size=700x312
2026-12-01 15:26:22 UTC  CROP  P02 P02_c01.jpg scan_box=764,160,977,239 size=700x260
2026-12-01 15:26:22 UTC  CROP  P04 P04_c01.jpg scan_box=1056,277,1164,370 size=700x603
2026-12-01 15:26:22 UTC  CROP  P04 P04_c02.jpg scan_box=1168,275,1413,371 size=700x274
2026-12-01 15:26:22 UTC  CROP  P05 P05_c01.jpg scan_box=349,375,411,441 size=658x700
2026-12-01 15:26:22 UTC  CROP  P06 P06_c01.jpg scan_box=1321,378,1454,466 size=700x463
2026-12-01 15:26:22 UTC  CROP  P08 P08_c01.jpg scan_box=1283,475,1413,573 size=700x528
2026-12-01 15:26:22 UTC  CROP  P09 P09_c01.jpg scan_box=1453,489,1607,611 size=700x555
2026-12-01 15:26:22 UTC  CROP  P09 P09_c02.jpg scan_box=237,588,510,671 size=700x213
2026-12-01 15:26:40 UTC  CROP  P05 P05_c02.jpg scan_box=349,381,423,469 size=589x700
2026-12-01 15:26:40 UTC  CROP  P11 P11_c01.jpg scan_box=1360,673,1501,751 size=700x387
2026-12-01 15:26:40 UTC  CROP  P11 P11_c02.jpg scan_box=1494,668,1649,752 size=700x379
2026-12-01 15:26:40 UTC  CROP  P12 P12_c01.jpg scan_box=378,743,596,820 size=700x247
2026-12-01 15:26:40 UTC  CROP  P12 P12_c02.jpg scan_box=829,727,1070,837 size=700x320
2026-12-01 15:26:40 UTC  CROP  P12 P12_c03.jpg scan_box=1058,723,1237,828 size=700x411
2026-12-01 15:26:41 UTC  CROP  P13 P13_c01.jpg scan_box=211,977,332,1060 size=700x480
2026-12-01 15:26:41 UTC  CROP  P13 P13_c02.jpg scan_box=348,902,601,989 size=700x241
2026-12-01 15:26:41 UTC  CROP  P13 P13_c03.jpg scan_box=592,888,796,996 size=700x371
2026-12-01 15:26:41 UTC  CROP  P13 P13_c04.jpg scan_box=862,860,1120,956 size=700x260
2026-12-01 15:26:41 UTC  CROP  P13 P13_c05.jpg scan_box=1061,847,1405,952 size=700x214
2026-12-01 15:26:41 UTC  CROP  P13 P13_c06.jpg scan_box=1119,935,1400,997 size=700x154
2026-12-01 15:26:41 UTC  CROP  P13 P13_c07.jpg scan_box=1382,927,1663,1042 size=700x286
2026-12-01 15:26:58 UTC  CROP  P13 P13_c08.jpg scan_box=405,984,688,1084 size=700x247
2026-12-01 15:26:58 UTC  CROP  P13 P13_c09.jpg scan_box=675,992,907,1072 size=700x241
2026-12-01 15:26:58 UTC  CROP  P13 P13_c10.jpg scan_box=919,987,1213,1078 size=700x217
2026-12-01 15:26:58 UTC  CROP  P14 P14_c01.jpg scan_box=369,1171,479,1245 size=700x471
2026-12-01 15:26:58 UTC  CROP  P16 P16_c01.jpg scan_box=232,1539,331,1619 size=700x566
2026-12-01 15:26:58 UTC  CROP  P16 P16_c02.jpg scan_box=546,1521,773,1606 size=700x262
2026-12-01 15:26:58 UTC  CROP  P17 P17_c01.jpg scan_box=254,1737,357,1821 size=700x571
2026-12-01 15:26:58 UTC  CROP  P17 P17_c02.jpg scan_box=338,1733,402,1817 size=533x700
2026-12-01 15:26:58 UTC  CROP  P17 P17_c03.jpg scan_box=390,1733,472,1812 size=700x674
2026-12-01 15:26:58 UTC  CROP  P18 P18_c01.jpg scan_box=1135,1699,1272,1787 size=700x450
2026-12-01 15:27:46 UTC  CROP  P05 P05_c03.jpg scan_box=1394,75,1495,147 size=700x499
2026-12-01 15:27:46 UTC  CROP  P12 P12_c04.jpg scan_box=1123,1164,1216,1275 size=586x700
2026-12-01 15:27:46 UTC  CROP  P14 P14_c02.jpg scan_box=1129,1823,1472,1906 size=700x169 on=G03
2026-12-01 15:27:46 UTC  CROP  P13 P13_c11.jpg scan_box=1326,964,1496,1051 size=700x358
2026-12-01 15:27:46 UTC  CROP  P18 P18_c02.jpg scan_box=1313,381,1445,462 size=700x430 on=G01
2026-12-01 15:28:18 UTC  READINGS  places=14 letters=21 seen_sha256=d170960dd10fe612c84b24803eee6c051c8960211a49359cd7c13a046f01fd98
2026-12-01 15:29:00 UTC  CROP  P01 P01_c03.jpg scan_box=1028,62,1326,144 size=700x193
2026-12-01 15:29:00 UTC  CROP  P12 P12_c05.jpg scan_box=821,732,1070,837 size=700x295
2026-12-01 15:29:00 UTC  CROP  P13 P13_c12.jpg scan_box=634,896,761,997 size=700x557
2026-12-01 15:29:00 UTC  CROP  P18 P18_c03.jpg scan_box=961,1700,1277,1902 size=700x447
2026-12-01 15:30:44 UTC  APPLY  places=14 changed=6 page_sha256=32b0faccd581a57cafaac1eecbedb24deec74fb1c34e957ecd81b7c0018fd1e2 answers_sha256=393da5b2bc2765f8844a807467583057dd1f0eb1a3db605369f00e5eed899b05 unknown_commands=0
2026-12-01 15:31:50 UTC  APPLY  places=14 changed=6 page_sha256=25f15199df2376a0023ef211fc0af7cbb22c2fb9a2ab5f88ba7009d2c582ddfa answers_sha256=2af84505c695b4bedfb430c5803ab49faa39383b7c07385a4b497fecb541f969 unknown_commands=0
2026-12-01 15:32:32 UTC  DONE  all conditions hold
2026-12-01 15:33:19 UTC  DONE  all conditions hold
```
