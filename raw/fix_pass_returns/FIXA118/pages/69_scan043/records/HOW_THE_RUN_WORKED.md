# How the run worked: FIXA118_69_043

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA118_69_043

Page: cote 69, scan 43. Written by tools/done.py from out/progress.log, 2026-12-01 11:50:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 40 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 16 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 11:38:30 UTC  PLACES  places=21 pictures=8 his=0 placed_by_map=0
2026-12-01 11:39:16 UTC  CROP  P01 P01_c01.jpg scan_box=459,107,623,183 size=700x324 on=G01
2026-12-01 11:39:17 UTC  CROP  P01 P01_c02.jpg scan_box=620,106,863,183 size=700x222 on=G01
2026-12-01 11:39:17 UTC  CROP  P02 P02_c01.jpg scan_box=739,169,988,259 size=700x253 on=G02
2026-12-01 11:39:17 UTC  CROP  P02 P02_c02.jpg scan_box=822,162,1206,281 size=700x217 on=page.jpg
2026-12-01 11:39:29 UTC  CROP  P03 P03_c01.jpg scan_box=512,268,738,339 size=700x220 on=G02
2026-12-01 11:39:30 UTC  CROP  P04 P04_c01.jpg scan_box=581,388,825,479 size=700x261 on=G03
2026-12-01 11:39:30 UTC  CROP  P04 P04_c02.jpg scan_box=284,405,404,473 size=700x397 on=G03
2026-12-01 11:39:30 UTC  CROP  P05 P05_c01.jpg scan_box=298,610,453,677 size=700x303 on=G04
2026-12-01 11:39:43 UTC  CROP  P06 P06_c01.jpg scan_box=297,774,366,849 size=644x700 on=G05
2026-12-01 11:39:43 UTC  CROP  P07 P07_c01.jpg scan_box=1179,728,1367,812 size=700x313 on=G05
2026-12-01 11:39:43 UTC  CROP  P08 P08_c01.jpg scan_box=1033,946,1141,1007 size=700x395 on=G06
2026-12-01 11:39:44 UTC  CROP  P09 P09_c01.jpg scan_box=1358,1019,1434,1093 size=700x682 on=G06
2026-12-01 11:39:54 UTC  CROP  P10 P10_c01.jpg scan_box=487,1189,860,1271 size=700x154 on=G06
2026-12-01 11:39:54 UTC  CROP  P10 P10_c02.jpg scan_box=946,1184,1290,1281 size=700x197 on=G06
2026-12-01 11:39:54 UTC  CROP  P11 P11_c01.jpg scan_box=482,1349,876,1443 size=700x167 on=G06
2026-12-01 11:39:55 UTC  CROP  P11 P11_c02.jpg scan_box=955,1323,1349,1420 size=700x172 on=G06
2026-12-01 11:40:09 UTC  CROP  P12 P12_c01.jpg scan_box=314,1455,404,1517 size=700x482 on=G06
2026-12-01 11:40:09 UTC  CROP  P13 P13_c01.jpg scan_box=479,1483,701,1602 size=700x375 on=page.jpg
2026-12-01 11:40:09 UTC  CROP  P13 P13_c02.jpg scan_box=870,1476,1181,1602 size=700x284 on=page.jpg
2026-12-01 11:40:09 UTC  CROP  P14 P14_c01.jpg scan_box=518,1596,1000,1680 size=700x122 on=G07
2026-12-01 11:40:23 UTC  CROP  P15 P15_c01.jpg scan_box=1243,1669,1453,1759 size=700x300 on=G07
2026-12-01 11:40:23 UTC  CROP  P16 P16_c01.jpg scan_box=1260,1842,1342,1907 size=700x555 on=G07
2026-12-01 11:40:23 UTC  CROP  P17 P17_c01.jpg scan_box=316,1902,530,2013 size=700x363 on=G07
2026-12-01 11:40:23 UTC  CROP  P18 P18_c01.jpg scan_box=598,1925,845,1998 size=700x207 on=G07
2026-12-01 11:40:33 UTC  CROP  P19 P19_c01.jpg scan_box=446,2033,690,2189 size=700x448 on=page.jpg
2026-12-01 11:40:33 UTC  CROP  P19 P19_c02.jpg scan_box=660,2033,911,2189 size=700x435 on=page.jpg
2026-12-01 11:40:33 UTC  CROP  P20 P20_c01.jpg scan_box=324,2159,708,2222 size=700x115 on=page.jpg
2026-12-01 11:40:41 UTC  CROP  P21 P21_c01.jpg scan_box=43,875,334,1130 size=700x613 on=M01
2026-12-01 11:40:42 UTC  CROP  P21 P21_c02.jpg scan_box=43,1062,412,1302 size=700x455 on=M01
2026-12-01 11:40:42 UTC  CROP  P21 P21_c03.jpg scan_box=43,1270,397,1533 size=700x520 on=M01
2026-12-01 11:41:09 UTC  CROP  P21 P21_c04.jpg scan_box=43,1437,377,1701 size=700x553 on=M01
2026-12-01 11:41:09 UTC  CROP  P21 P21_c05.jpg scan_box=43,1643,366,1925 size=700x611 on=M01
2026-12-01 11:41:09 UTC  CROP  P21 P21_c06.jpg scan_box=43,1859,321,2113 size=700x640 on=M01
2026-12-01 11:41:53 UTC  CROP  P21 P21_c07.jpg scan_box=72,916,451,1130 size=700x395 on=M01
2026-12-01 11:41:53 UTC  CROP  P21 P21_c08.jpg scan_box=43,1065,362,1289 size=700x492 on=M01
2026-12-01 11:41:53 UTC  CROP  P21 P21_c09.jpg scan_box=43,1238,316,1397 size=700x408 on=M01
2026-12-01 11:41:53 UTC  CROP  P01 P01_c03.jpg scan_box=776,105,860,167 size=700x517 on=G01
2026-12-01 11:42:42 UTC  CROP  P21 P21_c10.jpg scan_box=44,903,197,1031 size=700x586 on=M01
2026-12-01 11:42:43 UTC  CROP  P21 P21_c11.jpg scan_box=98,1709,333,1933 size=700x667 on=M01
2026-12-01 11:42:43 UTC  CROP  P20 P20_c02.jpg scan_box=328,2140,387,2218 size=529x700 on=page.jpg
2026-12-01 11:43:42 UTC  READINGS  places=21 letters=33 seen_sha256=ff988ace3fb9b46c99c040fb88d4702d3a64fcef76e2564c7a2c6979d4fcc0ac
2026-12-01 11:44:38 UTC  CROP  P21 P21_c12.jpg scan_box=172,860,279,940 size=700x523 on=M01
2026-12-01 11:44:38 UTC  CROP  P12 P12_c02.jpg scan_box=314,1459,576,1517 size=700x155 on=G06
2026-12-01 11:44:38 UTC  CROP  P05 P05_c02.jpg scan_box=389,606,453,665 size=700x645 on=G04
2026-12-01 11:44:38 UTC  CROP  P01 P01_c04.jpg scan_box=432,114,502,189 size=653x700 on=G01
2026-12-01 11:45:51 UTC  APPLY  places=21 changed=6 page_sha256=a73b49876dc78734dbbc7f3f7c00c8d83f7ced3b5017c380d5ace8013e79d237 answers_sha256=57df2bacb2448e5ca8fc7386056132a33ac6e0596cd609443c007e5ef59199db unknown_commands=0
2026-12-01 11:46:13 UTC  DONE  all conditions hold
2026-12-01 11:50:23 UTC  DONE  all conditions hold
```
