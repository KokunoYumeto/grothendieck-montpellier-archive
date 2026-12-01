# How the run worked: FIXA14_43_176

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA14_43_176

Page: cote 43, scan 176. Written by tools/done.py from out/progress.log, 2026-12-01 11:19:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 13 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 2 |
| SKELETON | 4 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 11:09:35 UTC  PLACES  places=15 pictures=6 his=0 placed_by_map=11
2026-12-01 11:10:01 UTC  CROP  P01 P01_c01.jpg scan_box=254,177,524,361 size=700x477 on=M02
2026-12-01 11:10:02 UTC  CROP  P01 P01_c02.jpg scan_box=266,493,552,675 size=700x445 on=M02
2026-12-01 11:10:02 UTC  CROP  P01 P01_c03.jpg scan_box=1110,141,1345,406 size=621x700 on=M01
2026-12-01 11:10:03 UTC  CROP  P01 P01_c04.jpg scan_box=1121,500,1342,749 size=621x700 on=M01
2026-12-01 11:10:03 UTC  CROP  P02 P02_c01.jpg scan_box=193,864,283,910 size=700x358
2026-12-01 11:10:03 UTC  CROP  P03 P03_c01.jpg scan_box=269,861,489,923 size=700x197
2026-12-01 11:10:04 UTC  CROP  P03 P03_c02.jpg scan_box=542,874,856,935 size=700x136
2026-12-01 11:10:04 UTC  CROP  P04 P04_c01.jpg scan_box=191,913,258,967 size=700x564
2026-12-01 11:12:32 UTC  CROP  P05 P05_c01.jpg scan_box=269,914,352,962 size=700x405
2026-12-01 11:12:32 UTC  CROP  P06 P06_c01.jpg scan_box=711,912,835,965 size=700x299
2026-12-01 11:12:33 UTC  CROP  P06 P06_c02.jpg scan_box=201,954,481,1001 size=700x118
2026-12-01 11:12:33 UTC  CROP  P07 P07_c01.jpg scan_box=213,988,448,1049 size=700x182
2026-12-01 11:12:33 UTC  CROP  P08 P08_c01.jpg scan_box=559,1188,735,1245 size=700x227
2026-12-01 11:12:34 UTC  CROP  P09 P09_c01.jpg scan_box=132,1398,362,1464 size=700x201
2026-12-01 11:12:43 UTC  CROP  P10 P10_c01.jpg scan_box=1279,1754,1470,1823 size=700x253
2026-12-01 11:12:43 UTC  CROP  P10 P10_c02.jpg scan_box=1479,1798,1663,1874 size=700x289
2026-12-01 11:12:44 UTC  CROP  P11 P11_c01.jpg scan_box=222,1852,615,1909 size=700x102
2026-12-01 11:12:44 UTC  CROP  P12 P12_c01.jpg scan_box=721,1900,773,1951 size=700x687
2026-12-01 11:12:44 UTC  CROP  P13 P13_c01.jpg scan_box=970,859,1349,1131 size=700x502 on=page.jpg
2026-12-01 11:12:45 UTC  CROP  P13 P13_c02.jpg scan_box=1280,890,1620,1185 size=700x607 on=page.jpg
2026-12-01 11:13:00 UTC  CROP  P13 P13_c03.jpg scan_box=1436,1566,1666,1762 size=700x597 on=page.jpg
2026-12-01 11:13:01 UTC  CROP  P14 P14_c01.jpg scan_box=1473,547,1655,711 size=700x631
2026-12-01 11:13:01 UTC  CROP  P15 P15_c01.jpg scan_box=282,98,464,181 size=700x319
2026-12-01 11:13:02 UTC  CROP  P15 P15_c02.jpg scan_box=183,277,304,343 size=700x382
2026-12-01 11:13:02 UTC  CROP  P02 P02_c02.jpg scan_box=199,869,281,898 size=700x248
2026-12-01 11:13:02 UTC  CROP  P03 P03_c03.jpg scan_box=371,870,543,916 size=700x187
2026-12-01 11:13:46 UTC  CROP  P01 P01_c05.jpg scan_box=813,103,1047,313 size=700x628 on=page.jpg
2026-12-01 11:13:46 UTC  CROP  P01 P01_c06.jpg scan_box=840,554,1058,715 size=700x517 on=page.jpg
2026-12-01 11:13:47 UTC  CROP  P12 P12_c02.jpg scan_box=966,1819,1297,1888 size=700x146
2026-12-01 11:13:47 UTC  CROP  P12 P12_c03.jpg scan_box=210,1893,681,1963 size=700x104
2026-12-01 11:13:47 UTC  CROP  P14 P14_c02.jpg scan_box=1337,49,1605,241 size=700x501 on=page.jpg
2026-12-01 11:13:48 UTC  CROP  P15 P15_c03.jpg scan_box=53,435,363,684 size=700x562 on=page.jpg
2026-12-01 11:14:32 UTC  READINGS  places=15 letters=24 seen_sha256=1b7cf5bec552e20e19b17fc6513b08a4aa9e29e9c9a95b2b14a2a09b992ea56b
2026-12-01 11:15:10 UTC  CROP  P02 P02_c03.jpg scan_box=634,824,733,872 size=700x339
2026-12-01 11:15:10 UTC  CROP  P03 P03_c04.jpg scan_box=371,864,571,922 size=700x203
2026-12-01 11:15:10 UTC  CROP  P06 P06_c03.jpg scan_box=579,984,636,1032 size=700x589
2026-12-01 11:15:11 UTC  CROP  P14 P14_c03.jpg scan_box=1325,951,1548,1055 size=700x326 on=page.jpg
2026-12-01 11:15:11 UTC  CROP  P15 P15_c04.jpg scan_box=1421,1562,1662,1765 size=700x590 on=page.jpg
2026-12-01 11:15:12 UTC  CROP  P15 P15_c05.jpg scan_box=1478,1784,1666,1880 size=700x357 on=page.jpg
2026-12-01 11:15:44 UTC  CROP  P01 P01_c07.jpg scan_box=296,441,454,496 size=700x244 on=M02
2026-12-01 11:15:45 UTC  CROP  P01 P01_c08.jpg scan_box=990,341,1071,404 size=700x544 on=M01
2026-12-01 11:15:45 UTC  CROP  P06 P06_c04.jpg scan_box=421,950,474,1005 size=675x700
2026-12-01 11:15:45 UTC  CROP  P14 P14_c04.jpg scan_box=1169,1016,1532,1104 size=700x170 on=page.jpg
2026-12-01 11:15:46 UTC  CROP  P03 P03_c05.jpg scan_box=465,876,544,916 size=700x354
2026-12-01 11:16:15 UTC  CROP  P01 P01_c09.jpg scan_box=186,515,326,617 size=700x510 on=M02
2026-12-01 11:16:15 UTC  CROP  P15 P15_c06.jpg scan_box=1486,1654,1643,1723 size=700x308 on=page.jpg
2026-12-01 11:17:28 UTC  APPLY  places=15 changed=9 page_sha256=ec972641e1077d89711afcc5caae9eb919eeeafb72cb01ba2b831ea02bbcd309 answers_sha256=d38210aeb980e29aed3256f72d2d76778b92bddd73062d98849653d1b04f7057 unknown_commands=0
2026-12-01 11:17:49 UTC  DONE  all conditions hold
2026-12-01 11:19:21 UTC  DONE  all conditions hold
```
