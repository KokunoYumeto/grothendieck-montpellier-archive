# How the run worked: FIXA36_79_068

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA36_79_068

Page: cote 79, scan 68. Written by tools/done.py from out/progress.log, 2026-12-01 15:40:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 8 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 14 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:19:08 UTC  PLACES  places=20 pictures=5 his=0 placed_by_map=20
2026-12-01 15:19:32 UTC  CROP  P01 P01_c01.jpg scan_box=334,54,679,133 size=700x160
2026-12-01 15:19:32 UTC  CROP  P02 P02_c01.jpg scan_box=1317,68,1655,133 size=700x135
2026-12-01 15:19:32 UTC  CROP  P03 P03_c01.jpg scan_box=311,314,520,429 size=700x385
2026-12-01 15:19:32 UTC  CROP  P03 P03_c02.jpg scan_box=662,291,1000,399 size=700x224
2026-12-01 15:19:32 UTC  CROP  P03 P03_c03.jpg scan_box=1137,291,1507,382 size=700x172
2026-12-01 15:19:32 UTC  CROP  P04 P04_c01.jpg scan_box=326,514,908,655 size=700x170
2026-12-01 15:19:32 UTC  CROP  P05 P05_c01.jpg scan_box=1401,492,1505,577 size=700x572
2026-12-01 15:19:32 UTC  CROP  P06 P06_c01.jpg scan_box=764,619,1234,708 size=700x133
2026-12-01 15:19:32 UTC  CROP  P07 P07_c01.jpg scan_box=867,727,963,810 size=700x605
2026-12-01 15:19:32 UTC  CROP  P09 P09_c01.jpg scan_box=820,840,927,934 size=700x615
2026-12-01 15:19:33 UTC  CROP  P10 P10_c01.jpg scan_box=285,1007,416,1101 size=700x502
2026-12-01 15:19:33 UTC  CROP  P10 P10_c02.jpg scan_box=589,968,996,1085 size=700x201
2026-12-01 15:19:33 UTC  CROP  P10 P10_c03.jpg scan_box=594,1093,1114,1220 size=700x171
2026-12-01 15:19:33 UTC  CROP  P10 P10_c04.jpg scan_box=1131,1066,1661,1198 size=700x174
2026-12-01 15:19:33 UTC  CROP  P11 P11_c01.jpg scan_box=556,1524,981,1624 size=700x165
2026-12-01 15:19:33 UTC  CROP  P11 P11_c02.jpg scan_box=1017,1473,1331,1563 size=700x201
2026-12-01 15:19:33 UTC  CROP  P11 P11_c03.jpg scan_box=1337,1438,1606,1539 size=700x263
2026-12-01 15:19:33 UTC  CROP  P12 P12_c01.jpg scan_box=565,1749,798,1810 size=700x183
2026-12-01 15:19:33 UTC  CROP  P13 P13_c01.jpg scan_box=285,1859,544,1961 size=700x276
2026-12-01 15:19:33 UTC  CROP  P14 P14_c01.jpg scan_box=561,1804,747,1890 size=700x324
2026-12-01 15:19:33 UTC  CROP  P15 P15_c01.jpg scan_box=605,1840,802,1916 size=700x270
2026-12-01 15:19:33 UTC  CROP  P16 P16_c01.jpg scan_box=870,1922,974,1987 size=700x438
2026-12-01 15:19:33 UTC  CROP  P17 P17_c01.jpg scan_box=534,2031,909,2133 size=700x190
2026-12-01 15:19:33 UTC  CROP  P17 P17_c02.jpg scan_box=1174,1973,1394,2074 size=700x321
2026-12-01 15:19:33 UTC  CROP  P18 P18_c01.jpg scan_box=504,2139,594,2199 size=700x467
2026-12-01 15:19:33 UTC  CROP  P19 P19_c01.jpg scan_box=691,2095,945,2174 size=700x218
2026-12-01 15:19:33 UTC  CROP  P20 P20_c01.jpg scan_box=889,2197,982,2276 size=700x595
2026-12-01 15:19:33 UTC  CROP  P21 P21_c01.jpg scan_box=1312,2182,1587,2276 size=700x239
2026-12-01 15:20:06 UTC  READINGS  places=20 letters=29 seen_sha256=2ba4207813b0fb5853b97754bb70eaca3d4e4a9be08c14b25a71464aee91dc65
2026-12-01 15:20:39 UTC  CROP  P03 P03_c04.jpg scan_box=779,312,868,374 size=700x488 on=G02
2026-12-01 15:20:39 UTC  CROP  P04 P04_c02.jpg scan_box=436,538,804,629 size=700x173 on=G02
2026-12-01 15:20:39 UTC  CROP  P10 P10_c05.jpg scan_box=277,1014,407,1100 size=700x463 on=G03
2026-12-01 15:20:39 UTC  CROP  P12 P12_c02.jpg scan_box=549,1735,799,1817 size=700x230 on=G04
2026-12-01 15:20:39 UTC  CROP  P20 P20_c02.jpg scan_box=895,2198,974,2256 size=700x514 on=G05
2026-12-01 15:21:50 UTC  APPLY  places=20 changed=8 page_sha256=c8b3173b6bd73816928dc26591a68a304427aacab90b1cc516f304120330f91c answers_sha256=86411377d02ff5a9f054f9bef84371d1634b850b2b8270dfe5d6f61100d6c36a unknown_commands=0
2026-12-01 15:21:50 UTC  DONE  all conditions hold
2026-12-01 15:40:22 UTC  DONE  all conditions hold
```
