# How the run worked: FIXA37_79_073

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA37_79_073

Page: cote 79, scan 73. Written by tools/done.py from out/progress.log, 2026-12-01 15:46:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 11:04:47 UTC  PLACES  places=14 pictures=6 his=0 placed_by_map=0
2026-12-01 11:06:16 UTC  CROP  P01 P01_c01.jpg scan_box=542,167,814,299 size=700x340 on=page.jpg
2026-12-01 11:06:17 UTC  CROP  P01 P01_c02.jpg scan_box=797,175,1240,323 size=700x234 on=page.jpg
2026-12-01 11:06:18 UTC  CROP  P01 P01_c03.jpg scan_box=482,287,993,415 size=700x175 on=page.jpg
2026-12-01 11:06:18 UTC  CROP  P01 P01_c04.jpg scan_box=1144,315,1476,451 size=700x287 on=page.jpg
2026-12-01 11:06:19 UTC  CROP  P02 P02_c01.jpg scan_box=474,402,669,558 size=700x560
2026-12-01 11:06:20 UTC  CROP  P02 P02_c02.jpg scan_box=1064,462,1489,568 size=700x175
2026-12-01 11:06:23 UTC  CROP  P03 P03_c01.jpg scan_box=472,576,533,683 size=399x700
2026-12-01 11:06:27 UTC  CROP  P04 P04_c01.jpg scan_box=1049,578,1130,679 size=561x700
2026-12-01 11:06:28 UTC  CROP  P05 P05_c01.jpg scan_box=617,671,688,772 size=492x700
2026-12-01 11:06:30 UTC  CROP  P06 P06_c01.jpg scan_box=276,790,452,873 size=700x330
2026-12-01 11:06:33 UTC  CROP  P07 P07_c01.jpg scan_box=502,849,1013,1001 size=700x208 on=page.jpg
2026-12-01 11:06:36 UTC  CROP  P07 P07_c02.jpg scan_box=486,989,1360,1117 size=700x103 on=page.jpg
2026-12-01 11:06:37 UTC  CROP  P08 P08_c01.jpg scan_box=541,1170,731,1308 size=700x508
2026-12-01 11:06:39 UTC  CROP  P08 P08_c02.jpg scan_box=848,1166,1066,1310 size=700x462
2026-12-01 11:06:40 UTC  CROP  P10 P10_c01.jpg scan_box=564,1429,666,1521 size=700x631
2026-12-01 11:06:41 UTC  CROP  P10 P10_c02.jpg scan_box=748,1404,971,1515 size=700x348
2026-12-01 11:06:42 UTC  CROP  P11 P11_c01.jpg scan_box=538,1623,981,1763 size=700x221 on=page.jpg
2026-12-01 11:06:43 UTC  CROP  P11 P11_c02.jpg scan_box=1244,1611,1659,1751 size=700x236 on=page.jpg
2026-12-01 11:06:46 UTC  CROP  P11 P11_c03.jpg scan_box=546,1750,993,1874 size=700x194 on=page.jpg
2026-12-01 11:06:47 UTC  CROP  P11 P11_c04.jpg scan_box=1116,1730,1675,1858 size=700x160 on=page.jpg
2026-12-01 11:06:49 UTC  CROP  P12 P12_c01.jpg scan_box=251,1911,472,2016 size=700x333
2026-12-01 11:06:50 UTC  CROP  P13 P13_c01.jpg scan_box=470,1986,617,2098 size=700x533
2026-12-01 11:06:51 UTC  CROP  P13 P13_c02.jpg scan_box=872,1963,1006,2080 size=700x611
2026-12-01 11:06:53 UTC  CROP  P13 P13_c03.jpg scan_box=1181,1950,1313,2066 size=700x615
2026-12-01 11:06:54 UTC  CROP  P13 P13_c04.jpg scan_box=737,2085,1244,2193 size=700x149 on=page.jpg
2026-12-01 11:06:55 UTC  CROP  P13 P13_c05.jpg scan_box=1180,2041,1659,2186 size=700x212 on=page.jpg
2026-12-01 11:06:56 UTC  CROP  P14 P14_c01.jpg scan_box=45,913,230,1042 size=700x488
2026-12-01 11:07:37 UTC  CROP  P07 P07_c03.jpg scan_box=522,973,945,1117 size=700x238 on=page.jpg
2026-12-01 11:07:38 UTC  CROP  P07 P07_c04.jpg scan_box=937,857,1017,985 size=438x700 on=page.jpg
2026-12-01 11:07:39 UTC  CROP  P01 P01_c05.jpg scan_box=1192,187,1432,307 size=700x350 on=page.jpg
2026-12-01 11:07:40 UTC  CROP  P09 P09_c01.jpg scan_box=768,1307,1212,1395 size=700x139
2026-12-01 11:07:40 UTC  CROP  P13 P13_c06.jpg scan_box=247,2069,746,2197 size=700x180 on=page.jpg
2026-12-01 11:08:56 UTC  READINGS  places=14 letters=26 seen_sha256=3c52fd17b4964ff8c298766487d4b29c426d2cae805cd4be6128a7cd27d67fe4
2026-12-01 11:09:47 UTC  CROP  P14 P14_c02.jpg scan_box=15,1065,260,1295 size=700x657
2026-12-01 11:09:48 UTC  CROP  P11 P11_c05.jpg scan_box=737,1647,937,1731 size=700x294 on=page.jpg
2026-12-01 11:09:50 UTC  CROP  P11 P11_c06.jpg scan_box=558,1734,734,1847 size=700x449 on=page.jpg
2026-12-01 11:09:51 UTC  CROP  P07 P07_c05.jpg scan_box=506,861,722,981 size=700x389 on=page.jpg
2026-12-01 15:06:36 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=12
2026-12-01 15:06:36 UTC  READINGS  places=13 letters=24 seen_sha256=4a902ecc0576c74a3ad6cbc6364067978fb6465fcce173f0e6aa8a31bbec3155
2026-12-01 15:07:13 UTC  CROP  P14 P14_c03.jpg scan_box=187,957,359,1133 size=684x700 on=page.jpg
2026-12-01 15:07:17 UTC  CROP  P11 P11_c07.jpg scan_box=744,1644,913,1731 size=700x360 on=G03
2026-12-01 15:08:20 UTC  APPLY  places=13 changed=8 page_sha256=465c5d6c8eed39cb375a40f435dc1a4693400fa000df3f7be7a465c0cf86f4cf answers_sha256=1470d9961d848f383c1ab4617f3c39334a46b69cef5f81e2fd4725862b6c594d unknown_commands=0
2026-12-01 15:08:40 UTC  DONE  all conditions hold
2026-12-01 15:46:28 UTC  DONE  all conditions hold
```
