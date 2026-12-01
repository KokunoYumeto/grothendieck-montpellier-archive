# How the run worked: FIXA14_43_164

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA14_43_164

Page: cote 43, scan 164. Written by tools/done.py from out/progress.log, 2026-12-01 11:19:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 36 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SKELETON | 5 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:40:30 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=10
2026-12-01 10:41:33 UTC  CROP  P01 P01_c01.jpg scan_box=139,101,317,177 size=700x299 on=G01
2026-12-01 10:41:33 UTC  CROP  P01 P01_c02.jpg scan_box=560,19,643,89 size=700x590 on=G01
2026-12-01 10:41:34 UTC  CROP  P01 P01_c03.jpg scan_box=121,188,317,254 size=700x236 on=G01
2026-12-01 10:41:34 UTC  CROP  P01 P01_c04.jpg scan_box=596,183,683,256 size=700x587 on=G01
2026-12-01 10:41:34 UTC  CROP  P01 P01_c05.jpg scan_box=1612,109,1792,180 size=700x276 on=G01
2026-12-01 10:41:35 UTC  CROP  P01 P01_c06.jpg scan_box=1596,208,1803,274 size=700x223 on=G01
2026-12-01 10:41:35 UTC  CROP  P01 P01_c07.jpg scan_box=755,466,999,558 size=700x264
2026-12-01 10:41:36 UTC  CROP  P01 P01_c08.jpg scan_box=1602,477,1854,553 size=700x211
2026-12-01 10:41:36 UTC  CROP  P01 P01_c09.jpg scan_box=1598,581,1860,657 size=700x203
2026-12-01 10:41:36 UTC  CROP  P01 P01_c10.jpg scan_box=1176,654,1355,742 size=700x344
2026-12-01 10:41:49 UTC  CROP  P02 P02_c01.jpg scan_box=245,917,591,976 size=700x119 on=G03
2026-12-01 10:41:49 UTC  CROP  P02 P02_c02.jpg scan_box=471,904,602,980 size=700x406 on=G03
2026-12-01 10:41:49 UTC  CROP  P03 P03_c01.jpg scan_box=254,959,354,1002 size=700x301 on=G03
2026-12-01 10:41:50 UTC  CROP  P04 P04_c01.jpg scan_box=344,959,541,1005 size=700x163 on=G03
2026-12-01 10:41:50 UTC  CROP  P05 P05_c01.jpg scan_box=365,981,585,1023 size=700x134 on=G03
2026-12-01 10:41:50 UTC  CROP  P06 P06_c01.jpg scan_box=332,994,504,1040 size=700x187 on=G03
2026-12-01 10:41:51 UTC  CROP  P07 P07_c01.jpg scan_box=339,1025,477,1080 size=700x279 on=G03
2026-12-01 10:41:51 UTC  CROP  P08 P08_c01.jpg scan_box=282,1066,386,1124 size=700x390 on=G03
2026-12-01 10:41:52 UTC  CROP  P09 P09_c01.jpg scan_box=436,1067,590,1125 size=700x264
2026-12-01 10:41:52 UTC  CROP  P10 P10_c01.jpg scan_box=673,989,779,1053 size=700x423
2026-12-01 10:41:52 UTC  CROP  P11 P11_c01.jpg scan_box=171,1208,667,1353 size=700x205 on=page.jpg
2026-12-01 10:41:53 UTC  CROP  P12 P12_c01.jpg scan_box=546,1517,899,1583 size=700x131
2026-12-01 10:41:53 UTC  CROP  P13 P13_c01.jpg scan_box=1699,918,2153,1330 size=700x635 on=page.jpg
2026-12-01 10:41:54 UTC  CROP  P14 P14_c01.jpg scan_box=1695,1311,2153,1643 size=700x507 on=page.jpg
2026-12-01 10:42:10 UTC  CROP  P05 P05_c02.jpg scan_box=207,944,900,1036 size=700x93 on=G03
2026-12-01 10:42:11 UTC  CROP  P06 P06_c02.jpg scan_box=224,981,585,1103 size=700x237 on=G03
2026-12-01 10:42:11 UTC  CROP  P08 P08_c02.jpg scan_box=211,1045,593,1197 size=700x279 on=G03
2026-12-01 10:42:11 UTC  CROP  P11 P11_c02.jpg scan_box=529,1193,1040,1395 size=700x277 on=page.jpg
2026-12-01 10:42:12 UTC  CROP  P01 P01_c11.jpg scan_box=1292,655,1594,747 size=700x213
2026-12-01 10:42:12 UTC  CROP  P01 P01_c12.jpg scan_box=1593,667,1793,750 size=700x290
2026-12-01 10:42:13 UTC  CROP  P01 P01_c13.jpg scan_box=1232,100,1354,176 size=700x436 on=G01
2026-12-01 10:42:13 UTC  CROP  P13 P13_c02.jpg scan_box=1699,1284,2119,1368 size=700x140 on=page.jpg
2026-12-01 10:43:08 UTC  CROP  P11 P11_c03.jpg scan_box=232,1315,979,1399 size=700x79 on=page.jpg
2026-12-01 10:43:08 UTC  CROP  P14 P14_c02.jpg scan_box=15,1604,122,1677 size=700x478 on=page.jpg
2026-12-01 10:43:08 UTC  CROP  P01 P01_c14.jpg scan_box=518,650,1078,745 size=700x119
2026-12-01 10:43:09 UTC  CROP  P01 P01_c15.jpg scan_box=101,388,308,450 size=700x210 on=G01
2026-12-01 10:43:38 UTC  READINGS  places=14 letters=26 seen_sha256=5cd6968c5aa7e28aa80e8d767e9e7918a77a7ba70b87c32cec69530116360476
2026-12-01 10:44:08 UTC  CROP  P01 P01_c16.jpg scan_box=373,30,486,100 size=700x434 on=G01
2026-12-01 10:44:08 UTC  CROP  P05 P05_c03.jpg scan_box=584,933,755,1002 size=700x282 on=G03
2026-12-01 10:44:09 UTC  CROP  P06 P06_c03.jpg scan_box=212,978,582,1046 size=700x129 on=G03
2026-12-01 10:44:09 UTC  CROP  P11 P11_c04.jpg scan_box=472,1257,678,1323 size=700x224 on=page.jpg
2026-12-01 10:44:09 UTC  CROP  P13 P13_c03.jpg scan_box=1752,1482,2145,1616 size=700x239 on=page.jpg
2026-12-01 10:44:10 UTC  CROP  P07 P07_c02.jpg scan_box=356,1035,453,1080 size=700x325 on=G03
2026-12-01 10:45:16 UTC  APPLY  places=14 changed=7 page_sha256=2bd5207124da080bef1239a064f49da025e1775726320ccbbdaf17afb1612b04 answers_sha256=2203a5989b48dbc64c14a915e0b0ccacf4c19c5a6d7170fb7bdce8259de23090 unknown_commands=0
2026-12-01 10:45:36 UTC  DONE  all conditions hold
2026-12-01 11:19:20 UTC  DONE  all conditions hold
```
