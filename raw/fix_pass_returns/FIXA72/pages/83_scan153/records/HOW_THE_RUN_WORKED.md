# How the run worked: FIXA72_83_153

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA72_83_153

Page: cote 83, scan 153. Written by tools/done.py from out/progress.log, 2026-12-01 10:53:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 4 |
| SKELETON | 1 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 10 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 10:50:34 UTC  PLACES  places=17 pictures=6 his=0 placed_by_map=0
2026-12-01 10:50:56 UTC  CROP  P01 P01_c01.jpg scan_box=830,76,942,184 size=700x675
2026-12-01 10:50:56 UTC  CROP  P02 P02_c01.jpg scan_box=1178,196,1411,279 size=700x249
2026-12-01 10:50:56 UTC  CROP  P03 P03_c01.jpg scan_box=1407,198,1637,283 size=700x259
2026-12-01 10:50:56 UTC  CROP  P05 P05_c01.jpg scan_box=949,629,1438,737 size=700x155
2026-12-01 10:50:56 UTC  CROP  P06 P06_c01.jpg scan_box=1000,714,1179,831 size=700x458
2026-12-01 10:50:56 UTC  CROP  P07 P07_c01.jpg scan_box=611,1000,793,1096 size=700x369
2026-12-01 10:50:56 UTC  CROP  P08 P08_c01.jpg scan_box=725,1319,971,1403 size=700x239
2026-12-01 10:50:57 UTC  CROP  P09 P09_c01.jpg scan_box=377,1434,562,1531 size=700x367
2026-12-01 10:50:57 UTC  CROP  P10 P10_c01.jpg scan_box=900,1395,1123,1471 size=700x239
2026-12-01 10:50:57 UTC  CROP  P11 P11_c01.jpg scan_box=569,1508,855,1607 size=700x242
2026-12-01 10:50:57 UTC  CROP  P12 P12_c01.jpg scan_box=1080,1492,1342,1601 size=700x291
2026-12-01 10:50:57 UTC  CROP  P14 P14_c01.jpg scan_box=633,1946,959,2073 size=700x273
2026-12-01 10:50:57 UTC  CROP  P14 P14_c02.jpg scan_box=1076,1949,1318,2052 size=700x298
2026-12-01 10:50:57 UTC  CROP  P15 P15_c01.jpg scan_box=334,2091,435,2206 size=615x700
2026-12-01 10:50:57 UTC  CROP  P16 P16_c01.jpg scan_box=612,2086,1005,2170 size=700x150
2026-12-01 10:50:57 UTC  CROP  P17 P17_c01.jpg scan_box=790,2148,908,2242 size=700x558
2026-12-01 10:51:15 UTC  CROP  P03 P03_c02.jpg scan_box=1375,179,1662,315 size=700x332 on=page.jpg
2026-12-01 10:51:15 UTC  CROP  P04 P04_c01.jpg scan_box=1454,390,1634,566 size=700x684 on=page.jpg
2026-12-01 10:51:15 UTC  CROP  P06 P06_c02.jpg scan_box=908,713,1399,829 size=700x165 on=page.jpg
2026-12-01 10:51:15 UTC  CROP  P06 P06_c03.jpg scan_box=904,816,1411,936 size=700x166 on=page.jpg
2026-12-01 10:51:15 UTC  CROP  P06 P06_c04.jpg scan_box=1004,737,1220,829 size=700x298 on=page.jpg
2026-12-01 10:51:15 UTC  CROP  P13 P13_c01.jpg scan_box=522,1677,1096,1837 size=700x195 on=page.jpg
2026-12-01 10:51:15 UTC  CROP  P13 P13_c02.jpg scan_box=1203,1621,1670,1797 size=700x264 on=page.jpg
2026-12-01 10:51:15 UTC  CROP  P16 P16_c02.jpg scan_box=740,2088,975,2177 size=700x265
2026-12-01 10:51:15 UTC  CROP  P07 P07_c02.jpg scan_box=581,988,829,1124 size=700x384 on=page.jpg
2026-12-01 10:51:15 UTC  CROP  P11 P11_c02.jpg scan_box=741,1512,858,1585 size=700x437
2026-12-01 10:51:52 UTC  READINGS  places=17 letters=24 seen_sha256=c442934738aa175e8266e77dc94920264686b1e5ff9f011247a3bdd587c6896a
2026-12-01 10:52:39 UTC  CROP  P06 P06_c05.jpg scan_box=1287,816,1411,905 size=700x502 on=page.jpg
2026-12-01 10:52:39 UTC  CROP  P09 P09_c02.jpg scan_box=389,1435,556,1517 size=700x344
2026-12-01 10:52:39 UTC  CROP  P16 P16_c03.jpg scan_box=624,2074,1002,2175 size=700x187
2026-12-01 10:52:39 UTC  CROP  P05 P05_c02.jpg scan_box=954,643,1139,720 size=700x291
2026-12-01 10:53:32 UTC  APPLY  places=17 changed=6 page_sha256=f7cb7b74ba584e86fb8b07b82cf651b3c7effe7af96dee75f269aa0ba8144426 answers_sha256=d87e2e05bc4cf9b739b78922b19f9255537f3a6395abdb9c338840552a403b7a unknown_commands=0
2026-12-01 10:53:34 UTC  DONE  all conditions hold
```
