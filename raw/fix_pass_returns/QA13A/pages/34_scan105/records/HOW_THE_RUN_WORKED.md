# How the run worked: QA13A_34_105

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run QA13A_34_105

Page: cote 34, scan 105. Written by tools/done.py from out/progress.log, 2026-12-01 12:50:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 10 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 6 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 13 |
| low | 1 |
| medium | 9 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 12:24:32 UTC  PLACES  places=23 pictures=7 his=0 placed_by_map=23
2026-12-01 12:24:49 UTC  CROP  P02 P02_c01.jpg scan_box=928,81,1060,140 size=700x313
2026-12-01 12:24:49 UTC  CROP  P04 P04_c01.jpg scan_box=229,137,761,216 size=700x104
2026-12-01 12:24:49 UTC  CROP  P06 P06_c01.jpg scan_box=1494,300,1630,366 size=700x340
2026-12-01 12:24:49 UTC  CROP  P07 P07_c01.jpg scan_box=1390,411,1659,488 size=700x200
2026-12-01 12:24:49 UTC  CROP  P08 P08_c01.jpg scan_box=602,544,955,635 size=700x180
2026-12-01 12:24:49 UTC  CROP  P08 P08_c02.jpg scan_box=1138,537,1445,625 size=700x201
2026-12-01 12:24:49 UTC  CROP  P08 P08_c03.jpg scan_box=1445,545,1661,658 size=700x366
2026-12-01 12:25:00 UTC  CROP  P09 P09_c01.jpg scan_box=533,818,938,923 size=700x181
2026-12-01 12:25:00 UTC  CROP  P09 P09_c02.jpg scan_box=932,785,1359,916 size=700x215
2026-12-01 12:25:01 UTC  CROP  P11 P11_c01.jpg scan_box=582,1002,970,1093 size=700x164
2026-12-01 12:25:01 UTC  CROP  P11 P11_c02.jpg scan_box=987,991,1226,1101 size=700x322
2026-12-01 12:25:01 UTC  CROP  P12 P12_c01.jpg scan_box=578,1100,1202,1153 size=700x59
2026-12-01 12:25:01 UTC  CROP  P15 P15_c01.jpg scan_box=513,1238,775,1306 size=700x182 on=G04
2026-12-01 12:25:01 UTC  CROP  P16 P16_c01.jpg scan_box=1441,1160,1661,1223 size=700x200
2026-12-01 12:25:01 UTC  CROP  P18 P18_c01.jpg scan_box=272,1399,764,1495 size=700x137
2026-12-01 12:25:01 UTC  CROP  P18 P18_c02.jpg scan_box=774,1365,1290,1482 size=700x159
2026-12-01 12:25:15 UTC  CROP  P21 P21_c01.jpg scan_box=491,1671,771,1766 size=700x238
2026-12-01 12:25:15 UTC  CROP  P21 P21_c02.jpg scan_box=775,1672,1138,1747 size=700x145
2026-12-01 12:25:15 UTC  CROP  P21 P21_c03.jpg scan_box=1139,1670,1483,1750 size=700x163
2026-12-01 12:25:15 UTC  CROP  P22 P22_c01.jpg scan_box=596,1820,896,1923 size=700x240
2026-12-01 12:25:15 UTC  CROP  P22 P22_c02.jpg scan_box=931,1812,1385,1912 size=700x154
2026-12-01 12:25:16 UTC  CROP  P23 P23_c01.jpg scan_box=605,1997,844,2071 size=700x217
2026-12-01 12:25:16 UTC  CROP  P23 P23_c02.jpg scan_box=826,1984,1084,2061 size=700x209
2026-12-01 12:25:16 UTC  CROP  P23 P23_c03.jpg scan_box=1137,1988,1440,2081 size=700x215
2026-12-01 12:25:50 UTC  READINGS  places=23 letters=40 seen_sha256=45dcdcaf2b5c7d2795e983e3a59e2d896b8e6b627b987f8c1751473c861b444a
2026-12-01 12:26:03 UTC  CROP  P08 P08_c04.jpg scan_box=540,571,598,616 size=700x543
2026-12-01 12:26:03 UTC  CROP  P09 P09_c03.jpg scan_box=771,834,830,897 size=656x700
2026-12-01 12:26:03 UTC  CROP  P09 P09_c04.jpg scan_box=1256,822,1339,905 size=700x700
2026-12-01 12:26:03 UTC  CROP  P17 P17_c01.jpg scan_box=258,1320,432,1407 size=700x350
2026-12-01 12:26:03 UTC  CROP  P19 P19_c01.jpg scan_box=299,1509,440,1598 size=700x442
2026-12-01 12:26:03 UTC  CROP  P23 P23_c04.jpg scan_box=611,2000,676,2055 size=700x592
2026-12-01 12:26:28 UTC  CROP  P18 P18_c03.jpg scan_box=784,1416,900,1446 size=700x181
2026-12-01 12:26:28 UTC  CROP  P16 P16_c02.jpg scan_box=1572,1162,1663,1236 size=700x569 on=G03
2026-12-01 12:26:28 UTC  CROP  P09 P09_c05.jpg scan_box=536,828,645,891 size=700x405
2026-12-01 12:26:28 UTC  CROP  P04 P04_c02.jpg scan_box=229,170,729,213 size=700x60
2026-12-01 12:27:18 UTC  APPLY  places=23 changed=14 page_sha256=785e0b7d867d1bb05e53197993c6c1dfb873203b0cb3d41885a85143b1f9778e answers_sha256=daeb653e26af5d1475fcd491819a8f2729a363ddbd6d6278f8249ad20b67a759 unknown_commands=0
2026-12-01 12:27:30 UTC  DONE  all conditions hold
2026-12-01 12:44:42 UTC  DONE  all conditions hold
2026-12-01 12:49:53 UTC  APPLY  places=23 changed=15 page_sha256=b93af896e82bdeffc3a68ca3a9fc46944b9e5249cc15dab350a5efa47cc7bfe9 answers_sha256=fcadf1b1590241ca9f37a98f8f4545c07da4c4b1219a2d2a980405d9f975b720 unknown_commands=0
2026-12-01 12:49:53 UTC  DONE  all conditions hold
2026-12-01 12:50:11 UTC  DONE  all conditions hold
```
