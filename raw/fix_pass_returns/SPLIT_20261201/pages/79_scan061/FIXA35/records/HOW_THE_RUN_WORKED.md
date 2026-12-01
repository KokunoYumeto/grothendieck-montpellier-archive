# How the run worked: FIXA35_79_061

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA35_79_061

Page: cote 79, scan 61. Written by tools/done.py from out/progress.log, 2026-12-01 15:37:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:27:55 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=12
2026-12-01 15:28:27 UTC  CROP  P03 P03_c01.jpg scan_box=600,512,928,615 size=700x220
2026-12-01 15:28:27 UTC  CROP  P04 P04_c01.jpg scan_box=633,706,882,798 size=700x259
2026-12-01 15:28:27 UTC  CROP  P04 P04_c02.jpg scan_box=946,678,1375,775 size=700x158
2026-12-01 15:28:27 UTC  CROP  P05 P05_c01.jpg scan_box=698,815,875,913 size=700x388
2026-12-01 15:28:27 UTC  CROP  P06 P06_c01.jpg scan_box=876,768,1046,882 size=700x469
2026-12-01 15:28:27 UTC  CROP  P06 P06_c02.jpg scan_box=1022,769,1290,862 size=700x243
2026-12-01 15:28:27 UTC  CROP  P06 P06_c03.jpg scan_box=1260,752,1423,852 size=700x429
2026-12-01 15:28:27 UTC  CROP  P06 P06_c04.jpg scan_box=1397,742,1654,843 size=700x275
2026-12-01 15:28:37 UTC  CROP  P07 P07_c01.jpg scan_box=436,915,685,1028 size=700x318
2026-12-01 15:28:38 UTC  CROP  P07 P07_c02.jpg scan_box=685,899,997,1016 size=700x262
2026-12-01 15:28:38 UTC  CROP  P08 P08_c01.jpg scan_box=1281,865,1479,960 size=700x336
2026-12-01 15:28:38 UTC  CROP  P09 P09_c01.jpg scan_box=436,1045,680,1258 size=700x611
2026-12-01 15:28:38 UTC  CROP  P09 P09_c02.jpg scan_box=689,996,1101,1130 size=700x228
2026-12-01 15:28:38 UTC  CROP  P09 P09_c03.jpg scan_box=1144,994,1423,1109 size=700x289
2026-12-01 15:28:38 UTC  CROP  P09 P09_c04.jpg scan_box=1431,966,1670,1097 size=700x384
2026-12-01 15:28:38 UTC  CROP  P09 P09_c05.jpg scan_box=1168,1106,1637,1209 size=700x154
2026-12-01 15:28:54 UTC  CROP  P10 P10_c01.jpg scan_box=468,1404,822,1556 size=700x301
2026-12-01 15:28:55 UTC  CROP  P10 P10_c02.jpg scan_box=824,1376,1078,1596 size=700x606
2026-12-01 15:28:55 UTC  CROP  P10 P10_c03.jpg scan_box=1078,1332,1201,1475 size=602x700
2026-12-01 15:28:55 UTC  CROP  P10 P10_c04.jpg scan_box=1189,1348,1463,1477 size=700x330
2026-12-01 15:28:55 UTC  CROP  P10 P10_c05.jpg scan_box=1484,1389,1567,1492 size=564x700
2026-12-01 15:28:55 UTC  CROP  P11 P11_c01.jpg scan_box=308,1846,765,1962 size=700x178
2026-12-01 15:28:55 UTC  CROP  P11 P11_c02.jpg scan_box=446,1911,711,2081 size=700x449
2026-12-01 15:28:55 UTC  CROP  P11 P11_c03.jpg scan_box=435,2032,915,2128 size=700x140
2026-12-01 15:29:06 UTC  CROP  P12 P12_c01.jpg scan_box=732,2061,913,2176 size=700x445
2026-12-01 15:29:06 UTC  CROP  P13 P13_c01.jpg scan_box=978,2028,1271,2138 size=700x263
2026-12-01 15:29:06 UTC  CROP  P13 P13_c02.jpg scan_box=1325,1983,1495,2098 size=700x474
2026-12-01 15:29:06 UTC  CROP  P13 P13_c03.jpg scan_box=1482,1983,1658,2094 size=700x441
2026-12-01 15:29:06 UTC  CROP  P14 P14_c01.jpg scan_box=814,2165,1026,2268 size=700x340
2026-12-01 15:29:06 UTC  CROP  P06 P06_c05.jpg scan_box=953,769,1041,852 size=700x660
2026-12-01 15:29:06 UTC  CROP  P10 P10_c06.jpg scan_box=876,1495,1068,1586 size=700x332
2026-12-01 15:29:06 UTC  CROP  P11 P11_c04.jpg scan_box=527,1992,665,2065 size=700x370
2026-12-01 15:29:36 UTC  READINGS  places=12 letters=22 seen_sha256=798821d298ef940ce146ef34587b4cc412956ea45ab3d9a1260b9ee1848f7755
2026-12-01 15:30:19 UTC  CROP  P13 P13_c04.jpg scan_box=1560,1980,1659,2102 size=568x700
2026-12-01 15:30:19 UTC  CROP  P06 P06_c06.jpg scan_box=968,801,1420,867 size=700x102
2026-12-01 15:30:19 UTC  CROP  P09 P09_c06.jpg scan_box=830,997,1092,1123 size=700x337
2026-12-01 15:30:19 UTC  CROP  P10 P10_c07.jpg scan_box=880,1499,966,1575 size=700x619
2026-12-01 15:31:18 UTC  APPLY  places=12 changed=3 page_sha256=6e077715e5d94558146ef01b696de3a7581c7b26c9e1a840bb6cc49bdc4e1dd1 answers_sha256=d2ff5e773993f3820fbe0666185be755e65be913802df6af1d0a0b425ebc185b unknown_commands=0
2026-12-01 15:31:18 UTC  DONE  all conditions hold
2026-12-01 15:37:02 UTC  DONE  all conditions hold
```
